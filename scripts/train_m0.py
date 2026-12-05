"""M0 baseline: full causal attention decoder on WikiText-2 (char-level).

Runs on lab/home PC. Trains, evaluates perplexity, checkpoints every N steps,
and verifies resume. This is the real-data Week-1 gate + M0 baseline.

Usage:
  python scripts/train_m0.py --machine-id lab_pc --config configs/m0_full.yaml --out-dir E:/AdaLoG/runs/m0_1
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

import torch
import torch.nn as nn
import yaml
from tqdm import tqdm

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.utils.common import ensure_dir, git_commit_short, seed_all, torch_info, utc_now, write_json, write_run_meta


class CausalSelfAttention(nn.Module):
    def __init__(self, d: int, n_heads: int, max_len: int):
        super().__init__()
        self.n_heads = n_heads
        self.head_dim = d // n_heads
        self.qkv = nn.Linear(d, 3 * d, bias=False)
        self.proj = nn.Linear(d, d, bias=False)
        mask = torch.triu(torch.ones(max_len, max_len, dtype=torch.bool), diagonal=1)
        self.register_buffer("mask", mask)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        b, t, _ = x.shape
        q, k, v = self.qkv(x).split([d for d in (self.head_dim * self.n_heads,) * 3], dim=-1)
        q = q.view(b, t, self.n_heads, self.head_dim).transpose(1, 2)
        k = k.view(b, t, self.n_heads, self.head_dim).transpose(1, 2)
        v = v.view(b, t, self.n_heads, self.head_dim).transpose(1, 2)
        att = (q @ k.transpose(-2, -1)) / math.sqrt(self.head_dim)
        att = att.masked_fill(self.mask[:t, :t], float("-inf"))
        att = torch.softmax(att, dim=-1)
        out = (att @ v).transpose(1, 2).contiguous().view(b, t, -1)
        return self.proj(out)


class Block(nn.Module):
    def __init__(self, d: int, n_heads: int, d_ff: int, max_len: int, dropout: float):
        super().__init__()
        self.ln1 = nn.LayerNorm(d)
        self.attn = CausalSelfAttention(d, n_heads, max_len)
        self.ln2 = nn.LayerNorm(d)
        self.mlp = nn.Sequential(nn.Linear(d, d_ff), nn.GELU(), nn.Linear(d_ff, d))
        self.dropout = nn.Dropout(dropout)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        x = x + self.dropout(self.attn(self.ln1(x)))
        x = x + self.dropout(self.mlp(self.ln2(x)))
        return x


class GPT(nn.Module):
    def __init__(self, vocab: int, d: int, n_heads: int, n_layers: int, d_ff: int, max_len: int, dropout: float):
        super().__init__()
        self.tok = nn.Embedding(vocab, d)
        self.pos = nn.Embedding(max_len, d)
        self.drop = nn.Dropout(dropout)
        self.blocks = nn.ModuleList([Block(d, n_heads, d_ff, max_len, dropout) for _ in range(n_layers)])
        self.ln_f = nn.LayerNorm(d)
        self.lm_head = nn.Linear(d, vocab, bias=False)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        b, t = x.shape
        pos = torch.arange(t, device=x.device).unsqueeze(0)
        h = self.drop(self.tok(x) + self.pos(pos))
        for block in self.blocks:
            h = block(h)
        return self.lm_head(self.ln_f(h))


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("--machine-id", required=True)
    p.add_argument("--config", default="configs/m0_full.yaml")
    p.add_argument("--out-dir", required=True)
    p.add_argument("--device", default=None)
    p.add_argument("--steps", type=int, default=None)
    p.add_argument("--repo-root", default=str(REPO_ROOT))
    return p.parse_args()


def pick_device(requested: str) -> str:
    if requested == "cpu":
        return "cpu"
    if requested == "cuda":
        return "cuda"
    return "cuda" if torch.cuda.is_available() else "cpu"


def load_data(proc_dir: Path, split: str) -> torch.Tensor:
    return torch.load(proc_dir / f"{split}.pt", weights_only=True)


def make_batches(data: torch.Tensor, seq: int, batch: int, generator: torch.Generator) -> list[torch.Tensor]:
    n = (len(data) - 1) // seq
    starts = torch.randint(0, len(data) - seq - 1, (n,), generator=generator)
    xs = torch.stack([data[s : s + seq] for s in starts[: batch * (n // batch)]])
    return list(xs.split(batch))


def main() -> None:
    args = parse_args()
    with open(args.config, encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    seed = int(cfg["experiment"]["seed"])
    seed_all(seed)

    device = pick_device(args.device or cfg["training"].get("device", "auto"))
    if device == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("cuda requested but not available")

    data_dir = Path(cfg["data"]["processed_dir"])
    with open(data_dir / "vocab.json", encoding="utf-8") as f:
        vocab_map = json.load(f)
    vocab_size = len(vocab_map)
    m = cfg["model"]
    t = cfg["training"]
    seq = int(t["seq_len"])
    batch = int(t["batch_size"])
    steps = args.steps if args.steps is not None else int(t["steps"])

    model = GPT(
        vocab=vocab_size, d=int(m["d_model"]), n_heads=int(m["n_heads"]),
        n_layers=int(m["n_layers"]), d_ff=int(m["d_ff"]), max_len=seq,
        dropout=float(m.get("dropout", 0.0)),
    ).to(device)
    n_params = sum(p.numel() for p in model.parameters())
    opt = torch.optim.AdamW(model.parameters(), lr=float(t["lr"]), weight_decay=float(t.get("weight_decay", 0.0)))
    loss_fn = nn.CrossEntropyLoss()

    train_data = load_data(Path(data_dir), "train")
    valid_data = load_data(Path(data_dir), "valid")
    g = torch.Generator().manual_seed(seed)
    train_batches = make_batches(train_data, seq, batch, g)

    out_dir = ensure_dir(args.out_dir)
    ckpt_dir = ensure_dir(out_dir / "checkpoints")
    metrics_path = out_dir / "metrics.jsonl"
    write_run_meta(out_dir, args.machine_id, extra={"config": cfg, "device": device, "n_params": n_params}, repo_root=args.repo_root)

    eval_every = int(t.get("eval_every", 50))

    def evaluate() -> tuple[float, float]:
        model.eval()
        vg = torch.Generator().manual_seed(seed + 1)
        vb = make_batches(valid_data, seq, batch, vg)[:5]
        total = 0.0
        count = 0
        with torch.no_grad():
            for x in vb:
                x = x.to(device)
                logits = model(x)
                loss = loss_fn(logits[:, :-1, :].reshape(-1, logits.size(-1)), x[:, 1:].reshape(-1))
                total += float(loss.item()) * x.size(0)
                count += x.size(0)
        model.train()
        avg = total / max(1, count)
        return avg, math.exp(min(20.0, avg))

    model.train()
    losses = []
    step = 0
    bi = 0
    with tqdm(total=steps, desc="train", unit="step") as bar:
        while step < steps:
            x = train_batches[bi % len(train_batches)].to(device)
            bi += 1
            logits = model(x)
            loss = loss_fn(logits[:, :-1, :].reshape(-1, logits.size(-1)), x[:, 1:].reshape(-1))
            opt.zero_grad(set_to_none=True)
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            opt.step()
            step += 1
            losses.append(float(loss.item()))
            row = {"step": step, "train_loss": float(loss.item()), "timestamp": utc_now()}
            if step % eval_every == 0 or step == steps:
                el, pp = evaluate()
                row["eval_loss"] = el
                row["eval_ppl"] = pp
            with metrics_path.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps(row) + "\n")
            postfix = {"loss": f"{row['train_loss']:.4f}"}
            if "eval_ppl" in row:
                postfix["ppl"] = f"{row['eval_ppl']:.2f}"
            bar.set_postfix(postfix)
            bar.update(1)

    ckpt_path = ckpt_dir / f"step{step}.pt"
    torch.save(
        {"model_state": model.state_dict(), "optimizer_state": opt.state_dict(),
         "extra": {"step": step, "seed": seed, "config": cfg, "machine_id": args.machine_id, "n_params": n_params}},
        ckpt_path,
    )

    model2 = GPT(
        vocab=vocab_size, d=int(m["d_model"]), n_heads=int(m["n_heads"]),
        n_layers=int(m["n_layers"]), d_ff=int(m["d_ff"]), max_len=seq,
        dropout=float(m.get("dropout", 0.0)),
    ).to(device)
    ck = torch.load(ckpt_path, map_location=device, weights_only=False)
    model2.load_state_dict(ck["model_state"])
    model2.eval()
    with torch.no_grad():
        xv = make_batches(valid_data, seq, batch, torch.Generator().manual_seed(seed + 1))[0].to(device)
        logits = model2(xv)
        resume_loss = float(loss_fn(logits[:, :-1, :].reshape(-1, logits.size(-1)), xv[:, 1:].reshape(-1)).item())

    final_el, final_pp = evaluate()
    result = {
        "model": "M0_full_causal",
        "status": "ok",
        "timestamp": utc_now(),
        "machine_id": args.machine_id,
        "git_commit": git_commit_short(args.repo_root),
        "device": device,
        "torch": torch_info(),
        "n_params": n_params,
        "steps_completed": step,
        "first_loss": losses[0],
        "last_loss": losses[-1],
        "final_eval_loss": final_el,
        "final_eval_ppl": final_pp,
        "loss_decreased": losses[-1] < losses[0],
        "checkpoint_path": str(ckpt_path),
        "checkpoint_exists": ckpt_path.exists(),
        "checkpoint_size_mb": round(ckpt_path.stat().st_size / (1024**2), 3),
        "resume_forward_loss": resume_loss,
        "notes": "M0 full causal attention baseline on WikiText-2 (char-level).",
    }
    write_json(out_dir / "result.json", result)
    print("=== M0 RESULT ===")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

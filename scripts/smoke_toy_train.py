"""Week-1 gate smoke test: tiny causal LM, synthetic random tokens.

Verifies train / eval / checkpoint / resume plumbing on lab/home PC.
This uses synthetic data and is NOT a research-quality run.

Usage (on lab/home PC):
  python scripts/smoke_toy_train.py --machine-id lab_pc --config configs/smoke_toy.yaml --out-dir E:/AdaLoG/runs/smoke_1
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


class TinyCausalLM(nn.Module):
    def __init__(self, vocab: int, d_model: int, n_heads: int, n_layers: int, d_ff: int, max_len: int, dropout: float = 0.0):
        super().__init__()
        self.tok = nn.Embedding(vocab, d_model)
        self.pos = nn.Embedding(max_len, d_model)
        layer = nn.TransformerEncoderLayer(
            d_model=d_model, nhead=n_heads, dim_feedforward=d_ff, dropout=dropout, batch_first=True, activation="gelu"
        )
        self.encoder = nn.TransformerEncoder(layer, num_layers=n_layers)
        self.ln_f = nn.LayerNorm(d_model)
        self.lm_head = nn.Linear(d_model, vocab, bias=False)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        b, t = x.shape
        pos = torch.arange(t, device=x.device).unsqueeze(0).expand(b, t)
        h = self.tok(x) + self.pos(pos)
        mask = torch.triu(torch.ones(t, t, device=x.device, dtype=torch.bool), diagonal=1)
        h = self.encoder(h, mask=mask)
        return self.lm_head(self.ln_f(h))


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("--machine-id", required=True)
    p.add_argument("--config", default="configs/smoke_toy.yaml")
    p.add_argument("--out-dir", required=True)
    p.add_argument("--device", default=None, help="auto|cpu|cuda (default: config value)")
    p.add_argument("--steps", type=int, default=None, help="override steps")
    p.add_argument("--repo-root", default=str(Path(__file__).resolve().parents[1]))
    return p.parse_args()


def pick_device(requested: str) -> str:
    if requested == "cpu":
        return "cpu"
    if requested == "cuda":
        return "cuda"
    return "cuda" if torch.cuda.is_available() else "cpu"


def main() -> None:
    args = parse_args()
    with open(args.config, encoding="utf-8") as f:
        cfg = yaml.safe_load(f)

    seed = int(cfg["experiment"]["seed"])
    seed_all(seed)

    device_req = args.device or cfg["training"].get("device", "auto")
    device = pick_device(device_req)
    if device == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("cuda requested but torch.cuda.is_available() is False")

    m = cfg["model"]
    t = cfg["training"]
    steps = args.steps if args.steps is not None else int(t["steps"])

    model = TinyCausalLM(
        vocab=int(m["vocab_size"]), d_model=int(m["d_model"]), n_heads=int(m["n_heads"]),
        n_layers=int(m["n_layers"]), d_ff=int(m["d_ff"]), max_len=int(m["max_seq_len"]),
        dropout=float(m.get("dropout", 0.0)),
    ).to(device)

    opt = torch.optim.AdamW(model.parameters(), lr=float(t["lr"]), weight_decay=float(t.get("weight_decay", 0.0)))
    loss_fn = nn.CrossEntropyLoss()

    g = torch.Generator().manual_seed(seed)
    n_samples = max(256, int(t["batch_size"]) * steps)
    data = torch.randint(0, int(m["vocab_size"]), (n_samples, int(m["max_seq_len"])), generator=g)

    def batches():
        bs = int(t["batch_size"])
        idx = torch.randperm(len(data), generator=g)
        for i in range(0, len(data) - bs + 1, bs):
            yield data[idx[i : i + bs]]

    out_dir = ensure_dir(args.out_dir)
    ckpt_dir = ensure_dir(out_dir / "checkpoints")
    metrics_path = out_dir / "metrics.jsonl"

    write_run_meta(out_dir, args.machine_id, extra={"config": cfg, "device": device}, repo_root=args.repo_root)

    model.train()
    losses = []
    step = 0
    it = iter(batches())
    with tqdm(total=steps, desc="train", unit="step") as bar:
        while step < steps:
            try:
                x = next(it)
            except StopIteration:
                it = iter(batches())
                x = next(it)
            x = x.to(device)
            logits = model(x)
            loss = loss_fn(logits[:, :-1, :].reshape(-1, logits.size(-1)), x[:, 1:].reshape(-1))
            opt.zero_grad(set_to_none=True)
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            opt.step()
            step += 1
            losses.append(float(loss.item()))
            row = {"step": step, "train_loss": float(loss.item()), "timestamp": utc_now()}
            with metrics_path.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps(row) + "\n")
            bar.set_postfix({"loss": f"{row['train_loss']:.4f}"})
            bar.update(1)

    model.eval()
    with torch.no_grad():
        ev = next(iter(batches())).to(device)
        logits = model(ev)
        eval_loss = float(loss_fn(logits[:, :-1, :].reshape(-1, logits.size(-1)), ev[:, 1:].reshape(-1)).item())
    eval_ppl = math.exp(min(20.0, eval_loss))

    ckpt_path = ckpt_dir / "last.pt"
    torch.save(
        {
            "model_state": model.state_dict(),
            "optimizer_state": opt.state_dict(),
            "extra": {"step": step, "seed": seed, "config": cfg, "machine_id": args.machine_id},
        },
        ckpt_path,
    )

    model2 = TinyCausalLM(
        vocab=int(m["vocab_size"]), d_model=int(m["d_model"]), n_heads=int(m["n_heads"]),
        n_layers=int(m["n_layers"]), d_ff=int(m["d_ff"]), max_len=int(m["max_seq_len"]),
        dropout=float(m.get("dropout", 0.0)),
    ).to(device)
    ck = torch.load(ckpt_path, map_location=device, weights_only=False)
    model2.load_state_dict(ck["model_state"])
    model2.eval()
    with torch.no_grad():
        logits2 = model2(ev)
        resume_loss = float(loss_fn(logits2[:, :-1, :].reshape(-1, logits2.size(-1)), ev[:, 1:].reshape(-1)).item())

    result = {
        "status": "ok",
        "smoke_test": True,
        "synthetic_data": True,
        "timestamp": utc_now(),
        "machine_id": args.machine_id,
        "git_commit": git_commit_short(args.repo_root),
        "device": device,
        "torch": torch_info(),
        "steps_completed": step,
        "first_loss": losses[0],
        "last_loss": losses[-1],
        "eval_loss": eval_loss,
        "eval_perplexity": eval_ppl,
        "loss_decreased": losses[-1] < losses[0],
        "checkpoint_path": str(ckpt_path),
        "checkpoint_exists": ckpt_path.exists(),
        "checkpoint_size_mb": round(ckpt_path.stat().st_size / (1024**2), 3),
        "resume_forward_loss": resume_loss,
        "resume_loss_matches": math.isclose(resume_loss, eval_loss, rel_tol=1e-4),
        "notes": "Synthetic random-token smoke test only; verifies plumbing, not quality.",
    }
    write_json(out_dir / "result.json", result)
    print("=== SMOKE RESULT ===")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

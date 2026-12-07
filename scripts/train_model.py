"""Train one AdaLoG model variant (M0-M4) on WikiText-2 (char-level).

Single training loop for all variants -> fair comparison.
Usage:
  python scripts/train_model.py --machine-id lab_pc --config configs/m3_fusion.yaml --out-dir E:/AdaLoG/runs/m3_1
"""

from __future__ import annotations

import argparse
import json
import math
import sys
import time
from pathlib import Path

import torch
import torch.nn as nn
import yaml
from tqdm import tqdm

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.models.gpt import GPT
from src.utils.common import ensure_dir, git_commit_short, seed_all, torch_info, utc_now, write_json, write_run_meta


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("--machine-id", required=True)
    p.add_argument("--config", required=True)
    p.add_argument("--out-dir", required=True)
    p.add_argument("--device", default=None)
    p.add_argument("--steps", type=int, default=None)
    p.add_argument("--seed", type=int, default=None)
    p.add_argument("--seq-len", type=int, default=None)
    p.add_argument("--batch-size", type=int, default=None)
    p.add_argument("--resume", action="store_true", help="resume from checkpoints/last.pt if present")
    p.add_argument("--repo-root", default=str(REPO_ROOT))
    return p.parse_args()


def pick_device(requested: str) -> str:
    if requested == "cpu":
        return "cpu"
    if requested == "cuda":
        return "cuda"
    return "cuda" if torch.cuda.is_available() else "cpu"


def load_ids(proc_dir: Path, split: str) -> torch.Tensor:
    return torch.load(proc_dir / f"{split}.pt", weights_only=True)


def make_batches(data: torch.Tensor, seq: int, batch: int, generator: torch.Generator) -> list[torch.Tensor]:
    n = (len(data) - 1) // seq
    n = (n // batch) * batch
    if n == 0:
        raise RuntimeError(f"dataset too small for seq={seq} batch={batch}: {len(data)} tokens")
    starts = torch.randint(0, len(data) - seq - 1, (n,), generator=generator)
    xs = torch.stack([data[s : s + seq] for s in starts])
    return list(xs.split(batch))


def aggregate_stats_all_batches(batches: list[list[dict]], variant: str) -> dict:
    if variant not in ("fusion", "hobr"):
        return {}
    agg: dict = {}
    for key in ("frac_global", "gate_mean", "b_th"):
        vals = [s[key] for st in batches for s in st if key in s]
        if vals:
            agg[key] = sum(vals) / len(vals)
    per_layer: dict[int, list[float]] = {}
    per_layer_gate: dict[int, list[float]] = {}
    for st in batches:
        for li, s in enumerate(st):
            if "frac_global" in s:
                per_layer.setdefault(li, []).append(s["frac_global"])
            if "gate_mean" in s:
                per_layer_gate.setdefault(li, []).append(s["gate_mean"])
    agg["per_layer_frac_global"] = [round(sum(v) / len(v), 4) for v in per_layer.values()]
    agg["per_layer_gate_mean"] = [round(sum(v) / len(v), 4) for v in per_layer_gate.values()]
    return agg


def main() -> None:
    args = parse_args()
    with open(args.config, encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    seed = int(cfg["experiment"]["seed"])
    if args.seed is not None:
        seed = int(args.seed)
        cfg["experiment"]["seed"] = seed
    seed_all(seed)

    device = pick_device(args.device or cfg["training"].get("device", "auto"))
    if device == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("cuda requested but not available")

    data_dir = Path(cfg["data"]["processed_dir"])
    with open(data_dir / "vocab.json", encoding="utf-8") as f:
        vocab_size = len(json.load(f))

    m = cfg["model"]
    m["vocab_size"] = vocab_size
    if "max_len" not in m:
        m["max_len"] = int(cfg["training"]["seq_len"])
    t = cfg["training"]
    if args.seq_len is not None:
        t["seq_len"] = int(args.seq_len)
        m["max_len"] = int(args.seq_len)
    if args.batch_size is not None:
        t["batch_size"] = int(args.batch_size)
    seq = int(t["seq_len"])
    batch = int(t["batch_size"])
    steps = args.steps if args.steps is not None else int(t["steps"])

    model = GPT(m).to(device)
    n_params = sum(p.numel() for p in model.parameters())
    opt = torch.optim.AdamW(model.parameters(), lr=float(t["lr"]), weight_decay=float(t.get("weight_decay", 0.0)))
    loss_fn = nn.CrossEntropyLoss()

    train_ids = load_ids(data_dir, "train")
    valid_ids = load_ids(data_dir, "valid")
    g = torch.Generator().manual_seed(seed)
    train_batches = make_batches(train_ids, seq, batch, g)

    out_dir = ensure_dir(args.out_dir)
    ckpt_dir = ensure_dir(out_dir / "checkpoints")
    metrics_path = out_dir / "metrics.jsonl"
    write_run_meta(out_dir, args.machine_id, extra={"config": cfg, "device": device, "n_params": n_params}, repo_root=args.repo_root)

    ckpt_every = int(t.get("ckpt_every", 1000))
    last_path = ckpt_dir / "last.pt"

    def save_ckpt(path: Path, payload: dict) -> None:
        tmp = path.with_suffix(".pt.tmp")
        torch.save(payload, tmp)
        tmp.replace(path)  # atomic: crash mid-save never corrupts an existing checkpoint

    start_step = 0
    losses: list[float] = []
    first_loss = None
    if args.resume and last_path.exists():
        ck = torch.load(last_path, map_location=device, weights_only=False)
        model.load_state_dict(ck["model_state"])
        opt.load_state_dict(ck["optimizer_state"])
        start_step = int(ck["extra"]["step"])
        losses = list(ck["extra"].get("losses", []))
        first_loss = ck["extra"].get("first_loss")
        print(f"resumed from step {start_step}")

    def ckpt_payload(step: int) -> dict:
        return {
            "model_state": model.state_dict(),
            "optimizer_state": opt.state_dict(),
            "extra": {"step": step, "seed": seed, "config": cfg, "machine_id": args.machine_id,
                      "n_params": n_params, "first_loss": first_loss if first_loss is not None else losses[0], "losses": losses},
        }

    eval_every = int(t.get("eval_every", 50))

    def evaluate_on(split_ids: torch.Tensor, max_batches: int | None = None) -> tuple[float, float, dict]:
        model.eval()
        vg = torch.Generator().manual_seed(seed + 1)
        vb = make_batches(split_ids, seq, batch, vg)
        if max_batches is not None:
            vb = vb[:max_batches]
        total = 0.0
        count = 0
        all_stats: list[list[dict]] = []
        with torch.no_grad():
            for x in vb:
                x = x.to(device)
                logits, st, _ = model(x, budget=rho)
                loss = loss_fn(logits[:, :-1, :].reshape(-1, logits.size(-1)), x[:, 1:].reshape(-1))
                total += float(loss.item()) * x.size(0)
                count += x.size(0)
                all_stats.append(st)
        model.train()
        avg = total / max(1, count)
        agg = aggregate_stats_all_batches(all_stats, m["variant"])
        return avg, math.exp(min(20.0, avg)), agg

    def evaluate() -> tuple[float, float, dict]:
        return evaluate_on(valid_ids, max_batches=5)

    gate_weight = float(m.get("gate_budget_weight", 0.0))
    rho = float(m.get("rho", 0.2))
    rho_start = float(m.get("rho_start", rho))
    anneal_frac = float(m.get("rho_anneal_frac", 0.0))

    def budget_at(step: int) -> float:
        if anneal_frac <= 0.0 or step >= anneal_frac * steps:
            return rho
        return rho + (rho_start - rho) * (1.0 - step / (anneal_frac * steps))

    model.train()
    step = start_step
    bi = 0
    t0 = time.time()
    with tqdm(total=steps, initial=start_step, desc=f"train[{m['variant']}]", unit="step") as bar:
        while step < steps:
            x = train_batches[bi % len(train_batches)].to(device)
            bi += 1
            logits, st, p_mean = model(x, budget=budget_at(step))
            loss = loss_fn(logits[:, :-1, :].reshape(-1, logits.size(-1)), x[:, 1:].reshape(-1))
            gate_loss = None
            if p_mean is not None and gate_weight > 0.0:
                gate_loss = gate_weight * (p_mean - rho) ** 2
                loss = loss + gate_loss
            opt.zero_grad(set_to_none=True)
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            opt.step()
            step += 1
            losses.append(float(loss.item()))
            row = {"step": step, "train_loss": float(loss.item()), "timestamp": utc_now()}
            if gate_loss is not None:
                row["gate_loss"] = float(gate_loss.item())
            if step % eval_every == 0 or step == steps:
                el, pp, agg = evaluate()
                row["eval_loss"] = el
                row["eval_ppl"] = pp
                if agg:
                    row["routing"] = agg
            with metrics_path.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps(row) + "\n")
            if step % ckpt_every == 0 or step == steps:
                save_ckpt(last_path, ckpt_payload(step))
            postfix = {"loss": f"{row['train_loss']:.4f}"}
            if "eval_ppl" in row:
                postfix["ppl"] = f"{row['eval_ppl']:.2f}"
            bar.set_postfix(postfix)
            bar.update(1)
    elapsed = time.time() - t0

    ckpt_path = ckpt_dir / f"step{step}.pt"
    save_ckpt(ckpt_path, ckpt_payload(step))

    model2 = GPT(m).to(device)
    ck = torch.load(ckpt_path, map_location=device, weights_only=False)
    model2.load_state_dict(ck["model_state"])
    model2.eval()
    with torch.no_grad():
        xv = make_batches(valid_ids, seq, batch, torch.Generator().manual_seed(seed + 1))[0].to(device)
        logits, _, _ = model2(xv, budget=rho)
        resume_loss = float(loss_fn(logits[:, :-1, :].reshape(-1, logits.size(-1)), xv[:, 1:].reshape(-1)).item())

    final_el, final_pp, final_agg = evaluate()
    test_ids = load_ids(data_dir, "test")
    final_test_el, final_test_pp, _ = evaluate_on(test_ids)

    result = {
        "model": m["variant"],
        "status": "ok",
        "timestamp": utc_now(),
        "machine_id": args.machine_id,
        "git_commit": git_commit_short(args.repo_root),
        "device": device,
        "torch": torch_info(),
        "n_params": n_params,
        "steps_completed": step,
        "seq_len": seq,
        "batch_size": batch,
        "first_loss": first_loss if first_loss is not None else losses[0],
        "last_loss": losses[-1],
        "final_eval_loss": final_el,
        "final_eval_ppl": final_pp,
        "final_test_loss": final_test_el,
        "final_test_ppl": final_test_pp,
        "loss_decreased": losses[-1] < losses[0],
        "wall_seconds": round(elapsed, 2),
        "steps_per_second": round(step / max(1e-6, elapsed), 3),
        "tokens_per_second": round(step * batch * seq / max(1e-6, elapsed), 1),
        "peak_vram_mb": round(torch.cuda.max_memory_allocated(device) / 1024**2, 2) if device == "cuda" else None,
        "checkpoint_path": str(ckpt_path),
        "checkpoint_exists": ckpt_path.exists(),
        "checkpoint_size_mb": round(ckpt_path.stat().st_size / (1024**2), 3),
        "resume_forward_loss": resume_loss,
        "routing_eval": final_agg,
        "notes": f"{m['variant']} variant on WikiText-2 (char-level).",
    }
    write_json(out_dir / "result.json", result)
    print("=== TRAIN RESULT ===")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

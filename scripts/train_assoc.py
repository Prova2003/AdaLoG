"""Train an AdaLoG variant on the associative-recall task.

Same variants (M0-M4) as train_model.py; same training loop style, but batches
are whole task sequences and the key metric is answer-position accuracy.

Usage:
  python scripts/train_assoc.py --machine-id lab_pc --config configs/assoc_hobr.yaml --out-dir E:/AdaLoG/runs/assoc_hobr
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
    p.add_argument("--resume", action="store_true", help="resume from checkpoints/last.pt if present")
    p.add_argument("--repo-root", default=str(REPO_ROOT))
    return p.parse_args()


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

    device = args.device or cfg["training"].get("device", "auto")
    if device in (None, "auto"):
        device = "cuda" if torch.cuda.is_available() else "cpu"
    if device == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("cuda requested but not available")

    data_dir = Path(cfg["data"]["processed_dir"])
    with open(data_dir / "vocab.json", encoding="utf-8") as f:
        vocab_size = len(json.load(f))
    with open(data_dir / "meta.json", encoding="utf-8") as f:
        meta = json.load(f)
    answer_positions = meta["answer_positions"]

    m = cfg["model"]
    m["vocab_size"] = vocab_size
    if "max_len" not in m:
        m["max_len"] = meta["seq_len"]
    t = cfg["training"]
    seq = meta["seq_len"]
    batch = int(t["batch_size"])
    steps = args.steps if args.steps is not None else int(t["steps"])

    model = GPT(m).to(device)
    n_params = sum(p.numel() for p in model.parameters())
    opt = torch.optim.AdamW(model.parameters(), lr=float(t["lr"]), weight_decay=float(t.get("weight_decay", 0.0)))
    loss_fn = nn.CrossEntropyLoss()

    def load_split(split: str) -> torch.Tensor:
        return torch.load(data_dir / f"{split}.pt", weights_only=True)

    train_ids = load_split("train")
    valid_ids = load_split("valid")

    def batches(data: torch.Tensor, bsize: int) -> list[torch.Tensor]:
        return list(data.split(bsize))

    out_dir = ensure_dir(args.out_dir)
    ckpt_dir = ensure_dir(out_dir / "checkpoints")
    metrics_path = out_dir / "metrics.jsonl"
    write_run_meta(out_dir, args.machine_id, extra={"config": cfg, "device": device, "n_params": n_params, "task_meta": meta}, repo_root=args.repo_root)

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

    eval_every = int(t.get("eval_every", 100))
    loss_positions = t.get("loss_positions", "answers")  # "answers" (default) or "all"

    rho_end = float(m.get("rho", 0.2))
    rho_start = float(m.get("rho_start", rho_end))
    anneal_frac = float(m.get("rho_anneal_frac", 0.0))

    def budget_at(step: int) -> float:
        if anneal_frac <= 0.0 or step >= anneal_frac * steps:
            return rho_end
        return rho_end + (rho_start - rho_end) * (1.0 - step / (anneal_frac * steps))

    def answer_loss(logits: torch.Tensor, x: torch.Tensor) -> torch.Tensor:
        # CE over answer positions only: model predicts the value at each answer slot.
        prev = torch.tensor([p - 1 for p in answer_positions], device=x.device)
        ans = torch.tensor(answer_positions, device=x.device)
        return loss_fn(logits[:, prev, :].reshape(-1, logits.size(-1)), x[:, ans].reshape(-1))

    def full_loss(logits: torch.Tensor, x: torch.Tensor) -> torch.Tensor:
        return loss_fn(logits[:, :-1, :].reshape(-1, logits.size(-1)), x[:, 1:].reshape(-1))

    def compute_loss(logits: torch.Tensor, x: torch.Tensor) -> torch.Tensor:
        return answer_loss(logits, x) if loss_positions == "answers" else full_loss(logits, x)

    @torch.no_grad()
    def evaluate_on(split_ids: torch.Tensor, max_batches: int | None = None) -> tuple[float, float, float, dict]:
        model.eval()
        total = 0.0
        count = 0
        correct = 0
        total_answers = 0
        all_stats: list[list[dict]] = []
        blist = batches(split_ids, batch)
        if max_batches is not None:
            blist = blist[:max_batches]
        for x in blist:
            x = x.to(device)
            logits, st, _ = model(x, budget=rho_end)
            ce = compute_loss(logits, x)
            total += float(ce.item()) * x.size(0)
            count += x.size(0)
            preds = logits.argmax(dim=-1)
            for p in answer_positions:
                correct += int((preds[:, p - 1] == x[:, p]).sum().item())
                total_answers += x.size(0)
            all_stats.append(st)
        model.train()
        avg = total / max(1, count)
        acc = correct / max(1, total_answers)
        return avg, math.exp(min(20.0, avg)), acc, aggregate_stats_all_batches(all_stats, m["variant"])

    def evaluate() -> tuple[float, float, float, dict]:
        return evaluate_on(valid_ids, max_batches=5)

    model.train()
    step = start_step
    bi = 0
    t0 = time.time()
    train_batches = batches(train_ids, batch)
    with tqdm(total=steps, initial=start_step, desc=f"train[{m['variant']}]", unit="step") as bar:
        while step < steps:
            x = train_batches[bi % len(train_batches)].to(device)
            bi += 1
            logits, st, p_mean = model(x, budget=budget_at(step))
            loss = compute_loss(logits, x)
            opt.zero_grad(set_to_none=True)
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            opt.step()
            step += 1
            losses.append(float(loss.item()))
            row = {"step": step, "train_loss": float(loss.item()), "timestamp": utc_now()}
            if step % eval_every == 0 or step == steps:
                el, pp, acc, agg = evaluate()
                row["eval_loss"] = el
                row["eval_ppl"] = pp
                row["eval_acc"] = acc
                if agg:
                    row["routing"] = agg
            with metrics_path.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps(row) + "\n")
            if step % ckpt_every == 0 or step == steps:
                save_ckpt(last_path, ckpt_payload(step))
            postfix = {"loss": f"{row['train_loss']:.4f}"}
            if "eval_acc" in row:
                postfix["acc"] = f"{row['eval_acc']:.3f}"
            bar.set_postfix(postfix)
            bar.update(1)
    elapsed = time.time() - t0

    ckpt_path = ckpt_dir / f"step{step}.pt"
    save_ckpt(ckpt_path, ckpt_payload(step))

    final_el, final_pp, final_acc, final_agg = evaluate()
    test_el, test_pp, test_acc, _ = evaluate_on(load_split("test"))

    result = {
        "model": m["variant"],
        "task": "associative_recall",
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
        "final_eval_acc": final_acc,
        "final_test_loss": test_el,
        "final_test_ppl": test_pp,
        "final_test_acc": test_acc,
        "loss_decreased": losses[-1] < losses[0],
        "wall_seconds": round(elapsed, 2),
        "steps_per_second": round(step / max(1e-6, elapsed), 3),
        "tokens_per_second": round(step * batch * seq / max(1e-6, elapsed), 1),
        "peak_vram_mb": round(torch.cuda.max_memory_allocated(device) / 1024**2, 2) if device == "cuda" else None,
        "checkpoint_path": str(ckpt_path),
        "checkpoint_exists": ckpt_path.exists(),
        "checkpoint_size_mb": round(ckpt_path.stat().st_size / (1024**2), 3),
        "routing_eval": final_agg,
        "task_meta": meta,
        "notes": f"{m['variant']} variant on associative-recall task (n_pairs={meta['n_pairs']}, n_queries={meta['n_queries']}).",
    }
    write_json(out_dir / "result.json", result)
    print("=== ASSOC RESULT ===")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

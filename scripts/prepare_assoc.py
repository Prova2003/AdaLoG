"""Generate associative-recall (MQAR-style) sequences for AdaLoG.

Task: each sequence shows n key-value pairs, then m queries. The model must
output the value that was paired with each queried key.

Token layout per sequence:
  [k1 v1 k2 v2 ... kn vn, q1 a1 q2 a2 ... qm am]
where keys are unique within a sequence (0..n_keys-1), values in 0..n_values-1
(mapped to ids n_keys .. n_keys+n_values-1), and aj is the value paired with qj.

With a small local window, the query positions cannot see the pair presentation
earlier in the sequence -> local-only should fail, full attention should solve,
and the router must learn to give queries global attention.

Outputs: vocab.json, meta.json, train.pt / valid.pt / test.pt in the out dir.
"""

from __future__ import annotations

import argparse
import json
import random
import sys
from pathlib import Path

import torch

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.utils.common import ensure_dir, write_json


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("--out-dir", default="data/processed/assoc-rec")
    p.add_argument("--n-pairs", type=int, default=64)
    p.add_argument("--n-queries", type=int, default=16)
    p.add_argument("--n-keys", type=int, default=64)
    p.add_argument("--n-values", type=int, default=16)
    p.add_argument("--n-train", type=int, default=20000)
    p.add_argument("--n-valid", type=int, default=2000)
    p.add_argument("--n-test", type=int, default=2000)
    p.add_argument("--seed", type=int, default=42)
    return p.parse_args()


def make_sequence(n_pairs: int, n_queries: int, n_keys: int, n_values: int, rng) -> list[int]:
    keys = rng.sample(range(n_keys), n_pairs)  # unique keys per sequence
    pairs = {k: rng.randrange(n_values) for k in keys}
    seq: list[int] = []
    for k in keys:
        seq += [k, n_keys + pairs[k]]
    for _ in range(n_queries):
        q = rng.choice(keys)
        seq += [q, n_keys + pairs[q]]
    return seq


def main() -> None:
    args = parse_args()
    rng = random.Random(args.seed)

    seq_len = 2 * args.n_pairs + 2 * args.n_queries
    answer_positions = [2 * args.n_pairs + 2 * j + 1 for j in range(args.n_queries)]

    out_dir = ensure_dir(args.out_dir)
    vocab = {}
    for i in range(args.n_keys):
        vocab[f"k{i}"] = i
    for i in range(args.n_values):
        vocab[f"v{i}"] = args.n_keys + i
    (out_dir / "vocab.json").write_text(json.dumps(vocab), encoding="utf-8")

    for split, n in (("train", args.n_train), ("valid", args.n_valid), ("test", args.n_test)):
        seqs = torch.empty(n, seq_len, dtype=torch.long)
        for i in range(n):
            seqs[i] = torch.tensor(
                make_sequence(args.n_pairs, args.n_queries, args.n_keys, args.n_values, rng),
                dtype=torch.long,
            )
        torch.save(seqs, out_dir / f"{split}.pt")

    write_json(
        out_dir / "meta.json",
        {
            "task": "associative_recall",
            "n_pairs": args.n_pairs,
            "n_queries": args.n_queries,
            "n_keys": args.n_keys,
            "n_values": args.n_values,
            "seq_len": seq_len,
            "answer_positions": answer_positions,
            "n_train": args.n_train,
            "n_valid": args.n_valid,
            "n_test": args.n_test,
            "seed": args.seed,
        },
    )
    print(f"assoc-rec data ready: {out_dir} (seq_len={seq_len}, train={args.n_train}, valid={args.n_valid}, test={args.n_test})")


if __name__ == "__main__":
    main()

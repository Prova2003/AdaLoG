# Dataset Selection (Working)

**Last updated:** 2026-12-02 12:16:42 +06:00  
**Status:** No dataset selected yet. This document defines criteria and candidates to evaluate.

## 1. Selection Criteria

| Criterion | Why | Priority |
|---|---|---|
| License allows academic research/use | Compliance | P0 |
| Small enough for 4-week project | Feasibility | P0 |
| Easy to download on Windows | Setup speed | P0 |
| Works with causal LM training | Task fit | P0 |
| Tokenizable/reproducible preprocessing | Reproducibility | P0 |
| Reasonable quality for small model | Signal quality | P1 |
| Long-context examples available later | Routing evaluation | P2 |

## 2. Candidate Datasets (To Evaluate)

| Dataset | Size (approx) | Pros | Risks | Status |
|---|---:|---|---|---|
| TinyStories | ~2M short stories / small tokens | Very fast for smoke tests; easy to overfit/debug | Too simple; not representative of long-range routing | Candidate for smoke test |
| WikiText-2 / WikiText-103 | 2M / 103M tokens | Standard LM benchmark; easy HF load | 103M may be heavy for 4-week full runs; license/check version | To evaluate |
| FineWeb-Edu (small sample) | configurable | Modern web-edu text | Need careful sampling/license/snapshot; preprocessing overhead | To evaluate |
| OpenWebText small sample | configurable | Common LM corpus | License/quality/cleanup; can be large | To evaluate |
| Project Gutenberg / PG-19 subset | configurable | Long documents | Cleaning needed; long-context preprocessing; size | Later evaluation only |

## 3. Recommendation for 4-Week Constraint

| Phase | Dataset | Purpose | Status |
|---|---|---|---|
| Smoke test | TinyStories or tiny WikiText-2 subset | Pipeline correctness, overfit, routing logs | To decide Week 1 |
| Main pilot | Small, clean, reproducible subset (WikiText-103 subset or FineWeb-Edu small sample) | Core model comparison | To decide after smoke test + throughput |
| Optional eval | Long-context subset (PG-19/WikiText long docs) | RQ2/RQ4-style routing behavior | Only if time |

## 4. Data Management Rules

- Record source URL, version/snapshot/date, license.
- Store raw data in `data/raw/` (gitignored).
- Store processed/tokenized data in `data/processed/` (gitignored).
- Store preprocessing script/config in `scripts/` and `configs/`.
- Save split manifest and hash/checksum.
- Never commit private/restricted data.

## 5. Decision Needed

Create D012 in decision log when dataset is selected with: name, version, license, size, split, tokenizer, preprocessing command, and rationale.

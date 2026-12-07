# Main Run v2 — Lab PC Runbook (15-day edition)

**Machine:** Lab PC (RTX 3060 12 GB), venv `E:\AdaLoG\.venv`, repo `E:\AdaLoG\AdaLoG`.
**Rule:** no overnight runs; one command per day; crash-safe (rerun the same command to resume).

## Start of every session

```powershell
cd E:\AdaLoG\AdaLoG
```
```powershell
E:\AdaLoG\.venv\Scripts\Activate.ps1
```
```powershell
git pull
```

## 15-day schedule

| Day | Work | Command | Est. time |
|---|---|---|---|
| 1 | prep WT103 (rerun after <unk> fix) | `python scripts\prepare_wt103.py` | ~6 min |
| 1 | WT103 seed 42 | `python scripts\run_matrix.py --plan configs\plan_wt103_s42.yaml --machine-id lab_pc` | 6.9 h |
| 2 | WT103 seed 43 | `--plan configs\plan_wt103_s43.yaml` | 6.9 h |
| 3 | WT103 seed 44 | `--plan configs\plan_wt103_s44.yaml` | 6.9 h |
| 4 | WT103 seed 45 | `--plan configs\plan_wt103_s45.yaml` | 6.9 h |
| 5 | prep PG19-large (6000 books) | `python scripts\prepare_pg19.py` | ~1-1.5 h |
| 5 | PG19 seed 42 | `--plan configs\plan_pg19_s42.yaml` | 6.9 h |
| 6 | PG19 seed 43 | `--plan configs\plan_pg19_s43.yaml` | 6.9 h |
| 7 | PG19 seed 44 | `--plan configs\plan_pg19_s44.yaml` | 6.9 h |
| 8 | WT103 seq 1024 seed 42 | `--plan configs\plan_wt103_s1024.yaml` | ~5.7 h |
| 9 | WT103 seq 1024 seed 43 | `--plan configs\plan_wt103_s1024_s43.yaml` | ~5.7 h |
| 10 | WT103 seed 46 | `--plan configs\plan_wt103_s46.yaml` | 6.9 h |
| 11 | WT103 seed 47 | `--plan configs\plan_wt103_s47.yaml` | 6.9 h |
| 12 | scale check: 8-layer d=256 seed 42 | `--plan configs\plan_scale8_s42.yaml` | ~4.2 h |
| 12 | assoc seed 44 | `--plan configs\plan_assoc_s44.yaml` | ~22 min |
| 13-15 | buffer: rerun FAILED plans (auto-resume), fill-ins, analysis | — | ~3 days |

**Fill-ins if ahead of schedule (priority order):** seq-1024 seed 44 (new plan on request); scale8 seed 43; PG19 seed 45.

## Matrix contents

- **WT103 word-level (30k vocab):** 6 seeds (42-47) x 5 models (full/local/fixed/fusion/hobr) x 20k steps, seq 512.
- **PG19-large:** 6000 books (~300M words, shared 30k vocab), 3 seeds (42-44) x 5 models x 20k steps, seq 512.
- **Long-context:** WT103 seq 1024, 2 seeds (42,43) x 4 models x 10k steps (same token budget as seq-512 runs).
- **Scale check:** 8-layer d=256, seed 42, 4 models x 10k steps, seq 512.
- **Assoc recall:** seed 44, 4 models x 8k steps.

## Expected outcomes

- WT103: fusion < hobr < fixed ~ local < full (ppl); routers at exactly 20% budget; mean±spread over 6 seeds.
- PG19-large: routers expected to beat local-only more clearly (books = long-range).
- seq 1024: larger full-local gap; routers between/better.
- Scale check: same ordering at 8 layers.
- Assoc: full ~1.0, local ~0.08, fusion 0.82-0.98, hobr ~0.999.
- All: `final_test_ppl` / `final_test_acc` reported; if seq-1024 OOMs, rerun with `--batch-size 16` in plan args.

## After each day

Paste the `=== MATRIX SUMMARY ===` (plus any `TRAIN RESULT` blocks). Assistant records evidence under `docs/worklog/evidence/` and updates `reports/results_2026-12-07.md`.

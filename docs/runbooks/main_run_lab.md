# Main Run v2 — Lab PC Runbook (10-day edition)

**Machine:** Lab PC (RTX 3060 12 GB), venv `E:\AdaLoG\.venv`, repo `E:\AdaLoG\AdaLoG`.
**Rule:** no overnight runs; every command is one matrix command; crash-safe (rerun the same command to resume).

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

## Matrix overview (10 days)

| Days | Matrix | Plan file | Runs | Est. time |
|---|---|---|---|---|
| 1 | prepare WT103 (rerun after <unk> fix) | — | 1 prep | ~6 min |
| 1-2 | WT103 seq 512, seed 42 | `plan_wt103_s42.yaml` | 5 models x 20k steps | ~6.9 h |
| 2-3 | WT103 seq 512, seed 43 | `plan_wt103_s43.yaml` | 5 | ~6.9 h |
| 3-4 | WT103 seq 512, seed 44 | `plan_wt103_s44.yaml` | 5 | ~6.9 h |
| 4-5 | WT103 seq 512, seed 45 | `plan_wt103_s45.yaml` | 5 | ~6.9 h |
| 5 | prepare PG19 subset (2000 books, shared vocab) | `prepare_pg19.py` | 1 prep | ~30-45 min |
| 5-6 | PG19, seed 42 | `plan_pg19_s42.yaml` | 5 models x 10k steps | ~3.5 h |
| 6 | PG19, seed 43 | `plan_pg19_s43.yaml` | 5 | ~3.5 h |
| 6-7 | PG19, seed 44 | `plan_pg19_s44.yaml` | 5 | ~3.5 h |
| 7-8 | WT103 long-context seq 1024, seed 42 | `plan_wt103_s1024.yaml` | 4 models x 10k steps | ~6 h |
| 8 | assoc seed 44 | `plan_assoc_s44.yaml` | 4 | ~22 min |
| 9-10 | Buffer: rerun failed runs (same command resumes), analysis | — | — | — |

## Day-by-day commands

**Day 1 (prep + start seed 42):**
```powershell
python scripts\prepare_wt103.py
```
```powershell
python scripts\run_matrix.py --plan configs\plan_wt103_s42.yaml --machine-id lab_pc
```

**Day 2:** `python scripts\run_matrix.py --plan configs\plan_wt103_s43.yaml --machine-id lab_pc`
**Day 3:** `python scripts\run_matrix.py --plan configs\plan_wt103_s44.yaml --machine-id lab_pc`
**Day 4:** `python scripts\run_matrix.py --plan configs\plan_wt103_s45.yaml --machine-id lab_pc`

**Day 5 (PG19 prep + seed 42):**
```powershell
python scripts\prepare_pg19.py
```
```powershell
python scripts\run_matrix.py --plan configs\plan_pg19_s42.yaml --machine-id lab_pc
```

**Day 6:** `python scripts\run_matrix.py --plan configs\plan_pg19_s43.yaml --machine-id lab_pc`
**Day 7:** `python scripts\run_matrix.py --plan configs\plan_pg19_s44.yaml --machine-id lab_pc`

**Day 8 (long-context + assoc):**
```powershell
python scripts\run_matrix.py --plan configs\plan_wt103_s1024.yaml --machine-id lab_pc
```
```powershell
python scripts\run_matrix.py --plan configs\plan_assoc_s44.yaml --machine-id lab_pc
```

**Days 9-10:** rerun any FAILED plans (same command — resumes/skips automatically), then paste all RESULT blocks.

## Expected outcomes

- WT103 seq 512 ordering: fusion < hobr < fixed ~ local < full (ppl); routers at exactly 20% budget.
- PG19: routers expected to beat local-only more clearly (books have long-range dependencies).
- seq 1024: larger gap between full and local; routers should sit between or beat both.
- Assoc: full ~1.0, local ~0.08, fusion 0.82-0.98, hobr ~0.999.
- `final_test_ppl` reported for every WT103/PG19 run; `final_test_acc` for assoc.

## After each day

Paste the `=== MATRIX SUMMARY ===` (plus any `TRAIN RESULT` blocks). Assistant records evidence under `docs/worklog/evidence/` and updates the results report.

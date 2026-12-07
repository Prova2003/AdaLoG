# Main Run — Lab PC Runbook (one-command edition)

**Machine:** Lab PC (RTX 3060 12 GB), venv `E:\AdaLoG\.venv`, repo `E:\AdaLoG\AdaLoG`.
**Constraint:** no overnight runs.

## Start of session (every time)

```powershell
cd E:\AdaLoG\AdaLoG
```
```powershell
E:\AdaLoG\.venv\Scripts\Activate.ps1
```
```powershell
git pull
```

## One command per day

```powershell
python scripts\run_matrix.py --plan configs\plan_day1.yaml --machine-id lab_pc
```
(Day 2: `plan_day2.yaml`; Day 3: `plan_day3.yaml`.)

The runner chains all 8 runs of the day sequentially (4 WT2 seq-512 x 20000 steps + 4 assoc x 8000 steps, ~6.3 hrs total):
- finished runs (result.json present) are SKIPPED,
- crashed/unfinished runs automatically resume from `checkpoints/last.pt`,
- console output streams live and is saved to `{out_dir}/console.log`,
- a failed run writes `{out_dir}/FAILED.txt` and the next run still starts,
- a summary (OK/SKIPPED/FAILED) prints at the end.

## Crash / shutdown / power loss failsafe

- Both training scripts save an atomic checkpoint `checkpoints/last.pt` every 1000 steps (also `step{N}.pt` at the end).
- If the PC crashes: restart, activate venv, run the SAME matrix command again.
  Finished runs are skipped; the interrupted run resumes from its last saved checkpoint; nothing is lost beyond <1000 steps.
- If you need to stop intentionally (lab closing): Ctrl+C is safe — the last saved checkpoint remains; resume tomorrow with the same command.

## Expected outcomes (from 2000-step pilots)

- WT2 seq 512 per seed: fusion < hobr < local < full (ppl). Routers at exactly 20% global budget.
- Assoc: full ~1.0, local ~0.08 (chance 0.0625), fusion 0.82-0.98, hobr ~0.999 at 20% budget.
- Results include `final_test_ppl` (WT2) / `final_test_acc` (assoc) from the untouched test split.

## After each day

Paste the `TRAIN RESULT` / `ASSOC RESULT` blocks (or just the final `=== MATRIX SUMMARY ===` plus the result JSONs) and the assistant records evidence in `docs/worklog/evidence/` and updates `reports/results_2026-12-07.md`.

# Roadmap

**Last updated:** 2026-12-08  
**Constraint:** Lab PC 5 days/week, 6-7 hrs/day, **no overnight runs**. Main-run window: 15 lab days (user-reported 2026-12-07).

## Milestones

| Milestone | Target | Exit Criteria | Status |
|---|---|---|---|
| M0 - Repo & documentation scaffold | Week 1 | Organized repo, docs, logs, hardware files, git initialized | Done |
| M1 - Evidence & spec lock | Week 1 | LoGo verification, design spec v0, env smoke test | Done |
| M2 - Baseline + router implementation | Week 2 | M0-M4 run on tiny data; routing stats logged | Done (all 5 variants; top-k+annealing recipe verified, D018/D020) |
| M3 - Pilot evidence + main-run package | Week 3-4 | MQAR + WT2 pilots; crash-safe runner; main dataset/config/plan ready | Done (see `reports/results_2026-12-07.md`, D023) |
| M4 - Main 15-day matrix execution | 15 lab days | WT103/PG19/seq1024/scale8 plans complete with checkpoints & result.json | **In progress (running on Lab PC)** |
| M5 - Analysis & honest write-up | after M4 | Tables/plots, routing analysis, limitations, reproducibility package | Not started |

## Completed (evidence-backed)

- [x] LoGo verification + design spec + no-claim rules.
- [x] Lab/Home envs (clean Python 3.12 venv + torch 2.15.0+cu132, CUDA verified).
- [x] M0-M4 in one shared model (`src/models/gpt.py`) + one trainer (`scripts/train_model.py`) + assoc trainer.
- [x] Smoke (CPU/lab/home scripts) + pilot 500-step, 2000-step (2 seeds), seq-512 (2 seeds), assoc v1-v3.
- [x] Routing fixed: threshold sign/ratchet → deterministic top-k (D018); budget annealing for gate learning (D020).
- [x] Crash-safe runner (`scripts/run_matrix.py`: skip done, auto-resume `last.pt`, per-run console log) + atomic checkpoints.
- [x] Datasets: WikiText-2 char (pilot), WikiText-103 word-level 30k (main), PG19-large 6000 books shared vocab (main long-range), associative recall (decisive synthetic).
- [x] 15-day plan packaged (D023) and verified on laptop (plans parse, 8-layer smoke).

## In Progress (Lab PC, daily)

- [ ] Main 15-day matrix (see `docs/runbooks/main_run_lab.md`): WT103 6 seeds × 5 models; PG19 3 seeds × 5 models; seq-1024 2 seeds × 4 models; 8-layer scale check; assoc seed 44.
- [ ] Collect per-day `MATRIX SUMMARY` + result JSON evidence into `docs/worklog/evidence/`.

## Pending

- [ ] Home PC smoke evidence committed.
- [ ] Aggregate main-matrix tables (mean ± spread over seeds) in `reports/`.
- [ ] Routing analysis (per-layer gate means, budget compliance, collapse checks) on main runs.
- [ ] Honest write-up: methods, results, limitations (no speedup claim), reproducibility.

## Cut Rules (if time runs out)

1. **Never cut** Full, Local, Fixed baselines.
2. **Never cut** logging/checkpoint/resume.
3. **Cut first** extra seeds, extra datasets, scale check, seq-1024 extra seed.
4. Report any unstable/negative result honestly (do not hide).

# Roadmap (4 Weeks)

**Last updated:** 2026-12-05 13:00:00 +06:00  
**Constraint:** ~4 weeks total; Lab PC 5 days/week, 6-7 hrs/day, **no overnight runs**.

## Milestones

| Milestone | Target | Exit Criteria | Status |
|---|---|---|---|
| M0 - Repo & documentation scaffold | Week 1 Day 1-2 | Organized repo, docs, logs, hardware files, git initialized | Done |
| M1 - Evidence & spec lock | Week 1 | LoGo verification, design spec v0, dataset candidates, env smoke test | Done (env smoke passed on Lab PC; dataset spec still partially open) |
| M2 - Baseline + router implementation | Week 2 | Full/local/fixed/fusion/HOBR run on tiny data; tests pass | Done at pilot level (500-step pilot runs all 5 variants; HOBR layer-0 fix in progress) |
| M3 - Lab throughput & minimum viable runs | Week 3 | Measured run matrix; core comparisons complete with checkpoints | In progress (throughput measured in pilot; longer run matrix pending) |
| M4 - Analysis & honest write-up | Week 4 | Tables/plots/report, limitations, reproducibility package | Not started |

## Week 1 — Evidence, Setup, Definitions

- [x] Finalize LoGo verification table with exact cited sections/pages.
- [x] Write design spec v0: router, hard vs fusion, budget, training, metrics.
- [x] Collect missing hardware reports (lab `hw_extra.txt`, home later).
- [x] Create/verify Python env on each machine (venv). Record package versions.
- [x] Select smoke-test dataset (WikiText-2 char-level as plumbing baseline).
- [x] Build minimal end-to-end baseline: load data -> train -> eval -> checkpoint -> resume.
- [x] Create GitHub repo and push scaffold.

## Week 2 — Implementation + Correctness

- [x] Implement Full causal attention baseline (M0).
- [x] Implement Local sliding-window attention (M1).
- [x] Implement Fixed local/global hybrid (M2).
- [x] Implement Fusion router baseline (M3, LoGo-style).
- [x] Implement HOBR (hard one-branch) variant (M4).
- [x] Add routing logs: global fraction, gate mean, per-layer stats.
- [x] Run tiny CPU smoke tests (laptop, all 5 variants) + Lab pilot (500 steps).
- [ ] Fix HOBR layer-0 collapse (gate budget regularization) and rerun m3/m4.
- [ ] Add remaining tests: causal mask, overfit tiny batch, seed determinism.

## Week 3 — Lab Measurement + Core Runs

- [x] Measure RTX 3060 throughput, VRAM (pilot: full/local ~103k tok/s, fusion ~45k, hobr ~65k, <2.1 GB VRAM).
- [ ] Freeze realistic run matrix (fits no-overnight schedule).
- [ ] Run core models with same data/config/seed for longer (e.g., 2000 steps x 2 seeds).
- [ ] Checkpoint every 15-30 min; sync to D:/E: and/or GitHub metadata.
- [ ] If HOBR unstable, document failure and keep fusion/baselines.

## Week 4 — Evaluation + Report

- [ ] Compute validation loss/perplexity and learning curves.
- [ ] Analyze routing behavior and budget compliance.
- [ ] Report measured compute: tokens/sec, peak VRAM, latency; no unmeasured speedup claims.
- [ ] Compare HOBR vs fusion vs fixed/local/full.
- [ ] Write limitations, threats to validity, and future work.
- [ ] Package reproducible configs/scripts/docs.

## Cut Rules (if time runs out)

1. **Never cut** Full, Local, Fixed baselines.
2. **Never cut** logging/checkpoint/resume.
3. **Cut first** extra seeds, extra datasets, uncertainty ablation, fancy efficiency kernels.
4. **If HOBR fails** keep fusion router + baselines and report honest negative/unstable result.

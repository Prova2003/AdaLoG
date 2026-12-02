# Roadmap (4 Weeks)

**Last updated:** 2026-12-02 12:16:42 +06:00  
**Constraint:** ~4 weeks total; Lab PC 5 days/week, 6-7 hrs/day, **no overnight runs**.

## Milestones

| Milestone | Target | Exit Criteria | Status |
|---|---|---|---|
| M0 - Repo & documentation scaffold | Week 1 Day 1-2 | Organized repo, docs, logs, hardware files, git initialized | In progress |
| M1 - Evidence & spec lock | Week 1 | LoGo verification, design spec v0, dataset candidates, env smoke test | Not started |
| M2 - Baseline + router implementation | Week 2 | Full/local/fixed/fusion/HOBR run on tiny data; tests pass | Not started |
| M3 - Lab throughput & minimum viable runs | Week 3 | Measured run matrix; core comparisons complete with checkpoints | Not started |
| M4 - Analysis & honest write-up | Week 4 | Tables/plots/report, limitations, reproducibility package | Not started |

## Week 1 — Evidence, Setup, Definitions

- [ ] Finalize LoGo verification table with exact cited sections/pages.
- [ ] Write design spec v0: router, hard vs fusion, budget, training, metrics.
- [ ] Collect missing hardware reports (lab `hw_extra.txt`, home later).
- [ ] Create/verify Python env on each machine (venv/conda). Record package versions.
- [ ] Select smoke-test dataset (small, licensed, easy to download).
- [ ] Build minimal end-to-end baseline: load data -> train -> eval -> checkpoint -> resume.
- [ ] Create GitHub repo and push scaffold.

## Week 2 — Implementation + Correctness

- [ ] Implement Full causal attention baseline.
- [ ] Implement Local sliding-window attention.
- [ ] Implement Fixed local/global hybrid.
- [ ] Implement Fusion router baseline (LoGo-style behavior).
- [ ] Implement HOBR (hard one-branch) variant.
- [ ] Add routing logs: global fraction, entropy, saturated gates, per-layer stats.
- [ ] Add tests: causal mask, shape, overfit tiny batch, checkpoint resume, seed determinism.
- [ ] Run tiny CPU/GPU smoke tests.

## Week 3 — Lab Measurement + Core Runs

- [ ] Measure RTX 3060 throughput, VRAM, max batch/seq len.
- [ ] Freeze realistic run matrix (fits no-overnight schedule).
- [ ] Run core models with same data/config/seed.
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

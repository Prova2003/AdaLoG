# Methodology Plan (No-Assumption, 4-Week)

**Last updated:** 2026-12-02 12:16:42 +06:00  
**Status:** Draft execution plan. No claims assumed. All items labeled Verified / User-reported / To define / To measure / To test.

## 1. Research Objective

Implement and evaluate a small decoder-only LM with a learned context-based router that switches between local and global attention based on context (supervisor goal, user-reported). Compare Hard One-Branch Routing (HOBR) against Fusion routing and fixed baselines under a 4-week constraint.

## 2. Constraints

| Constraint | Value | Status |
|---|---|---|
| Total time | ~4 weeks | User-reported |
| Lab access | 5 days/week, 6-7 hrs/day, no overnight | User-reported |
| Main GPU PC | RTX 3060 12 GB, 32 GB RAM | Partially verified |
| Home GPU PC | GTX 1660 6 GB, 16 GB RAM | Partially verified |
| Current laptop | Intel UHD 620, no CUDA, 8 GB RAM | Verified |
| Evidence rule | No assumption-based decisions/claims | User-confirmed |

## 3. Experimental Design

### 3.1 Models

| ID | Model | Description | Role |
|---|---|---|---|
| M0 | Full | Full causal attention | Upper bound |
| M1 | Local | Sliding-window local attention | Lower bound |
| M2 | Fixed Hybrid | Fixed local/global pattern | Simple baseline |
| M3 | Fusion Router | Local all tokens + selected global fused | LoGo-style baseline |
| M4 | HOBR | Local-only OR global-only per token | Main hypothesis |

### 3.2 Independent Variables

- Attention/routing mechanism (M0-M4).
- Budget/ratio `ρ` (to define/test).
- Router training strategy for hard routing (STE/Gumbel; to test).

### 3.3 Controls (keep constant across core comparison)

- Same dataset/split/tokenizer.
- Same backbone size/config.
- Same optimizer/scheduler/steps (except necessary routing params).
- Same seed(s) and evaluation protocol.
- Same hardware for compared runs (report machine ID).

## 4. Metrics

| Metric | Type | Why | Status |
|---|---|---|---|
| Validation loss / perplexity | Primary | Model quality | To define |
| Routing global fraction | Routing | Budget compliance/collapse | To define |
| Gate entropy / saturation | Routing | Collapse/confidence | To define |
| Tokens/sec | Efficiency | Throughput | To measure |
| Peak VRAM | Efficiency | Feasibility | To measure |
| Latency (if feasible) | Efficiency | Real speed claim check | To measure |

## 5. Procedure

### Phase A — Evidence & Setup (Week 1)
1. Verify LoGo claims and cite sections/pages.
2. Finalize design spec v0 (router, HOBR/fusion, budget, loss, metrics).
3. Collect missing hardware reports (lab/home hw_extra).
4. Setup envs and record versions.
5. Select smoke-test dataset and preprocessing pipeline.
6. Build tiny end-to-end baseline with checkpoint/resume.

**Gate A:** baseline trains, eval runs, checkpoint resumes.

### Phase B — Implementation & Tests (Week 2)
1. Implement M0-M4.
2. Add routing logs and balancing/collapse controls.
3. Write tests: masks, shapes, overfit tiny batch, resume, determinism.
4. Run tiny smoke tests on CPU/laptop and small GPU test on lab/home.

**Gate B:** all 5 models run on tiny data; no mask/leak bugs found.

### Phase C — Measurement & Core Runs (Week 3)
1. Measure throughput/VRAM/max batch/seq len on RTX 3060.
2. Freeze minimum viable run matrix to fit 30-35 lab hrs/week, no overnight.
3. Run M0-M4 core comparison.
4. Checkpoint every 15-30 min; save logs/config/commit/seed.
5. Add 2nd seed only if time permits.

**Gate C:** core comparison complete or partially complete with honest cut log.

### Phase D — Analysis & Report (Week 4)
1. Compile metrics tables/plots.
2. Compare HOBR vs Fusion and baselines.
3. Analyze routing behavior and collapse/failure cases.
4. Report compute honestly (measured only).
5. Write limitations and final claim boundaries.

**Gate D:** reproducible report with no unsupported claims.

## 6. Minimum Viable Run Matrix (template)

| Run ID | Model | Machine | Seq | Batch | Steps/Tokens | Seed | Status |
|---|---|---|---:|---:|---:|---:|---|
| R001 | M0 Full | Lab RTX 3060 | TBD | TBD | TBD | 42 | To measure |
| R002 | M1 Local | Lab RTX 3060 | TBD | TBD | TBD | 42 | To measure |
| R003 | M2 Fixed Hybrid | Lab RTX 3060 | TBD | TBD | TBD | 42 | To measure |
| R004 | M3 Fusion Router | Lab RTX 3060 | TBD | TBD | TBD | 42 | To measure |
| R005 | M4 HOBR | Lab RTX 3060 | TBD | TBD | TBD | 42 | To measure |

## 7. Risk Register

| Risk | Impact | Mitigation |
|---|---|---|
| HOBR unstable / collapses | No main result | STE/Gumbel/balance tuning; keep fusion baseline; report negative result |
| 4-week time insufficient | Incomplete matrix | Minimum viable comparison; cut extras first |
| No overnight runs | Lost progress | checkpoint every 15-30 min; resume tests |
| Python/CUDA env mismatch across PCs | Wasted setup time | record versions; use venv/conda; env docs |
| C: drive low on lab PC | Failed runs | store data/checkpoints on D:/E: |
| Overclaiming novelty | Weak thesis defense | evidence table, claim boundaries, honest limitations |

## 8. Reporting Standard

Every run must include: config, git commit, machine, date/time, seed, dataset version, steps/tokens, metrics, checkpoints, anomalies, and conclusion.

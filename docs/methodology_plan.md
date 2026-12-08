# Methodology Plan (executed / running)

**Last updated:** 2026-12-08  
**Status:** Phases A-C completed at pilot level; main 15-day matrix is **running** (Phase D execution). This keeps the original plan structure but records what was actually done.

## 1. Research Objective

Implement and evaluate a small decoder-only LM with a learned context-based router that allocates global attention under a fixed budget (supervisor goal, user-reported). Compare Hard One-Branch Routing (HOBR) against Fusion routing and fixed baselines.

## 2. Constraints

| Constraint | Value | Status |
|---|---|---|
| Lab access | 5 days/week, 6-7 hrs/day, **no overnight** | Verified (user-reported) |
| Main GPU PC | RTX 3060 12 GB, 32 GB RAM, torch 2.15.0+cu132 | Verified |
| Home GPU PC | GTX 1660 6 GB, 16 GB RAM | Verified (smoke only) |
| Laptop | Intel UHD 620, no CUDA — authoring only | Verified |
| Evidence rule | No assumption-based claims; log everything | Applied |

## 3. Experimental Design

### 3.1 Models (controlled comparison)

| ID | Model | Description | Role |
|---|---|---|---|
| M0 | Full | Full causal attention | Upper bound |
| M1 | Local | Sliding-window local attention (w=32) | Lower bound |
| M2 | Fixed | Even layers local, odd layers full | Fixed hybrid baseline |
| M3 | Fusion | Local all tokens + top-k selected tokens fuse global (`(1-p)*local+p*global`) | LoGo-style baseline |
| M4 | HOBR | Top-k hard local-or-global per token, STE | Main hypothesis |

### 3.2 Independent variables
- Attention/routing mechanism (M0-M4).
- Dataset/task (WT103 LM, PG19-long-range LM, MQAR recall).
- Context length (512 main; 1024 long-context test).
- Scale (6-layer main; 8-layer check).

### 3.3 Controls (held constant within each matrix)
- Same dataset split/tokenizer, same backbone size per matrix, same optimizer/loss family, same step count/seed set per plan, same eval protocol.
- Same machine + git commit recorded in `result.json`/`run_meta.json`.

### 3.4 Metrics
- **Quality:** `final_eval/test_ppl` (LM), `final_eval/test_acc` (MQAR, answer-only; chance 0.0625).
- **Routing:** `frac_global` (must equal rho by top-k), `gate_mean`, per-layer frac/gate means.
- **Compute (measured, not claimed as speedup):** tokens/sec, peak VRAM MB, wall seconds.
- **Reproducibility:** seed, config, git commit, metrics.jsonl, checkpoints.

## 5. Procedure (actual)

### Phase A — Evidence & Setup — DONE
- LoGo verified against local PDF; design spec; envs on lab/home (clean venv); smoke baseline (train+eval+checkpoint+resume). Gate A passed.

### Phase B — Implementation — DONE
- M0-M4 implemented in `src/models/gpt.py` with shared trainer. Routing stats logged. CPU/lab smokes passed. Gate B passed.

### Phase C — Stabilize routing + pilot evidence — DONE
- Fixed threshold-sign bug (v1 invalid) → threshold ratchet collapse (v2/v3) → deterministic top-k (D018, exact budget). Added budget annealing (D020) after routers failed MQAR at fixed 20%.
- Pilot evidence (Lab): 500-step M0-M4; 2000-step WT2 seq-256 2 seeds; seq-512 2 seeds; MQAR v1/v2 fail then v3 annealed success (HOBR 0.9996, fusion 0.9824; full 1.0, local 0.079). Gate C (pilot) passed.

### Phase D — Main matrix (15 days) — RUNNING
- WT103 word-level 30k, 6L d=256 seq512 batch32 20k steps, 6 seeds × 5 models.
- PG19-large 6000 books (shared vocab), 20k steps, 3 seeds × 5 models.
- WT103 seq-1024 long-context, 10k steps, 2 seeds × 4 models.
- 8-layer d=256 scale check, 10k steps, 1 seed × 4 models.
- Assoc MQAR seed 44.
- Execution: `python scripts/run_matrix.py --plan <plan.yaml> --machine-id lab_pc` (crash-safe, auto-resume). See `docs/runbooks/main_run_lab.md`.

### Phase E — Analysis & Report — PENDING
- Aggregate mean±spread over seeds; per-layer routing plots/tables; confirm budget compliance; compare HOBR vs fusion vs baselines; report compute honestly; limitations + reproducibility package.

## 6. Main-Run Matrix (actual, D023)

See `docs/runbooks/main_run_lab.md` for the day-by-day commands. Summary:

| Matrix | Dataset | Models | Seeds | Steps | Notes |
|---|---|---|---|---:|---|
| A | WT103 word-level seq 512 | M0-M4 (5) | 42-47 (6) | 20000 | headline benchmark |
| B | PG19-large seq 512 (shared vocab) | M0-M4 (5) | 42-44 (3) | 20000 | long-range books |
| C | WT103 seq 1024 | M0,M1,M3,M4 (4) | 42-43 (2) | 10000 | context-length effect |
| D | WT103 8-layer scale check | M0,M1,M3,M4 (4) | 42 (1) | 10000 | depth robustness |
| E | Assoc MQAR | M0-M4 (4) | 44 (1 new + 2 done) | 8000 | mechanism proof |

## 7. Risk Register (updated)

| Risk | Status / mitigation |
|---|---|
| HOBR collapse/instability | Mitigated by top-k + budget annealing (D018/D020); monitor per-layer gate means. |
| No overnight runs / crashes | Mitigated: atomic `last.pt` every 1000 steps + auto-resume runner. |
| OOM at seq 1024 | If occurs, rerun that plan with smaller batch (e.g. 16) — noted in runbook. |
| Download failures (PG19) | Prep skips failed books, logs counts in meta.json. |
| Overclaiming | No speedup/SOTA claim; report mean±spread and negative results. |

## 8. Reporting Standard

Every run records: config, git commit, machine, seed, dataset meta, steps/tokens, eval/test metrics, routing stats, throughput, peak VRAM, checkpoint path. Evidence JSONs committed under `docs/worklog/evidence/`.

# Project Context

**Last updated:** 2026-12-08  
**Status:** Living document. Facts are labeled Verified / User-reported / To measure / To test.

## 1. Background

Modern Transformer language models use causal self-attention. Full causal attention lets every token attend to all previous tokens (powerful but expensive as context grows). Local sliding-window attention is cheaper but can miss long-range dependencies. Fixed local/global hybrids apply a rigid pattern.

The supervisor's direction is to build a **dynamic router that can switch between local and global attention based on context**. This project implements and evaluates that direction in a small, controlled, reproducible setup.

## 2. Confirmed Constraints (Verified / User-reported)

| Constraint | Value | Status |
|---|---|---|
| Supervisor goal | Build a dynamic router switching local/global attention based on context | Verified (user-reported, 2026-12-02) |
| Lab access | 5 days/week, 6-7 hours/day, **no overnight runs** | Verified (user-reported) |
| Lab PC | RTX 3060 12 GB, 32 GB RAM, Windows 10, `E:\AdaLoG\.venv` (Python 3.12 + torch 2.15.0+cu132) | Verified |
| Home PC | GTX 1660 6 GB, 16 GB RAM, `H:\AdaLoG\.venv` | Verified (smoke-verify role) |
| Laptop | Authoring/docs only; no project training | Verified (workflow) |
| Workflow | Script-first: author on laptop → push → `git pull` + run on Lab/Home; no manual script paste | User-confirmed |
| Compute window for main run | 15 lab days available (per user, 2026-12-07) | User-reported |

## 3. Research Goal

### Primary goal
Implement and evaluate a small decoder-only LM with a learned per-token/per-layer router that allocates global attention under a fixed budget, and compare hard one-branch routing (HOBR) against fusion and fixed baselines.

### Research questions

| RQ | Question | Status |
|---|---|---|
| RQ1 | Can a learned router match or beat local-only/full baselines on quality under a fixed global-attention budget? | Pilot: yes on MQAR and WT2 seq-512 (2 seeds). Main matrix: running. |
| RQ2 | How does HOBR (local-only OR global-only) compare to fusion (local+global mix)? | Pilot: HOBR ≈ full on MQAR (0.999 vs 1.0); fusion slightly better PPL on WT2 but higher seed variance on MQAR. Main matrix pending. |
| RQ3 | What routing behavior emerges (global fraction, per-layer gate means, collapse)? | Verified: top-k enforces exact 20%; annealing prevents collapse; HOBR concentrates routing in upper layers. |
| RQ4 | What is a feasible, reproducible single-GPU (no-overnight) protocol? | Verified: one-command matrix runner + atomic checkpoints + auto-resume. |

## 4. Non-Goals / Claims to Avoid

- No claim of inventing token-level local/global routing (LoGo prior work exists).
- No SOTA claim.
- No speedup claim (global branch computed naively for all tokens in this implementation).
- No "uncertainty estimator" novelty claim.

## 5. Current Machines

| Machine | Role | GPU | RAM | Status |
|---|---|---:|---:|---|
| Laptop (HP EliteBook 830 G5) | Docs/planning/code authoring only | Intel UHD 620, no CUDA | 7.9 GB | Verified |
| Lab PC (Z490 UD AC) | **Main training runs** | RTX 3060 12 GB | 32 GB | Verified |
| Home PC (H110M-DS2) | Smoke/verification only | GTX 1660 6 GB | 16 GB | Verified (smoke pending re-run) |

## 6. Deliverables (Project Organization)

- Organized GitHub repo with code/docs/configs/scripts/tests.
- Full documentation: context, design, literature, gaps, decisions, open questions, roadmap, conversations, hardware, work log.
- Reproducible experiment configs and logs.
- Final report with honest results and limitations.

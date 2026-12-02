# Project Context

**Last updated:** 2026-12-02 12:16:42 +06:00  
**Status:** Living document. Facts are labeled Verified / User-reported / To verify / To define.

## 1. Background

Modern Transformer language models use causal self-attention. Full causal attention allows every token to attend to all previous tokens, which is powerful but expensive as sequence length grows. Local attention is cheaper but can miss long-range dependencies. Fixed local/global hybrids are a compromise but apply a rigid pattern.

The supervisor's direction is to build a **dynamic router that can switch between local and global attention based on context**. This project investigates that direction in a small, controlled, 4-week setup.

## 2. Confirmed Constraints (User-reported)

| Constraint | Value | Status |
|---|---|---|
| Project duration | ~4 weeks total | Verified (user-reported, 2026-12-02) |
| Lab access | 5 days/week, 6-7 hours/day, no overnight runs | Verified (user-reported, 2026-12-02) |
| Lab PC availability | User has lab PC with them; can run tasks on it | Verified (user-reported, 2026-12-02) |
| Home PC | Available when user gets home; details pending | To measure |
| Supervisor goal | Build dynamic router switching local/global attention based on context | Verified (user-reported, 2026-12-02) |
| Novelty direction | Hard one-branch routing main hypothesis; fusion/fixed/local/full baselines; uncertainty/fixed-budget claims deferred | Verified (user-confirmed recommendation, 2026-12-02) |

## 3. Research Goal

### Primary goal
Implement and evaluate a small decoder-only LM with a learned context-based router that selects local or global attention per token/layer.

### Research questions (draft)

| RQ | Question | Status |
|---|---|---|
| RQ1 | Can a learned context-based router match or improve quality-compute tradeoff vs fixed/local/full baselines in a small-scale setting? | To define precisely |
| RQ2 | How does hard one-branch routing (local-only OR global-only) compare to fusion routing (local+global for selected tokens)? | To test |
| RQ3 | What routing behavior emerges (global fraction, entropy, collapse, layer patterns)? | To test |
| RQ4 | Under 4-week/single-GPU constraints, what is the minimum viable, reproducible experimental protocol? | To define/measure |

## 4. Non-Goals / Claims to Avoid

- No claim of inventing token-level local/global routing (LoGo prior work exists).
- No SOTA claim.
- No speedup claim without measured latency/FLOPs/memory.
- No "uncertainty estimator" novelty claim until defined and tested.
- No ambiguous "fixed computational budget" novelty claim; use precise budget definition.

## 5. Current Machines

See `docs/hardware/`. Summary:

| Machine | Role | GPU | RAM | Status |
|---|---|---:|---:|---|
| Current laptop (HP EliteBook 830 G5) | Docs/planning/light dev | Intel UHD 620, no CUDA | 7.85 GB | Verified |
| Lab PC (Z490 UD AC) | Main GPU training runs | RTX 3060 12 GB | 32.7 GB | Partially verified |
| Home PC (H110M-DS2) | Secondary dev/training/pilots | GTX 1660 6 GB | 16.3 GB | Partially verified |

## 6. Deliverables (Project Organization)

- Organized GitHub repo with code/docs/configs/scripts/tests.
- Full documentation: context, design, literature, gaps, decisions, open questions, roadmap, conversations, hardware, work log.
- Reproducible experiment configs and logs.
- Final report with honest results and limitations.

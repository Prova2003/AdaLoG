# Novelty and Design Spec

**Last updated:** 2026-12-08  
**Status:** Implemented (v1). Novelty is **not** claimed as fact; this records the design difference vs LoGo and the measured evidence boundaries.

## 1. Supervisor Goal (verified, user-reported)

> "Build a dynamic router that can switch between local and global attention based on context."

## 2. Direction (confirmed)

- **Main hypothesis:** Hard One-Branch Routing (HOBR) — per token, local-only OR global-only.
- **Baselines:** Full, Local-only (w=32), Fixed hybrid (even local / odd full), Fusion router (LoGo-style mix).
- **Deferred:** uncertainty estimator; wall-clock speedup claims.

## 3. Claim Discipline (enforced)

| Claim | Allowed now? | Condition |
|---|---:|---|
| LoGo = local for all + selected global fused + budgeted gate | Yes (cited) | `docs/logo_verification.md` |
| HOBR differs from LoGo fusion (hard one-branch vs mix) | Yes | design difference, documented below |
| HOBR is "better" | Only with measured evidence | report per task/seed; no overclaim |
| Speedup / efficiency win | **No** | naive global branch computed for all tokens |
| SOTA / novelty beyond controlled comparison | **No** | small-scale, limited seeds |

## 4. Actual Design (as built)

| Component | Fusion (M3) | HOBR (M4) |
|---|---|---|
| Local branch | computed (all tokens) | computed (all tokens) — naive |
| Global branch | computed (causal) | computed (causal) — naive |
| Router | `p = sigmoid(w·LN(x))` per token/layer | same |
| Selection | top-k by `p`, k = round(rho*B*T) (exact) | same |
| Output (selected) | `(1-p)*local + p*global` | `(1-g)*local + g*global`, `g = hard + (p-p.detach())` (STE) |
| Output (not selected) | `local` | `local` (hard mask = 0) |
| Budget | rho=0.2, annealed 1.0→0.2 over first 25-50% of steps | same |
| Logged | frac_global, gate_mean, per-layer frac/gate | same |

**Key difference vs LoGo (verified):** LoGo fuses local+global for selected tokens and keeps local for others; HOBR forces a hard one-branch decision (STE). Both use a learned gate + explicit budget; LoGo uses adaptive threshold + progressive masking, we use top-k + budget annealing (D018/D020).

## 5. What the pilots showed (evidence, not hype)

- **MQAR (decisive):** full 1.0, local 0.08 (chance), **HOBR 0.9996**, fusion 0.982 (2 seeds, 20% budget). Hard routing can match full attention on a task where local provably fails.
- **WT2 seq-512 (2 seeds):** fusion 3.305 < HOBR 3.347 < local 3.377 < full 3.619 PPL (routers beat local/full; fusion slightly ahead of HOBR; small margins).
- **Routing behavior:** exact 20% budget; HOBR concentrates gate signal in upper layers.
- **Negative/important:** routers were slower (naive global). Fixed 20% budget from step 0 failed (routers stayed at chance) until annealing was added.

## 6. Minimum Defensible Contribution

A controlled, reproducible comparison (same code/data/budget) showing: (1) the router is learnable and stable (top-k+annealing), (2) HOBR vs fusion vs baselines measured honestly on long-range (MQAR/PG19) and LM (WT103) tasks, (3) routing behavior analyzed, (4) limitations stated (no speedup, small scale).

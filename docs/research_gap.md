# Research Gap (Working)

**Last updated:** 2026-12-02 12:16:42 +06:00  
**Status:** Draft; grounded in local LoGo verification and local paper inventory. Not final.

## 1. Problem Gap

Full attention is expensive for long contexts; local attention is cheap but misses long-range dependencies; fixed hybrids are rigid. The supervisor goal asks for a **dynamic router that switches between local and global attention based on context**.

## 2. What Existing Work Already Covers

| Area | Covered by prior work | Evidence status |
|---|---|---|
| Fixed sparse/local-global patterns | Longformer, BigBird, etc. | Legacy KB / to verify |
| Content-based sparse routing | Routing Transformer, etc. | Partial local verification |
| Dynamic trainable sparse attention | NSA, MoBA, DSA, DAM, TCA etc. | Partial/local inventory; verify per paper |
| Token-level local/global routing with fusion | **LoGo** | Verified local PDF |

## 3. Gap Relevant to This Project

LoGo already demonstrates token-level learned local/global routing. Therefore the gap is **not** "first token-level local/global router".

The project-relevant gap is a **small-scale, controlled, reproducible comparison** of:

- **LoGo-style fusion routing** (local always available; selected tokens fuse local+global)
- **Hard one-branch routing (HOBR)** (token uses local-only OR global-only)
- Against fixed/local/full baselines

under a strict 4-week, single-GPU, no-overnight constraint.

## 4. Specific Uncertainties to Resolve

| Uncertainty | Why important | How to resolve |
|---|---|---|
| Does HOBR lose too much local context compared to fusion? | Core risk of claim 1/2/4 | Implement both; compare perplexity and routing behavior |
| Can hard routing be trained stably in small scale? | Practical feasibility | STE/Gumbel toy tests; report instability if occurs |
| Is "uncertainty estimator" better than simple gate? | Screenshot claim 3 | Defer until defined; only ablation if time |
| What does "fixed computational budget" mean precisely? | Screenshot claim 5 ambiguous | Define as ratio/top-k/FLOPs/latency; log realized values |
| Can we get meaningful signal at small model/data scale? | 4-week constraint | Smoke tests; honest null/limited result acceptable |

## 5. Defensible Contribution (if executed well)

- Clear implementation of context-based dynamic routing for supervisor goal.
- Controlled comparison table: Full / Local / Fixed / Fusion / HOBR.
- Evidence-backed analysis of quality-compute-routing behavior.
- Honest limitation report; no overclaim.

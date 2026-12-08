# Research Gap

**Last updated:** 2026-12-08  
**Status:** Grounded in local LoGo verification + pilot evidence. Not a novelty claim.

## 1. Problem

Full attention is expensive for long contexts; local attention is cheap but misses long-range dependencies; fixed hybrids are rigid. The supervisor goal asks for a **dynamic router that switches between local and global attention based on context**.

## 2. What prior work already covers

| Area | Covered by | Evidence |
|---|---|---|
| Fixed/local-global sparse patterns | Longformer, BigBird etc. | legacy KB / to verify in detail |
| Content-based / dynamic sparse routing | Routing Transformer, NSA, MoBA, DSA, DAM, TCA | partial local inventory |
| Token-level local/global routing with fusion + budget | **LoGo** | verified local PDF (`docs/logo_verification.md`) |

**Implication:** this project does **not** claim the first token-level local/global router (LoGo exists).

## 3. Project gap (what we actually test)

A small-scale, controlled, reproducible comparison of:
- **Fusion** (LoGo-style: selected tokens mix local+global) vs
- **HOBR** (hard one-branch: local OR global per token, STE) vs
- **Full / Local / Fixed** baselines,
under a fixed 20% global budget, with routing-behavior analysis, on (a) a controlled long-range recall task (MQAR) and (b) real LM corpora (WT103, PG19-long-range).

## 4. What the evidence so far says

| Question | Pilot evidence (2 seeds) | Status |
|---|---|---|
| Can hard routing be trained stably? | Yes with top-k + budget annealing (D018/D020); threshold/ratchet collapsed | Answered (pilot) |
| Does HOBR lose too much vs fusion? | MQAR: HOBR 0.9996 > fusion 0.9824 (and more seed-stable). WT2 seq-512: fusion 3.305 < HOBR 3.347 PPL (small gap) | Mixed / promising — main matrix needed |
| Can routers match full at 20% budget? | MQAR: yes (HOBR ≈ full, local fails). WT2: routers beat local/full | Pilot yes; main pending |
| Wall-clock speedup? | No (naive global). Not claimed. | Answered (negative for this impl) |

## 5. Defensible contribution (if main matrix confirms)

- A clear, reproducible implementation of context-routed local/global attention (5 variants, one codebase).
- Evidence that hard one-branch routing is trainable and competitive with fusion under an exact budget.
- Routing-behavior analysis + honest compute/limitation reporting.

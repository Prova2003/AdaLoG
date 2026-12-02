# Novelty and Design Spec (v0)

**Last updated:** 2026-12-02 12:16:42 +06:00  
**Status:** Draft. No novelty claimed as fact. All items labeled Verified / User-reported / To define / To test.

## 1. Supervisor Goal (Verified, user-reported)

> "Build a dynamic router that can switch between local and global attention based on context."

## 2. Recommended Direction (User-confirmed)

- **Main hypothesis:** Hard One-Branch Routing (HOBR) — each token uses either local-only or global-only attention output.
- **Mandatory baselines:** Full causal attention, Local-only sliding window, Fixed local/global hybrid, Fusion router (LoGo-style).
- **Deferred:** uncertainty estimator; ambiguous fixed computational budget claim.

## 3. Claim Discipline

| Claim type | Allowed now? | Requirement |
|---|---:|---|
| LoGo has local-all-tokens + selected fusion + gate/threshold budget | Yes, with citation | Cite LoGo PDF |
| HOBR is different from LoGo fusion | Yes, as design difference | Must describe exact behavior |
| HOBR is better than LoGo/fusion | No | Requires measured experiments |
| Uncertainty estimator is novel/better | No | Define formula + implement + compare |
| Fixed computational budget is novel | No | Define precise unit and compare; LoGo already budget-controlled |

## 4. Design Matrix

| Component | Option A (Fusion baseline) | Option B (HOBR hypothesis) | Status |
|---|---|---|---|
| Local branch | Computed for all tokens | Computed only for local-routed tokens (ideal) or masked; **To define** | To define/test |
| Global branch | Computed for selected tokens | Computed only for global-routed tokens (ideal) | To define/test |
| Output | Selected: fuse local+global; unselected: local | Local-only OR global-only per token | To test |
| Router | Learned gate from `h_t` | Same simple gate initially | To define |
| Budget | Target global ratio `ρ` | Same target global ratio `ρ` initially | To define |
| Training stability | Easier (soft/fusion) | Harder; needs STE/Gumbel/temperature/top-k | To test |

## 5. Precise Definitions Needed Before Coding

### 5.1 Router
- Input: hidden state `h_t ∈ R^d` (pre-attention or specified layer norm output). **To define.**
- Output: logits `s_t = W_r h_t + b_r ∈ R^2` or scalar gate. **To define.**
- Decision: `z_t ∈ {local, global}`. **To define.**

### 5.2 Budget
- Use **target global ratio** `ρ` initially (clear, measurable).
- Log realized ratio `f̂`.
- "Fixed computational budget" may only be used after defining unit: token ratio / fixed k / FLOPs / latency. **Deferred.**

### 5.3 Hard Routing Training
- Candidate strategies: Straight-Through Estimator (STE), Gumbel-Softmax, temperature annealing. **To test.**
- Fallback: if unstable, report and use fusion router as working result.

### 5.4 Evaluation
- Primary: validation loss/perplexity.
- Secondary: routing stats, tokens/sec, peak VRAM, measured latency, qualitative routing examples.
- No speedup claim without measurement.

## 6. Minimum Defensible Contribution (if experiments are small)

A controlled small-scale comparison on identical data/configs showing:
1. Dynamic router can be implemented and trained.
2. HOBR vs fusion/fixed/local/full tradeoffs are measured honestly.
3. Routing behavior is analyzed (not just final loss).
4. Limitations are reported clearly.

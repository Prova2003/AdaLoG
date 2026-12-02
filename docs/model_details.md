# Model Details (v0 Draft)

**Last updated:** 2026-12-02 12:16:42 +06:00  
**Status:** Draft spec. Values marked **To measure/To define/To test** are not final.

## 1. Goal

Implement a small decoder-only Transformer LM with a context-based dynamic router that switches between local and global attention.

## 2. Model Variants (Mandatory Comparison)

| ID | Name | Local attention | Global attention | Router | Output | Purpose |
|---|---|---|---|---|---|---|
| M0 | Full | No (full causal) | Yes, all tokens | None | Full causal attention | Upper bound |
| M1 | Local | Yes, window `w` | No | None | Local only | Efficiency/lower bound |
| M2 | Fixed Hybrid | Some layers/heads/tokens by fixed rule | Complement | None | Fixed pattern | Simple baseline |
| M3 | Fusion Router | All tokens | Selected tokens | Learned gate | Local for unselected; fused local+global for selected | LoGo-style baseline |
| M4 | HOBR | Selected local tokens | Selected global tokens | Learned gate | **Local-only OR global-only** | Main hypothesis |

## 3. Common Backbone (v0, to size by measurement)

| Component | Initial v0 candidate | Status | Notes |
|---|---|---|---|
| Architecture | Decoder-only Transformer, pre-LN | To define | Standard small GPT-style |
| Parameters | ~10M-60M | To measure | Must fit RTX 3060 12GB, no overnight |
| Layers | 4-12 | To measure | Start small for smoke tests |
| Hidden size `d` | 256-512 | To measure | |
| Heads | 4-8 | To measure | |
| FFN | 4*d, GELU/SiLU | To define | |
| Vocab/tokenizer | TBD (dataset-dependent) | To define | Keep same across all models |
| Context length | 256/512/1024 | To measure | RTX 3060 constraint |
| Positional encoding | RoPE or learned | To define | Record choice; affects length behavior |
| Dropout | 0.0-0.1 | To define | Small model default |

## 4. Router Spec (v0)

| Field | Proposed v0 | Status |
|---|---|---|
| Input | token hidden state `h_t` (after layer norm / pre-attn) | To define |
| Form | linear `W_r h_t + b_r` -> 2 logits | To define |
| Output | `p_local`, `p_global` or binary `z_t` | To define |
| Granularity | per token, per layer | To define |
| Heads shared? | initially shared across heads | To define |
| Temperature | `τ=1` initial | To test |
| Budget control | target global ratio `ρ` (e.g. 0.1-0.3) | To test |
| Anti-collapse | balancing loss / entropy / min-ratio constraint | To test |

## 5. HOBR vs Fusion

### Fusion Router (M3)
- All tokens compute local attention.
- Selected tokens also compute global attention.
- Selected output: `o = (1-g)*o_local + g*o_global` (or variant). 
- Unselected output: `o_local`.

### HOBR (M4)
- Router chooses one branch per token.
- Output: `o_local` OR `o_global`, never fused.
- Risk: global-only token may lose local context.
- Potential benefit: simpler decision, possible compute savings if only selected branch computed.
- Must log realized branch counts and measure actual latency/memory.

## 6. Loss

| Loss | Formula (v0) | Status |
|---|---|---|
| Language modeling | cross-entropy next-token prediction | To define |
| Routing balance | `λ * (f̂_global - ρ)^2` or equivalent | To define/test |
| Total | `L = L_lm + L_balance` | To define |

## 7. Metrics

| Metric | Purpose | Status |
|---|---|---|
| Validation loss/perplexity | Primary quality metric | To define |
| Global routing fraction per layer | Budget compliance/collapse | To define |
| Gate entropy | Router confidence/collapse | To define |
| Tokens/sec, peak VRAM | Efficiency | To measure |
| Latency (prefill/decode) | Real efficiency claim check | To measure |
| Qualitative routing examples | Interpretability/debug | To test |

## 8. Required Tests

- Causal mask correctness.
- Local window mask correctness.
- Router output shape/probability validity.
- No NaN/inf in forward/backward.
- Tiny-batch overfit.
- Checkpoint save/load/resume equivalence.
- Seed reproducibility (as feasible).
- HOBR gradient flow sanity.

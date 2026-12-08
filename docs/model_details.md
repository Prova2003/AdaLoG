# Model Details (as implemented)

**Last updated:** 2026-12-08  
**Status:** Implemented and pilot-verified. This document describes the *actual* code/config behavior (source of truth: `src/models/gpt.py`, `configs/`).

## 1. Goal

A small decoder-only Transformer LM with a learned per-token/per-layer router that allocates global attention under a fixed budget.

## 2. Model Variants (all compared, same codebase)

| ID | Name | Config `variant` | How attention is computed | Output |
|---|---|---|---|---|
| M0 | Full | `full` | full causal attention for all tokens | global causal |
| M1 | Local | `local` | sliding window (causal, `w` tokens) for all tokens | local only |
| M2 | Fixed | `fixed` | even layers = local, odd layers = full (no router) | fixed pattern |
| M3 | Fusion | `fusion` | local attention for all; router selects top-`k` tokens per layer for global attention | selected: `(1-p)*local + p*global`; others: local |
| M4 | HOBR | `hobr` | local and global attention computed; router hard-selects per token | `(1-g)*local + g*global`, `g = hard + (p - p.detach())` (STE). At eval `hard` is the same top-k mask. |

**Note (honest):** in this implementation the global branch is computed over the full causal context even for routed variants (naive, not query-sparse). Therefore M3/M4 are **not** claimed to be faster; the experiment measures *selection quality under a budget*, not wall-clock speedup.

## 3. Backbone (actual main-run config)

| Component | Pilot (WT2 char) | Main (WT103/PG19) | Scale check |
|---|---|---|---|
| Architecture | decoder-only, pre-LN GPT | same | same |
| Layers | 6 (assoc: 4) | 6 | 8 |
| d_model | 256 (assoc: 128) | 256 | 256 |
| Heads | 4 | 4 | 4 |
| d_ff | 1024 (assoc: 256) | 1024 | 1024 |
| Vocab | 283 (char) / task vocab | 30,000 (word) | 30,000 |
| Max seq len | 256 / 160 (assoc) | 512 (also 1024 long-context run) | 512 |
| Positional encoding | learned absolute (`nn.Embedding(max_len,d)`) | same | same |
| Dropout | 0.1 (assoc: 0.0) | 0.1 | 0.1 |
| Params (measured) | ~6.6M (WT2) / ~0.83M (assoc) | ~21.8M (full), ~21.8M (hobr/fusion) | ~23.9M (full), ~23.9M (hobr) |

d=384 was measured at 2.21 s/step on RTX 3060 (too slow for the 15-day matrix); d=256 is the selected size (D022).

## 4. Router Spec (actual)

| Field | Actual value |
|---|---|
| Input | pre-attention hidden state `h = LN(x)` (per token) |
| Gate | `p = sigmoid(linear(h))` (scalar per token per layer; `gate_dim` exists in config but selection uses `p`) |
| Selection | **top-k**: pick exactly `k = round(budget * B * T)` tokens with highest `p` over the (B,T) batch slice; `frac_global = k/(B*T)` (exact) |
| Budget | `rho` target (0.2). **Annealed** during training: `budget_at(step)=rho_start` linearly to `rho` over `rho_anneal_frac` of steps, then held at `rho`. Eval uses final `rho`. |
| Granularity | per token, per layer (one gate per block) |
| HOBR training | STE: `g = hard_mask + (p - p.detach())` so gradients flow through `p` |
| Fusion training | uses `p` directly as mix weight on selected tokens |
| Collapse handling | top-k enforces exact budget; annealing gives early global signal (D020). Optional `gate_budget_weight` MSE regularizer exists in code (not the main mechanism). |
| Logged stats | `frac_global`, `gate_mean`, `b_th` (the k-th score for top-k), `per_layer_frac_global`, `per_layer_gate_mean` |

## 5. Loss / Training

| Item | Actual |
|---|---|
| LM loss | cross-entropy next-token prediction (full sequence) |
| Assoc task loss | cross-entropy on **answer positions only** (others masked) — `scripts/train_assoc.py` |
| Router aux loss | optional `gate_budget_weight * (mean(p)-rho)^2` (default off in main configs; top-k+anneal is primary) |
| Optimizer | AdamW (`lr` per config, `weight_decay` per config), grad clip 1.0 |
| LR schedule | as configured (constant in these runs; warm/anneal handled via budget anneal for routers) |
| Batching | random contiguous chunks of `seq_len` (LM); whole sequences (assoc) |

## 6. Metrics & Artifacts

| Metric | Meaning |
|---|---|
| `final_eval_loss` / `final_eval_ppl` | validation loss/perplexity (exp of loss) |
| `final_test_loss` / `final_test_ppl` | held-out test loss/perplexity (reported for main runs) |
| `final_eval_acc` / `final_test_acc` | answer-position accuracy (assoc task; chance = 1/16 = 0.0625) |
| `routing_eval.*` | realized frac_global, gate_mean, per-layer frac/gate |
| throughput / VRAM | tokens/sec, peak allocated MB (CUDA) |
| artifacts | `result.json`, `metrics.jsonl`, `run_meta.json`, `checkpoints/last.pt` (atomic), `checkpoints/step*.pt`, `console.log` |

## 7. Required / recommended checks (tests)

- [x] CPU smoke train+eval+checkpoint+resume (`scripts/smoke_toy_train.py`).
- [x] End-to-end M0-M4 pilot runs on Lab GPU (evidence committed).
- [ ] Standalone unit tests: causal-mask no-leak, local-window mask bounds, top-k budget exactness, HOBR STE gradient flow, overfit-tiny-batch, checkpoint resume equivalence (recommended hardening step).

## 8. Known limitations (current)

- Global branch is computed naively for routed variants (no query-sparse kernel) -> no wall-clock speedup claim.
- Absolute learned positions (max_len bound) - adequate for current seq lengths.
- Small-model regime; main-matrix statistical conclusions pending run completion.
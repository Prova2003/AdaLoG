# Literature Review (Working)

**Last updated:** 2026-12-02 12:16:42 +06:00  
**Status:** Working draft. Uses local PDFs in `literature/papers/`. Claims marked Verified (local PDF) / To verify in paper / Legacy KB (unverified). Do not cite as final without checking exact sections/pages.

## 1. Scope

This review focuses on efficient/sparse/dynamic attention methods relevant to a **context-based router that switches between local and global attention** in a small decoder-only LM under a 4-week constraint.

## 2. Core Papers (priority for this project)

| Paper | Year | Local PDF | Key idea | Relevance to our project | Status |
|---|---:|---|---|---|---|
| LoGo: Token-Level Dynamic Local-Global Attention | 2026 (arXiv v1) | `2608.29539v1.pdf` | Token-level gate selects global branch; local branch for all tokens; adaptive threshold budget; progressive masking; query-sparse kernels | **Closest prior work.** Our HOBR differs by using one branch output per token (local-only OR global-only) vs LoGo fusion. | Verified (local extraction) |
| NSA: Natively Trainable Sparse Attention | 2025 | `2502.11089v2.pdf` | Hierarchical dynamic sparse strategy: compression, selection, sliding window; hardware-aligned | Prior dynamic sparse attention; not same two-branch local/global token router. | Verified (partial extraction) |
| MoBA: Mixture of Block Attention | 2025 | `2502.13189v1.pdf` | Block-level attention routing/selection | Dynamic routing, but block granularity differs from token local/global branch choice. | Verified (partial extraction) |
| Routing Transformer | 2021 (TACL) | `tacl_a_00353.pdf` | Content-based sparse attention via k-means clustering | Content-based routing precedent; cluster-level, not local/global branch router. | Verified (partial extraction) |
| Longformer | 2020 | `2004.05150v2.pdf` | Sliding window + task-motivated global tokens | Fixed/local-global pattern baseline lineage. | Legacy KB / To verify |
| BigBird | 2020 | `NeurIPS-2020-big-bird-transformers-for-longer-sequences-Paper.pdf` | Random+window+global sparse attention; theory | Fixed sparse pattern baseline lineage. | Legacy KB / To verify |
| StreamingLLM / attention sinks (if present) | — | check papers | Sink tokens stabilize streaming attention | Not core to HOBR but relevant for long-context local/global behavior | To verify |
| TCA-Attention | 2025 | `2025.findings-acl.242.pdf` | Token/core-token compression-adaptive attention | Dynamic token importance/compression; different mechanism. | To verify |
| DAM: Dynamic Attention Mask | 2025? | `2412.12465v3.pdf` | Dynamic attention mask | Dynamic sparse masking; verify exact mechanism. | To verify |
| DSA: Dynamic Sparse Attention | 2022/other | `2022_TC_Dynamic Sparse Attention for Scalable Transformer Acceleration.pdf` | Input-adaptive sparse attention | Dynamic sparsity precedent; verify training/inference setting. | To verify |

## 3. LoGo — Closest Prior Work (Verified)

From `docs/logo_verification.md`:

- Local branch covers all tokens.
- Learned gate `p_t = sigmoid(x_t^T w_g)`; threshold `b_th` decides global activation.
- Selected tokens fuse local+global: `(1-p)*NormL(oL) + p*NormG(oG)`.
- Unselected tokens use local output.
- Adaptive threshold maintains target global ratio `ρ`.
- Progressive masking stabilizes training.
- Query-sparse kernels for efficiency; KV cache remains dense.

**Implication:** We cannot claim novelty for token-level local/global routing. We can investigate HOBR as a controlled variant and report measured differences.

## 4. Comparison Matrix (Initial)

| Method | Dynamic? | Granularity | Local/global form | Selection signal | Output for selected | Budget control | Closest to our project |
|---|---:|---|---|---|---|---|---|
| Full attention | No | token-token | global | none | full | none | Baseline |
| Local window | No | token-window | local | none | local | window size | Baseline |
| Fixed hybrid | No | layer/head/token pattern preset | local+global fixed | none | depends | fixed pattern | Baseline |
| Longformer/BigBird | No (mostly fixed) | token pattern | sparse/global tokens | task/pattern | pattern-defined | fixed pattern | Baseline lineage |
| Routing Transformer | Yes | cluster | content-based sparse | k-means clustering | cluster attention | clusters/top-k | Related dynamic routing |
| NSA | Yes | hierarchical/block/token | compressed+selected+sliding | learned selection | mixed | selection budget | Related dynamic sparse |
| MoBA | Yes | block | block attention | routing/gating | block-selected | top-k blocks | Related dynamic routing |
| LoGo | Yes | token | local all + selected global | learned gate | **fused local+global** | target ratio via threshold | **Closest** |
| Our HOBR (proposed) | Yes | token | local-only OR global-only | learned gate (simple v0) | **one branch only** | target ratio (v0, to define) | This project |

## 5. Reading Priority

1. LoGo (done initial verification)
2. NSA, MoBA, Routing Transformer (mechanism differences)
3. Longformer, BigBird (fixed baselines)
4. DSA, DAM, TCA, etc. (dynamic sparsity variants)
5. Survey papers in `literure/` for positioning and terminology

## 6. Legacy Material

- `docs/literature_review_master.md` and `docs/legacy_kb/literature_review.md` contain earlier broad summaries. Useful for navigation, but claims should be re-verified before thesis writing.

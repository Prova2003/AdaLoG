# LoGo Verification (Local PDF)

**Last updated:** 2026-12-02 12:16:42 +06:00  
**Source:** `literature/papers/2608.29539v1.pdf` (LoGo: Token-Level Dynamic Local-Global Attention, arXiv:2608.29539v1, extracted locally).  
**Method:** Text extracted with PyMuPDF in this environment. Page/section references below refer to extracted paper text; verify against PDF viewer for final citation formatting.

## Verified Claims

| Claim | Evidence from LoGo paper | Status |
|---|---|---|
| LoGo applies local attention to all tokens | Abstract/Sec.3.2: “all tokens receive efficient local attention over a restricted context window…”; “The local branch covers all tokens…” | Verified (local PDF extraction) |
| Global attention is activated for selected tokens | Abstract: “a learned gate activates global attention with full-context access only for tokens requiring long-range information.” | Verified |
| Gate is a learned preference gate, not an uncertainty estimator | Sec.3.2: `p_t = sigmoid(x_t^T w_g)`; threshold `b_th` gives binary decision `z_t = I[p_t > b_th]`. | Verified |
| Selected tokens fuse local and global outputs | Sec.3.2 fusion: for selected tokens, output is `(1-p_t)*NormL(oL_t) + p_t*NormG(oG_t)`; unselected use `NormL(oL_t)`. | Verified |
| Budget/ratio is controlled by adaptive threshold | Sec.3.2: threshold updated `b_th <- b_th + γ sign(F - ρ)` to maintain target global ratio `ρ`; no auxiliary loss. | Verified |
| Progressive masking stabilizes training | Sec.3.2: threshold initialized negative so all tokens initially activate global attention; gradually introduces sparse routing. | Verified |
| Query-sparse kernels are used for efficiency | Abstract/Sec.3.3: query-sparse Triton kernels; global branch computed only for selected query positions. | Verified |
| LoGo keeps dense KV cache | Sec.3.3: “Memory-wise, LoGo keeps a dense KV cache with O(T) memory…” | Verified |
| LoGo reports scaling/controlled comparisons | Experiments include 200M-3.3B scaling, comparison with Transformer and matched-budget static hybrids, RULER/long-range recall gains. | Verified (high-level) |

## Mapping to User's 5 Screenshot Claims

| # | User claim (confirmed transcription) | Verdict | Notes |
|---|---|---|---|
| 1 | LoGo gives local attention to every token; my project gives local only to local-routed tokens | **Accurate about LoGo**; project difference is real but risky | Global-only token may lose local context. Must ablate. |
| 2 | LoGo selected tokens get global + local; my project gives global only to global-routed tokens | **Partially accurate** | LoGo selected tokens get global and keep local via fusion. |
| 3 | LoGo uses global preference gate; my project uses uncertainty estimator | **Accurate about LoGo gate**; project side undefined | “Uncertainty estimator” must be defined before claiming novelty. |
| 4 | LoGo selected token can use both outputs; my project uses only one output type per token | **Accurate about LoGo**; project difference clear | Hard routing needs stability/gradient strategy. |
| 5 | LoGo budget decides how many tokens get global; my project uses fixed computational budget | **Unclear / not a clear novelty as written** | Both budgeted. Define unit: token ratio, top-k, FLOPs, latency. |

## Caution

- This file is an engineering verification note, not a final citation-ready literature review.
- For thesis writing, cite exact page/section from the PDF and verify quoted text against the original.

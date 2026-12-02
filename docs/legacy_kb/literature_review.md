# Literature Review — Papers, Methods, Results, and Gaps

**Project:** Dynamic Local–Global Attention for Transformer Language Models
**Primary source:** `C:\Users\Prova\Desktop\thesis\literature_review_master.md` (compiled 2026-11-13, 1,063 lines, 28 paper entries)
**PDF source folder:** `C:\Users\Prova\Desktop\thesis\literure\` (folder name is spelled "literure" on disk; this is the actual path)
**Purpose:** A verified-flagging literature record for the thesis. Every entry distinguishes what the compiled file reports from what has been independently checked.
**Supervisor instructions recorded:** **None.** No supervisor has approved the literature selection, the gap analysis, or the novelty framing.

**Document structure.** Part I reproduces the complete relevant source text verbatim from `conversation_archive.md`. Part II is the structured analysis. Part I is the historical record and is not rewritten; Part II may correct arithmetic, flag contradictions, and add structure, and every such intervention is labeled.

**Fidelity note.** Source headings were nested two Markdown levels deeper so that the document hierarchy stays readable. No wording, punctuation, ordering, or typo in the source text was changed. Code blocks and formulas are untouched.

---

## Part I — Complete source text

This part contains the full literature work: the early related-work survey, the complete 28-paper analysis, a second independent 28-paper analysis performed on 2026-11-22, the cross-cutting synthesis, the master-file report, the provenance record of the assistant-generated Related Studies document, and both full statements of the claimed contribution. Nothing is condensed.

### Source inventory

| # | Session | Message | Role | Timestamp (UTC) | Source section | Characters |
|---|---|---|---|---|---|---:|
| I.1 | main thesis | 87 | ASSISTANT | 2026-11-08 08:56:12 UTC | Early related-work survey and positioning | 2,711 |
| I.2 | main thesis | 251 | ASSISTANT | 2026-11-23 05:18:31 UTC | Reading the complete compiled literature file | 291 |
| I.3 | main thesis | 251 | ASSISTANT | 2026-11-23 05:18:31 UTC | Part A: Paper-by-paper analysis of all 28 papers | 24,371 |
| I.4 | main thesis | 251 | ASSISTANT | 2026-11-23 05:18:31 UTC | Part B: Cross-cutting synthesis, gaps, and thesis position | 4,382 |
| I.5 | literature | 148 | ASSISTANT | 2026-11-13 15:41:11 UTC | Completion report for the 28-paper master file | 2,311 |
| I.6 | literature | 249 | ASSISTANT | 2026-11-13 16:04:13 UTC | Creation report for Related_Studies.docx | 2,901 |
| I.7 | literature | 263 | ASSISTANT | 2026-11-22 16:38:04 UTC | Five literature-anchored contributions | 6,430 |
| I.8 | literature | 316 | ASSISTANT | 2026-11-22 16:48:55 UTC | Novel contribution statement mapped against prior work | 6,730 |
| I.9 | literature | 304 | ASSISTANT | 2026-11-22 16:45:43 UTC | Check for newly added papers | 1,072 |
| I.10 | dynamic attention | 602 | ASSISTANT | 2026-11-22 08:16:40 UTC | Independent 28-paper analysis, papers 1–24 | 18,330 |
| I.11 | dynamic attention | 614 | ASSISTANT | 2026-11-22 08:17:49 UTC | Independent 28-paper analysis, papers 25–28 and synthesis | 11,410 |
| I.12 | main thesis | 99 | ASSISTANT | 2026-11-08 16:54:29 UTC | MoBA, NSA, and the first novelty claim | 4,248 |
| I.13 | main thesis | 99 | ASSISTANT | 2026-11-08 16:54:29 UTC | Novelty 2 terms: rare words, paragraph-initial tokens, coreference anchors | 2,584 |

---

### I.1 — Early related-work survey and positioning

*Source: main thesis session, message 87, assistant, 2026-11-08 08:56:12 UTC. Reproduced verbatim below.*

#### 2. Related work you MUST read (and position yourself against)

This is the part where you'd have been blindsided in your defense — there is already a literature trail here. Grouped by idea:

| Family | Papers | What they do |
|---|---|---|
| **Fixed sparse patterns** (foundations) | Sparse Transformer (2019), **Longformer** (2020), BigBird (2020) | Sliding windows + global tokens, fixed by design; Longformer mixes local and global *per token* but by rules, not learning |
| **Fixed hybrid in production** | Gemma 2/3, gpt-oss, Mistral | Interleave sliding-window and full layers at a fixed ratio — proof that local+global stacking is industry standard |
| **Dynamic / learned sparse** (your closest competitors) | **Routing Transformer** (2020), Sparse Sinkhorn Attention (2020), **CoLT5** (2023, Google — routes tokens between "light" and "heavy" attention branches — *very* close in spirit), **MoSA** (2025, expert-choice token routing), **MoBA** (2025, Kimi/Moonshot — dynamically selects historical KV blocks, NeurIPS 2025), **NSA** (2025, DeepSeek — three branches: compressed, selected, sliding window, ACL 2025), **MoGA** (ICLR 2026 — a lightweight learned token router assigns tokens to groups), InfLLM-v2, MiniMax Sparse Attention (2026) | Content-dependent attention support, learned during training |
| **Training infrastructure** | FlashAttention (efficient kernels), **FlexAttention** (PyTorch — lets you express custom attention masks/patterns with near-FlashAttention speed — this is your implementation weapon) | Making custom attention patterns fast without writing Triton kernels |

**Critical implication:** you cannot claim "dynamic selection of local vs global attention" as wholesale novelty. What you *can* legitimately claim (and pass a defense with):

1. **A minimal, clean two-branch formulation** — exactly two stages (local vs global) rather than MoBA/NSA's three complex branches — with systematic ablations of router design (that study doesn't exist in this simple form).
2. **Interpretability analysis**: *what does the router learn?* Which tokens go global (rare words? paragraph-initial tokens? coreference anchors?) — nobody has published a careful linguistic analysis of a simple local/global router.
3. **Compute-adaptive inference**: one trained model whose global-attention budget can be turned up/down at inference to trade accuracy for speed (router threshold as a knob). Production models can't do this; fixed hybrids can't either.
4. **Length generalization** of routers, or training-data properties that make routing learnable at small scale.

Pick 1–2 of these as your thesis claim and the related work becomes your scaffolding instead of your competitor.

---

---

### I.2 — Reading the complete compiled literature file

*Source: main thesis session, message 251, assistant, 2026-11-23 05:18:31 UTC. Reproduced verbatim below.*

I have now read the entire `literature_review_master.md` file — all 28 papers and their detailed analyses. Below is the complete analysis, organized paper-by-paper, followed by a synthesis of gaps and direct relevance to your thesis project.

---

### Literature Review Analysis: All 28 Papers

---

### I.3 — Part A: Paper-by-paper analysis of all 28 papers

*Source: main thesis session, message 251, assistant, 2026-11-23 05:18:31 UTC. Reproduced verbatim below.*

#### Part A: Paper-by-Paper Analysis

For each paper below, I cover: (1) what it does, (2) its methodology, (3) its results, (4) its gaps/limitations, and (5) relevance to your thesis.

---

##### 1. BigBirdSum (Hao, SPIE AIEA 2022)
**What it does:** Uses BigBird's sparse attention (global + sliding window + random) as a sentence encoder for extractive document summarization, plus a standard Transformer document layer.  
**Methodology:** BigBird sentence layer → standard Transformer document layer → sigmoid classification for sentence extraction. Fixed sparse pattern, not learned.  
**Results:** Modest ROUGE gains on CNN/Daily Mail, NYK50, ArXiv. Best R-2 and R-L on NYK50. No latency/FLOPs/memory numbers reported.  
**Gaps:** No ablation of sparse components (w, r, g). Extractive only. No runtime efficiency measurements.  
**Relevance to your thesis:** Shows that fixed sparse patterns (global + local) work for long documents, but the pattern is hand-designed and not per-token adaptive. Your thesis tests whether a learned per-token switch beats such fixed designs.

---

##### 2. Sparse Transformers (Child et al., OpenAI, NeurIPS 2019)
**What it does:** Fixed factorized sparse attention patterns (strided and fixed block patterns with summary cells) reducing O(n²) to O(n√n). Custom block-sparse GPU kernels.  
**Methodology:** Predefined strided/fixed patterns; every (i,j) pair connected via path of length ≤ p+1. Pre-activation residuals, gradient checkpointing.  
**Results:** SOTA on Enwik8, CIFAR-10, ImageNet-64 from raw bytes. ~2.4× faster per iteration on Enwik8.  
**Gaps:** Patterns are data-independent (static). Strided fails on aperiodic text. No data-dependent routing.  
**Relevance to your thesis:** One of the foundational static sparse papers. Your thesis moves from static patterns to dynamic, content-dependent decisions per token.

---

##### 3. Explicit Sparse Transformer / EST (Zhao et al., Peking University, ICLR 2020)
**What it does:** For each query, keeps only top-k attention scores before softmax; masks the rest.  
**Methodology:** Compute full QKᵀ, threshold per row, set non-selected to −∞, softmax over selected. k is a fixed hyperparameter (typically 8).  
**Results:** Small consistent gains on NMT (+0.3–0.5 BLEU), image captioning, enwik8 (1.05 vs 1.06 BPC). Inference ~2× faster than sparsemax.  
**Gaps:** Full QKᵀ matrix still computed — no complexity reduction for long sequences. k must be tuned; performance degrades for large k.  
**Relevance to your thesis:** Shows content-based selection works, but selection is fixed top-k per row, not a learned choice between local and global. Your router learns *which mode* per token, not just which keys.

---

##### 4. Longformer (Beltagy et al., AI2, 2020)
**What it does:** Sliding-window local attention + task-motivated global attention on pre-selected tokens (e.g., [CLS], question tokens). Linear cost O(n·w).  
**Methodology:** Windowed + dilated windowed + symmetric global attention with separate Qg/Kg/Vg projections. Continued MLM pretraining from RoBERTa. LED variant for summarization.  
**Results:** SOTA char-LM on text8/enwik8. SOTA on WikiHop and TriviaQA at the time. LED beats BigBird on arXiv summarization at 16K context.  
**Gaps:** Global-attention locations are task-specific and hand-designed. Fixed pattern, not learned per token.  
**Relevance to your thesis:** The canonical fixed hybrid (local + global). Your thesis replaces the human-fixed global token selection with a learned per-token decision.

---

##### 5. Dynamic Sparse Attention / DSA (Liu et al., UCSB, IEEE Trans. Computers 2022)
**What it does:** A lightweight "prediction path" approximates attention scores and predicts which weights to keep, saving QKᵀ, softmax, and AV on unimportant entries.  
**Methodology:** Shared sparse random projection + small trainable matrices compute approximate scores; masks from top-k/thresholds; joint loss L = L_Model + λ·L_MSE. Custom GPU kernels and DOTA accelerator.  
**Results:** Up to 95% of attention weights masked without accuracy loss on LRA Text Classification. GPU attention speedup 1.97×; DOTA accelerator 152.6× attention speedup.  
**Gaps:** Fine-tuning/model adaptation required. GPU gains need structural (block/vector) sparsity, not fine-grained per-token. New bottleneck shifts to Linear (GEMM) layers.  
**Relevance to your thesis:** Dynamic, input-dependent masking is conceptually close, but DSA predicts *which weights within an attention matrix* to keep, not a choice between local and global branches per token.

---

##### 6. Efficient Classification of Long Documents Using Transformers (Park et al., ACL 2022)
**What it does:** Benchmark comparing sparse/long-document classifiers (Longformer, ToBERT, CogLTX) against simple baselines (BERT truncation, BERT+TextRank, BERT+Random).  
**Methodology:** Six systems on six datasets (Hyperpartisan, 20NewsGroups, EURLEX-57K, etc.), measuring accuracy/F1 plus time and GPU memory.  
**Results:** Complex models beat baselines on only two datasets. Truncating BERT baseline wins on most. Longformer ≈12× slower than BERT.  
**Gaps:** Shows fixed sparse designs often fail to justify their cost on classification. Most datasets place key info within first 512 tokens.  
**Relevance to your thesis:** A cautionary result — fixed sparse hybrids do not automatically win. Your comparison must be rigorous and cost-matched to avoid this pitfall.

---

##### 7. Financial LED Summarization (Khanna et al., FNP @ LREC 2022)
**What it does:** LED (Longformer-Encoder-Decoder) for extractive financial report summarization with sequential fine-tuning (arXiv → FNS).  
**Methodology:** LED-large-16384 fine-tuned as extractive summarizer; input first 8,192 tokens; post-processing extracts matching 1,000 words from source.  
**Results:** Beat prior SOTA on validation (except R-1), but below winning system on official test. Sequential fine-tuning showed no significant benefit.  
**Gaps:** Batch size 1 due to compute limits. Only English UK reports attempted.  
**Relevance to your thesis:** Shows LED/fixed hybrid applied to a real domain, but no learned routing. Low direct relevance to your architecture question.

---

##### 8. DAM: Dynamic Attention Mask (Zhang et al., UNT, Findings of ACL 2025)
**What it does:** Fine-tuning-free method that captures attention maps from a frozen model, derives binary masks per layer/head, and extrapolates them to longer sequences at inference.  
**Methodology:** Frozen model processes inputs truncated to PCL=512; Box-Cox transform + thresholding → binary masks; structural pattern matching against diagonal/vertical patterns; extended masks for longer sequences.  
**Results:** LLaMA 3.2 3B tracks dense accuracy across 3.1K–38.7K tokens where MoA/StreamingLLM degrade. 10.64 GB vs 38.10 GB at 8K on LLaMA 3.2 1B.  
**Gaps:** Masks are derived from a frozen model, not learned jointly during training. Upfront cost of computing full attention maps once.  
**Relevance to your thesis:** Dynamic masks at inference, but not a learned router during training. Your router is trained end-to-end and makes per-token branch choices, not just mask extraction.

---

##### 9. Focal Self-attention (Yang et al., Microsoft Research, 2021)
**What it does:** Vision Transformer — each token attends nearby tokens at fine granularity and distant tokens at coarse pooled granularity (two levels).  
**Methodology:** Window-level attention with sub-window pooling at L granularity levels; learnable per-level relative position bias.  
**Results:** Beats Swin Transformer on ImageNet, COCO, ADE20K. Focal-Base 83.8% Top-1 on ImageNet.  
**Gaps:** Vision domain, not language. Heuristic (not learned) granularity selection. Extra cost from attending coarsened global tokens.  
**Relevance to your thesis:** Demonstrates local+global complementarity, but in vision and with fixed heuristic design, not learned per-token routing in language models.

---

##### 10. Contextual Attention Network / CAN (Azad et al., RWTH Aachen, 2022)
**What it does:** Medical image segmentation — CNN encoder (local) + Transformer branch (global) + contextual attention module that recalibrates CNN features using Transformer signals.  
**Methodology:** Two-stream architecture; boundary heatmap from CNN; ICR and RIC from Transformer; contextual attention module fuses them.  
**Results:** SOTA DSC on ISIC 2017 (0.9164), ISIC 2018 (0.9059), PH2 (0.9414).  
**Gaps:** Medical imaging, not language. No attention efficiency analysis reported.  
**Relevance to your thesis:** Local+global fusion idea, but different domain and no per-token routing.

---

##### 11. Global-local Motion Transformer / GL-Transformer (Kim et al., Seoul National, 2022)
**What it does:** Skeleton-based action learning — global body motion and local joint motion attend to each other in spatial and temporal multi-head attention.  
**Methodology:** Disentangled global/local motion embeddings; spatial-MHA and temporal-MHA; MPDP pretraining objective.  
**Results:** Beats H-transformer and CrosSCLR on NTU-60, NTU-120, NW-UCLA.  
**Gaps:** Skeleton data, not text. Dense full self-attention — no sparsity or efficiency focus.  
**Relevance to your thesis:** Low direct relevance; shows global-local disentanglement concept in another domain.

---

##### 12. Slide-Transformer (Pan et al., Tsinghua, 2023)
**What it does:** Local attention in vision transformers implemented via depthwise convolutions (shift-based Im2Col replacement), plug-in for PVT/Swin/CSwin/NAT.  
**Methodology:** Row-based Im2Col view → depthwise convolutions for shifts; deformed shifting module with re-parameterization.  
**Results:** +1.0 to +2.9 Top-1 on ImageNet across backbones. 3.7–3.9× faster than Im2Col local attention.  
**Gaps:** Vision only. Local-only (no global branch). Fixed neighborhood, not learned.  
**Relevance to your thesis:** Shows efficient local attention implementation, but not your dynamic local/global switch.

---

##### 13. SinkLoRA (Zhang, Monash, 2024)
**What it does:** LongLoRA update — Sink Fixed Attention replaces cyclic shifted sparse attention; global attention over 4 initial "sink tokens"; H2O KV-cache compression.  
**Methodology:** Segmentation & reassembly of shifted head groups + sink tokens (Longformer/BigBird-style global). LoRA fine-tuning.  
**Results:** 92% of full-attention perplexity improvement. Llama2-7B/Llama3-8B near full-attention PPL at 8K. Passkey retrieval up to 33k–36k.  
**Gaps:** Fixed sink tokens (first 4), not learned per-token. Decoding uses full attention.  
**Relevance to your thesis:** Fixed global sink tokens vs your learned per-token global selection. Lower direct relevance.

---

##### 14. GLAFormer (Wang & Gao, Ocean University of China, 2024)
**What it does:** Hyperspectral image change detection — GLAM module splits heads into global (pooled) and local (window) branches; CGFN cross-gated FFN.  
**Methodology:** Channel split; local branch = window self-attention; global branch = average-pooled windows as K/V with original queries.  
**Results:** SOTA on River, Farmland, Hermiston datasets (OA 97.23%–98.95%).  
**Gaps:** Remote sensing, not language. Fixed 3×3 window/pooling sizes. No computational cost reported.  
**Relevance to your thesis:** Local+global parallel branches in another modality; no learned per-token switch.

---

##### 15. Core Context Aware Transformers / CCA (Chen et al., SCUT, ICML 2025)
**What it does:** Plug-and-play attention replacement — groups tokens into core tokens via significance-weighted pooling (global branch) + local window attention (locality module).  
**Methodology:** Group-wise weighted pooling → core tokens; global branch attends core tokens; local branch attends neighbors; concatenated K/V. O(Lm + Ls) complexity. Triton kernel.  
**Results:** LLaMA2-7B-32K LongBench-E 21.86 vs vanilla 22.11; 3.5× faster first-token latency, 46% less memory. Better than MInference/LM-Infinite/StreamingLLM.  
**Gaps:** Slightly below vanilla on RULER average. Coarse global branch depends on pooling quality. Requires fine-tuning.  
**Relevance to your thesis:** Closely related — global+local combination with compression. But CCA compresses globally via core tokens (key-side), whereas your thesis chooses per-token local vs global (query-side). CCA is fixed-group; your router is per-token learned.

---

##### 16. Native Sparse Attention / NSA (Yuan et al., DeepSeek-AI, 2025)
**What it does:** Three branches — compressed coarse tokens, selected fine blocks (top-n), sliding window — fused with learned gates. Hardware-aligned Triton kernels. Natively trainable end-to-end.  
**Methodology:** Block compression (l=32, stride d=16); block selection (l′=64, top-n=16); sliding window (w=512). GQA-optimized kernels.  
**Results:** 27B model matches/exceeds full attention on MMLU, GSM8K, LongBench. Forward up to 9.0× speedup at 64k; decode 11.6× speedup. NIAH perfect up to 64k.  
**Gaps:** Three complex branches, not two. Block-level (not per-token) selection. Efficiency only at long contexts.  
**Relevance to your thesis:** Your closest architectural neighbor but much more complex. Your thesis studies the minimal two-branch (local vs global) version, which NSA does not examine in isolation.

---

##### 17. MoBA: Mixture of Block Attention (Lu et al., Moonshot AI, 2025)
**What it does:** MoE-style gating routes each query to top-k KV blocks. Context split into blocks; gate = inner product of query with mean-pooled block keys.  
**Methodology:** Top-k block selection per query; causal mask preserves current block; FlashAttention + MoE dispatch. Layer-wise hybrid (last few layers full attention).  
**Results:** Llama 3.1 8B extended to 1M context. Near-parity to full attention on RULER@128K, GSM8K, MMLU. Up to 6.5× attention speedup at 1M prefill.  
**Gaps:** Key-side routing (selects what is read), not query-side (chooses how far to look). Gate is non-learned mean-pool inner product. Pure MoBA suboptimal for SFT.  
**Relevance to your thesis:** MoE-style routing concept is directly relevant, but MoBA routes to blocks, not between local and global modes. Your thesis is query-side and binary-mode, which is simpler and distinct.

---

##### 18. Training-free Context-adaptive Attention / TCA (You et al., SCUT, 2026)
**What it does:** Training-free sparse attention — offline calibration sets head sparsity budgets; online token selection retains core context tokens using redundancy metric.  
**Methodology:** Offline: block-level sparsity config search via log-Gaussian sampling. Online: last-token query scores tokens; per-block redundancy sorting; top-t tokens per block retained; local subset = most recent w=4096.  
**Results:** LLaMA3.1-8B RULER@128K avg 88.72 (best among XAttention, FlexPrefill, full). 2.8× speedup, 61% KV-cache reduction.  
**Gaps:** Training-free (no learned router during training). Key-side token retention, not query-side mode choice.  
**Relevance to your thesis:** Shows adaptive sparsity at inference works, but your router is learned during training and makes a mode choice, not token retention.

---

##### 19. LoGo: Token-Level Dynamic Local-Global Attention (Pan et al., CAS/ByteDance, 2026)
**What it does:** **This is the paper most directly relevant to your thesis.** Token-level learned gate activates full-context global attention only for tokens that need it. Adaptive threshold maintains target global ratio without auxiliary losses. Progressive masking stabilizes training. Query-sparse Triton kernels.  
**Methodology:** Local branch (w=128) + global branch (full causal) sharing main projections; per-head lightweight transformation; token-level gate p_t = sigmoid(x_t·w_g); binary decision via layer-specific adaptive threshold b_th updated by b_th ← b_th + γ·sign(F − ρ). ContextNorm normalization; fusion (1−p)·local + p·global.  
**Results:** 3.3B matches/beats full attention (train loss 1.996 vs 2.000). 1.5B matched-budget: LoGo loss 2.112 vs Transformer 2.119, Lambada PPL 7.50 vs 8.36. RULER-32K-CT avg 83.0 vs 78.9 full attention. 1.99× forward+backward speedup at 64K.  
**Gaps:** KV cache stays dense O(T) — no memory savings. Routing shared across heads in a layer (no per-head specialization). Triton kernel slower than dense CUDA FlashAttention except at high sparsity. Caps at 3.3B parameters; no SFT/instruction-tuned evaluation.  
**Relevance to your thesis:** **This is your closest competitor.** LoGo already demonstrates token-level dynamic local-global attention with a learned gate and adaptive threshold. Your thesis must position itself relative to LoGo — either by studying a simpler formulation (two branches, query-side, no decoupled transformations), by adding interpretability analysis of what the router learns, by testing compute-adaptive inference (budget knob), or by focusing on length generalization. You cannot claim novelty for the core idea without acknowledging LoGo.

---

##### 20. Survey on Transformer LRD in Intelligent Document Understanding (Jiang et al., UNSW, ACM Comput. Surv. 2026)
**What it does:** Survey of 67 models for long-range dependency in document understanding, organized into memory-focused, attention-focused, and augmentation-focused families.  
**Methodology:** Systematic review of 200+ candidates (2018–early 2026); taxonomy and comparison tables.  
**Results:** Qualitative synthesis; notes persistence of issues like recency bias, predefined sparsity missing multi-hop dependencies, hierarchical pooling bottlenecks.  
**Gaps:** Survey only, no experiments. Metrics not strictly comparable across papers.  
**Relevance to your thesis:** Useful for related-work framing and taxonomy language; low direct relevance to your architecture.

---

##### 21. MOGA: Multi-Objective Genetic Algorithms (Murata & Ishibashi, 1995)
**What it does:** Genetic algorithm for multi-objective optimization — random-weight scalarization + elite Pareto preservation.  
**Methodology:** Random weights re-specified at every selection event; elitist strategy transfers Pareto-set individuals.  
**Results:** Finds better-distributed Pareto solutions than VEGA and Niched Pareto GA on synthetic problems.  
**Gaps:** 1995, non-neural, small synthetic problems only.  
**Relevance to your thesis:** Low direct relevance. Could be mentioned only if you frame quality-vs-cost as a multi-objective optimization problem (unlikely needed).

---

##### 22. Big Bird (Zaheer et al., Google Research, NeurIPS 2020)
**What it does:** Sparse attention combining random keys + sliding window + global tokens. Linear complexity; provable expressivity (universal approximator, Turing complete under assumptions).  
**Methodology:** Graph-sparsification view of attention. BIGBIRD-ITC (promote tokens to global) and BIGBIRD-ETC (extra global tokens).  
**Results:** SOTA on NQ, TriviaQA, WikiHop. Genomics applications (promoter F1 99.9, chromatin AUC up to 96.1). Handles 8× longer sequences on similar hardware.  
**Gaps:** Decoder retains full attention. Random edges inefficient on hardware. Performance depends heavily on global tokens.  
**Relevance to your thesis:** Fixed global + local + random pattern. Your thesis replaces the fixed global token/random design with a learned per-token choice between just local and global.

---

##### 23. Sparse is Enough in Scaling Transformers (Jaszczur et al., OpenAI/Google, NeurIPS 2021)
**What it does:** Sparse variants of every layer (attention QKV, FFN, loss layer). Terraformer for long sequences with LSH attention + reversible blocks + recurrence.  
**Methodology:** Dynamic sparse FF via learned controller + Straight-Through Gumbel-Softmax. Multiplicative QKV layer + 2D convolution.  
**Results:** Decoding 2.62× (800M) to 37.64× (17B) faster. Perplexity matches dense baseline on C4. Terraformer beats BIGBIRD-RoBERTa on arXiv summarization.  
**Gaps:** Speedups apply to inference only, not training. Gumbel-Softmax slows training. Unbatched CPU decoding only.  
**Relevance to your thesis:** Shows sparsity across layers can match dense at equal params, but not about local-vs-global per-token choice.

---

##### 24. StreamingDialogue (Li et al., Renmin University, NeurIPS 2024)
**What it does:** Dialogue history compression — caches first token, all EoU "conv-attn sinks," and most recent two utterances. SMR/LMR self-learning teaches sinks to store/retrieve content.  
**Methodology:** Llama-2-7B fine-tuning on attention layers only; streaming mask A = first token + all sinks + previous/current utterances.  
**Results:** 4× speedup, 18× memory reduction vs dense with recomputation. Beats StreamingLLM/BigBird/MemBART on dialogue metrics.  
**Gaps:** Dialogue-specific; relies on EoU sink phenomenon. Training stages add cost.  
**Relevance to your thesis:** Low direct relevance; dialogue-specific compression.

---

##### 25. PLG-ViT (Ebert et al., Sensors 2023)
**What it does:** Vision Transformer — parallel local window attention + global attention on pooled "global window," channel splitting, CCF-FFN.  
**Methodology:** 5-stage pyramid; local half = Swin window attention; global half = pooled 14×14 window attention; concatenated + fused.  
**Results:** ImageNet-1K Top-1 83.4%/84.0%/84.5% (Tiny/Small/Base). Beats Swin and ConvNeXt.  
**Gaps:** Vision only. Parallel branches, not learned per-token choice.  
**Relevance to your thesis:** Shows local+global parallel branches work in vision; your thesis studies learned per-token choice in language.

---

##### 26. MVSA: Multi-View and Sliding Attention for Chinese NER (Wang et al., SSRN 2022)
**What it does:** Chinese NER — relative positional encoding (direction + distance), three global views (past/future/whole) fused by weighted ternary fusion, + 7-character sliding window local attention.  
**Methodology:** BERT-wwm + PGAT lexicon features; three masked MHA views; weighted ternary fusion; sliding attention (radius 3); CRF layer.  
**Results:** F1 improvements over TENER baseline on Weibo, MSRA, Resume, OntoNote4 (e.g., Resume 96.78 vs 95.94).  
**Gaps:** Chinese NER only. SSRN preprint, not peer reviewed. Depends on external lexicon.  
**Relevance to your thesis:** Shows local+global combination helps NER, but fixed pattern, not learned routing.

---

##### 27. Routing Transformer (Roy et al., Google Research, TACL 2021)
**What it does:** Content-based sparse attention — queries and keys clustered with online mini-batch spherical k-means; each query attends only to keys in its cluster. Half heads local, half routing.  
**Methodology:** Spherical k-means centroids updated via EMA; layer normalization projects to unit ball; balanced routing via top-n nearest per cluster. O(n^1.5·d) complexity.  
**Results:** Wikitext-103 PPL 15.8 (SOTA, beats Transformer-XL 18.3). PG-19 PPL 33.2 (SOTA, beats Compressive Transformer 33.6). ImageNet-64 3.425 bits/dim (SOTA with half the layers).  
**Gaps:** Slower wall-clock than pure local (TPUs lack sparse kernels). Training directly on long sequences is memory-expensive. Recipe not uniform across tasks (PG-19 uses routing only in last 2 layers).  
**Relevance to your thesis:** Very relevant — content-based routing is the conceptual ancestor of your router. However, Routing Transformer clusters queries/keys into shared clusters (many-to-many), while your thesis routes each token to one of two modes (local vs global). Also, Routing Transformer's routing is key-cluster-based; yours is query-side mode selection.

---

##### 28. Long-Context Efficient Transformers Survey (Liu et al., TechRxiv 2025)
**What it does:** Survey of efficient long-context transformers — sparse attention, low-rank/linearized, memory-augmented, recurrent/segment-based, hybrid/adaptive.  
**Methodology:** Five-category taxonomy; compiles published benchmark numbers (PG-19, NarrativeQA, arXiv, LRA).  
**Results:** Compiled table: PG-19 PPL Transformer 34.5 → Compressive Transformer 26.4 best; LRA avg Nyströmformer 59.5 best. Relative efficiency at 16K: Performer 2.5× speedup best.  
**Gaps:** Preprint, not peer reviewed. No original experiments; numbers assembled from heterogeneous studies. Omits recent state-space models (Mamba).  
**Relevance to your thesis:** Useful for framing the efficiency–expressiveness trade-off and open challenges (interpretability, length generalization, dynamic sparsity) in your related-work chapter.

---

---

### I.4 — Part B: Cross-cutting synthesis, gaps, and thesis position

*Source: main thesis session, message 251, assistant, 2026-11-23 05:18:31 UTC. Reproduced verbatim below.*

#### Part B: Cross-Cutting Synthesis — Gaps and Your Thesis's Position

##### The closest existing work to your idea: LoGo (Paper #19)

LoGo is the single most important paper for you to engage with. It already implements **token-level dynamic local-global attention with a learned gate and adaptive threshold**, and it shows positive results at 200M–3.3B parameters. This means:

- You cannot claim the *core idea* (learned per-token local vs global switch) as wholly novel.
- Your thesis must position itself **relative to LoGo**, not ignore it.

##### Where gaps remain (your possible thesis contributions)

Based on the full literature, here are open questions that your thesis can address:

| Gap | What existing work misses | How your thesis can address it |
|-----|--------------------------|-------------------------------|
| **Interpretability of the router** | LoGo reports allocation patterns qualitatively (sequence beginnings local, sentence starts global, etc.) but no systematic linguistic analysis. | Systematically analyze which tokens choose global (pronouns, paragraph starts, rare words) and correlate with linguistic categories. |
| **Minimal two-branch ablation** | NSA has 3 branches; MoBA routes to blocks; LoGo uses per-head transformation + ContextNorm. No paper studies the bare minimum: two branches (local vs global), per-token, query-side, no extra transformations. | Your thesis studies exactly this minimal formulation with systematic ablations (router temperature, λ, window size, per-layer vs per-token). |
| **Compute-adaptive inference** | LoGo's adaptive threshold maintains a fixed target ratio during training; at inference the ratio is fixed. No paper studies one trained model whose global budget can be turned up/down at inference without retraining. | Your novelty #3: fixed trained router, variable inference budget knob. |
| **Length generalization of routers** | No paper studies whether a content-based router's decisions generalize to inputs longer than training length. | Your novelty #4: train at 2K–4K, evaluate routing quality at 8K–16K. |
| **Small-scale controlled comparison** | All dynamic sparse papers (LoGo, NSA, MoBA) train at 1B+ parameters on large clusters. No controlled small-scale study (70–125M params) compares routed vs fixed hybrid under identical compute. | Your thesis fills this: small model, identical data/schedule/seeds, cost-matched comparisons. |

##### How the literature informs your experimental design

- **Baselines to include:** Pure local, pure global, fixed hybrid (5:1 local/global interleaved, following Longformer/Gemma-style patterns), and LoGo-style token-level routing if you can replicate it.
- **Datasets:** WikiText-103, PG-19 (long-context), Lambada, RULER (needle retrieval), possibly enwik8.
- **Metrics:** Perplexity, RULER score, attention FLOPs, memory, forward/backward speed.
- **Router design lessons:** 
  - LoGo uses an adaptive threshold to maintain target ratio (avoids auxiliary loss). 
  - Routing Transformer uses online k-means (complex). 
  - DSA uses a prediction path (approximate scores). 
  - Your simplest option: small trainable matrix → softmax → gates, with a load-balancing term (from MoE/Switch Transformer literature, not in this file but standard).
- **Hardware constraint:** Your RTX 3060 (12 GB VRAM) limits you to ~70–125M parameter models at 2K–4K context. This matches the "small-scale controlled study" gap above.

##### Relevance summary for your thesis

- **Directly relevant papers:** #19 LoGo (closest competitor), #16 NSA (3-branch dynamic sparse), #17 MoBA (block routing), #4 Longformer (fixed hybrid baseline), #22 BigBird (fixed sparse baseline), #27 Routing Transformer (content-based routing ancestor), #15 CCA (global+local with compression), #5 DSA (dynamic masks), #8 DAM (dynamic masks at inference).
- **Indirectly relevant (domain or design pattern only):** #9, #10, #11, #12, #14, #25, #26 (vision/skeleton/medical/Chinese NER local+global designs).
- **Survey/background papers:** #20, #28 (for related-work framing), #6 (cautionary baseline comparison), #23 (sparse scaling at equal params).

---

**Next step:** Tell me which of these gaps you want to pursue as your thesis novelty, and I will help you formulate the exact research question and the next pillar (Pillar 6: how the model learns — training, loss, and what the router adjusts).

---

### I.5 — Completion report for the 28-paper master file

*Source: literature session, message 148, assistant, 2026-11-13 15:41:11 UTC. Reproduced verbatim below.*

Done. All 28 papers were read in full and the master file is complete and verified.

#### 📄 Output file
**`C:\Users\Prova\Desktop\thesis\literature_review_master.md`** — 156 KB, ~1,060 lines

*(Note: your folder is actually named `literure`, not `literature`, in case you want to rename it.)*

#### What's inside

**Front matter I added for thesis use:**
- **Contents list** — all 28 papers mapped to their PDF filenames
- **Overview at a Glance table** — title, venue/year, one-line contribution, and main datasets for every paper
- **Thematic Map** — the papers grouped into 5 research clusters (foundational static sparse attention → hardware-aligned trainable sparsity → training-free inference acceleration → local–global hybrids across domains → applications/surveys)

**Per-paper detailed analysis (all 28 papers, numbered 1–28):** each entry has exactly the sections you asked for:
- **Abstract** — 3–6 sentence summary of the core claim
- **Dataset(s) Used** — named benchmarks with sizes/domains
- **Methodology** — architecture/approach in detail
- **Results** — quantitative numbers with baselines compared
- **Limitations** — stated and evident ones
- **Future Work** — stated (plus implied directions where not explicit)

**Integrity check passed:** 28 paper sections, and each of the 6 required subsections appears exactly 28 times.

#### A few observations from the analysis
- Your collection traces the evolution of **efficient long-context transformers**: 2019 foundations (Sparse Transformer, Explicit Sparse, Longformer, Big Bird, Routing Transformer) → 2025–2026 LLM-scale work (NSA, MoBA, CCA-Attention, DAM, LoGo).
- Several papers apply the same **local+global attention** pattern in other domains: vision (Focal, PLG-ViT, Slide-Transformer), medical imaging, skeleton action recognition, hyperspectral change detection, and Chinese NER.
- **Paper #21 (MOGA, 1995)** is an outlier — it's a multi-objective genetic algorithm paper with no relation to attention; useful only if your thesis touches evolutionary optimization.
- Papers #20 and #28 are surveys — good anchors for your related-work chapter.

If you'd like, I can also generate a per-paper comparison table (e.g., sparsity type vs. speedup vs. task), a BibTeX reference list, or a synthesized "research gaps" section for your thesis.

---

### I.6 — Creation report for Related_Studies.docx

*Source: literature session, message 249, assistant, 2026-11-13 16:04:13 UTC. Reproduced verbatim below.*

✅ Done. Your **Related Studies** section is ready: **`C:\Users\Prova\Desktop\thesis\Related_Studies.docx`** (~3,900 words, 27 references)

#### How it's structured

| Section | Content |
|---|---|
| **2.1 Fixed Sparse Attention Patterns** | Sparse Transformers, Longformer, Big Bird + applications — establishes the rigidity problem (patterns identical for every token; even Child et al. admit data-independent patterns can't match dense attention) |
| **2.2 Content-Based Selection (Cluster/Head Level)** | Explicit Sparse Transformer, Routing Transformer, Sparse is Enough — adaptive, but at cluster/bucket granularity and uniform budgets |
| **2.3 Natively Trained Dynamic Sparse Attention** | NSA, MoBA, CCA-Attention, and **LoGo — your closest prior work**, discussed in a dedicated paragraph with its exact numbers (RULER-128K 65.4 vs 58.1 full attention) |
| **2.4 Post-Hoc / Inference-Time Sparsity** | DSA, DAM, TCA-Attention, SinkLoRA — dynamic but never learned jointly during pretraining |
| **2.5 Local–Global Beyond Language Modeling** | Focal, PLG-ViT, Slide, CTA-UNet, GL-Transformer, GLAFormer, MVSA — the design principle is validated everywhere, but always hand-fixed |
| **2.6 Content Dependence + Evaluation Pitfalls** | StreamingDialogue's attention sinks (evidence your linguistic premise is real) + Park et al.'s benchmark caution (shapes your equal-budget methodology) |
| **2.7 Surveys & Open Challenges** | Both surveys explicitly call for "dynamic, data-dependent sparsity" — the field itself asks for your thesis |
| **2.8 Research Gaps & Positioning** | **Five numbered gaps (G1–G5) mapped one-to-one onto your five contributions**: granularity, trainability, controlled equal-budget comparison, linguistic interpretability, and length extrapolation — followed by a positioning paragraph |

#### Key decisions I made (flagging so you can veto)

1. **LoGo (Pan et al., 2026) is handled head-on** — it's essentially per-token local/global routing, so pretending otherwise would be a fatal flaw in a viva. The section credits it as the strongest existing evidence for your hypothesis, then cleanly carves out your delta: small controlled scale (70–125M) on standard corpora, systematic linguistic analysis of routing, zero-shot length extrapolation, and per-head routing (LoGo shares its gate across heads).
2. **MOGA (the 1995 genetic algorithm paper) was excluded** — it has no connection to attention and citing it in Related Studies would only raise questions.
3. Formatting: Times New Roman 12pt, 1.5 line spacing, justified body, real Word heading styles (navigation pane works), hanging-indent references. Sections are numbered 2.1–2.8 assuming Related Studies = Chapter 2; tell me if your structure differs and I'll renumber.

Want me to also generate a **BibTeX file** of the 27 references, or a **Chapter 1 Introduction** / **Methodology** draft to match this section?

---

### I.7 — Five literature-anchored contributions

*Source: literature session, message 263, assistant, 2026-11-22 16:38:04 UTC. Reproduced verbatim below.*

Based on the full literature review you now have (28 papers), your thesis makes **five specific, literature-anchored contributions** that together distinguish it from the current state of the art. Below is a summary of what is novel, mapped directly against the papers you collected.

---

#### Core Novel Contribution Statement

> *A controlled, small-scale (70–125M parameter) investigation of a Transformer language model that learns, jointly with next-token prediction and independently for every token, whether to attend through a restricted sliding window or through full global attention — evaluated at equal computational budget against full attention, pure local attention, and a fixed interleaved local/global schedule — with a systematic analysis of what the learned routing decisions correspond to linguistically and whether they remain reliable on inputs longer than those seen during training.*

---

#### How This Differs From Existing Work (Literature-Anchored)

| Closest prior work | What they do | Where your thesis departs (novelty) |
|---|---|---|
| **LoGo** (Pan et al., 2026) — token-level dynamic local-global attention | Learns a per-token gate between a local window (w=128) and full context; matched-budget static-hybrid comparisons; RULER-128K 65.4 vs. 58.1 full attention. | Your work evaluates at a **controlled small scale (70–125M)** on **standard public corpora**, not an in-house 200M–3.3B pretraining corpus; includes **full attention + pure local + fixed interleaved** baselines at *equal compute* (LoGo compares mainly against static hybrids); performs a **systematic linguistic analysis** of routing tokens (pronouns, topic boundaries, etc.) rather than only qualitative pattern description; tests **length extrapolation** beyond training length explicitly. |
| **MoBA** (Lu et al., 2025) | MoE-style routing of queries to top-k KV **blocks**; Llama 3.1 8B → 1M context. | Block-level, not **per-token binary** local-vs-global routing; generation reverts to full attention; very large scale. Your model routes each token individually and trains the router end-to-end from scratch at small scale. |
| **NSA** (Yuan et al., 2025) | Compression + blockwise top-n selection + sliding window, natively trainable 27B model. | Operates on **blocks/groups of tokens**, not independent per-token decisions; 27B / 270B-token pretraining. Your work isolates the per-token routing question at a scale where every variable can be controlled. |
| **CCA-Attention** (Chen et al., 2025) | Pools groups of tokens into significance-weighted **core tokens** (global) + local window. | Group-level compression, not per-token routing; fine-tuning of pretrained LLMs, not training from scratch at small scale. |
| **Routing Transformer** (Roy et al., 2021) | Online spherical k-means clusters queries/keys; each query attends to its cluster. | **Cluster-level** routing; fixed half-routing/half-local head split; not trained to balance local vs. global *budget* per token. |
| **Explicit Sparse Transformer** (Zhao et al., 2020) | Per-query top-k selection before softmax; uniform k=8 for every query. | **Uniform global hyperparameter**, not a learned per-token decision; full QK^T still computed (no complexity reduction). |
| **Longformer / Big Bird / Sparse Transformer** | Fixed sliding-window + random/global patterns, identical for every input. | **Static**; your routing is **content-dependent and learned**. |

---

#### The Five Gaps Your Thesis Fills

These map directly onto the "Research Gaps" section (2.8) I drafted for you:

1. **Granularity of adaptivity** — All reviewed dynamic-attention methods route at cluster, block, head/layer, or group granularity. Only LoGo reaches per-token level, and even there the gate is shared across heads in a layer. Your thesis examines **genuinely per-token, per-head routing** between two discrete attention modes.
2. **Trainability** — Most dynamic schemes are attached after training (DSA, DAM, TCA-Attention) or applied only at inference/fine-tuning (SinkLoRA, MoBA generation). Your router is **learned jointly from scratch** with the language-modeling objective.
3. **Controlled, equal-budget comparison** — Park et al. (2022) show sophisticated sparse models often lose to simple truncation baselines unless comparisons are carefully controlled. No reviewed work compares learned per-token routing, full attention, pure local attention, and a fixed interleaved schedule under **identical conditions and equal computational budget** at small scale.
4. **Interpretability of routing** — The ACM Surveys (Jiang et al., 2026) and TechRxiv survey (Liu et al., 2025) explicitly list interpretability and control as open challenges. No reviewed study systematically connects per-token long-range requests to linguistic situations (e.g., pronominal anaphora, topic boundaries). Your thesis makes this a central analysis.
5. **Length generalization of routing** — Degradation beyond trained length is documented across long-context methods; no per-token design has tested whether learned routing remains reliable on inputs **longer than those seen during training**.

---

#### Why This Is Defensible as a Thesis Contribution

- **It is falsifiable:** You can report whether learned routing beats fixed patterns at equal FLOPs, or not.
- **It is isolated:** At 70–125M parameters you control all variables (data, compute, architecture), avoiding the confounds of 27B+ pretraining runs where routing gains cannot be separated from scale.
- **It is actionable:** If routing decisions align with recognizable linguistic phenomena, it yields design principles for future architectures; if they do not, that is itself a negative result that advances the field (consistent with Park et al.'s call for rigorous baselines).

---

##### One Honest Caveat to Keep in Mind

**LoGo (2026)** is genuinely close prior work — it is the only other paper that learns per-token local-global selection. Your novelty is therefore not "the first ever to do per-token routing," but rather **the first controlled small-scale, equal-compute, linguistically-interpreted, and length-generalization-tested study of per-token local-global routing on standard corpora.** Frame your contribution that way, and it is both honest and defensible.

Would you like me to turn this into a formal **"Contributions" subsection** (numbered 1–5) that you can paste directly into your thesis proposal or Chapter 1?

---

### I.8 — Novel contribution statement mapped against prior work

*Source: literature session, message 316, assistant, 2026-11-22 16:48:55 UTC. Reproduced verbatim below.*

Based on the 28 papers in your literature review, here is the novel contribution of your thesis, stated directly and mapped against the existing work.

---

#### Novel Contribution

**Your thesis provides the first controlled, small-scale investigation of a Transformer language model that learns — jointly with next-token prediction and independently for every token — whether to attend through a restricted sliding window or through full global attention.** It evaluates this per-token learned routing at **equal computational budget** against full attention, pure local attention, and a fixed interleaved local/global schedule, and it analyses what the routing decisions correspond to linguistically and whether they remain reliable on inputs longer than those seen during training.

---

#### How This Differs From Every Paper in Your Review

| Prior work | What they do | Where your thesis departs |
|---|---|---|
| **Sparse Transformer** (Child et al., 2019) | Fixed strided/fixed factorized attention; predefined patterns | Your pattern is **learned per token**, not predefined |
| **Explicit Sparse Transformer** (Zhao et al., 2020) | Per-query top-k before softmax; uniform k=8; full QK^T still computed | Your router decides **per token** whether to use local vs. global; you actually reduce compute |
| **Longformer** (Beltagy et al., 2020) | Sliding window + hand-chosen global tokens ([CLS], question tokens) | Your global access is **decided by the model per token**, not hand-designed per task |
| **Big Bird** (Zaheer et al., 2020) | Global + window + random; fixed graph | Your routing is **content-dependent**, not a static graph |
| **Routing Transformer** (Roy et al., 2021) | Cluster-level routing via k-means; fixed half-routing/half-local split | Your routing is **token-level**, not cluster-level; no fixed head split |
| **Sparse is Enough** (Jaszczur et al., 2021) | Sparsifies FF/QKV; hash-based bucketing | You study **binary local-vs-global attention routing**, not feedforward/QKV sparsity |
| **NSA** (Yuan et al., 2025) | Blockwise compression + selection + sliding window; 27B model | You isolate **per-token binary routing** at a controlled 70–125M scale |
| **MoBA** (Lu et al., 2025) | MoE routing to KV **blocks**; generation reverts to full attention | You route **each token individually** and train end-to-end from scratch |
| **CCA-Attention** (Chen et al., 2025) | Pools **groups** into core tokens | You make a **per-token** local/global choice, not group compression |
| **LoGo** (Pan et al., 2026) — **closest prior** | Per-token gate between local window and full context; large-scale in-house pretraining | Your work adds: **controlled small scale (70–125M)** on **standard public corpora**, full **equal-budget comparison** against full/local/fixed-interleaved, systematic **linguistic analysis** of routing, and explicit **length extrapolation** testing |
| **DSA / DAM / TCA / SinkLoRA** | Post-hoc or inference-time sparsity; not learned during pretraining | Your router is **learned from scratch** with the language-modeling objective |
| **Park et al. (2022)** | Benchmark warning: complex sparse models lose to simple truncation unless compared fairly at equal cost | Your thesis **builds the comparison correctly**: equal compute, standard corpora, multiple baselines |

---

#### The Five Literature Gaps Your Thesis Fills

1. **Granularity of adaptivity** — All dynamic methods in your review route at cluster, block, head/layer, or group granularity. Only LoGo reaches per-token level, and even there the gate is shared across heads. Your thesis examines genuinely **per-token, per-head routing** between two discrete attention modes.

2. **Trainability** — Most dynamic schemes are attached after training or applied only at inference/fine-tuning. Your router is **learned jointly from scratch** with the language-modeling objective.

3. **Controlled, equal-budget comparison** — No reviewed work compares learned per-token routing, full attention, pure local attention, and a fixed interleaved schedule under **identical conditions and equal computational budget** at small scale. Park et al. (2022) show this kind of control is necessary.

4. **Interpretability of routing** — Both surveys (Jiang et al., 2026; Liu et al., 2025) list interpretability as an open challenge. No reviewed study systematically connects per-token long-range requests to linguistic situations (pronouns, topic boundaries). Your thesis makes this central.

5. **Length generalization of routing** — Degradation beyond trained length is documented across long-context methods; no per-token design has tested whether learned routing remains reliable on **inputs longer than those seen during training**.

---

#### Honest Caveat (Important for Your Viva/Defense)

**LoGo (Pan et al., 2026)** is genuinely close prior work — it is the only other paper that learns per-token local-global selection. Your novelty is therefore **not** "the first ever to do per-token routing," but rather **the first controlled small-scale, equal-compute, linguistically-interpreted, and length-generalization-tested study of per-token local-global routing on standard corpora.** Frame your contribution exactly that way and it is both honest and defensible.

---

##### Ready-to-Paste Statement for Your Thesis

> This thesis contributes a controlled experimental study of **dynamic local–global attention** in Transformer language models. Unlike existing sparse-attention methods, which impose fixed patterns (Longformer, Big Bird), route at cluster or block granularity (Routing Transformer, MoBA, NSA), or adapt sparsity only after training (DSA, DAM, TCA-Attention), the proposed model learns, independently for each token and jointly with the language-modeling objective, whether to attend through a sliding window or through full global attention. The study evaluates this design at equal computational budget against full attention, pure local attention, and a fixed interleaved local/global schedule at a controlled 70–125M parameter scale; analyses which tokens request long-range information and whether those decisions align with linguistic phenomena such as pronominal reference and topic boundaries; and tests whether the learned routing generalizes to inputs longer than those seen during training. This addresses five identified gaps in the efficient-attention literature: per-token routing granularity, end-to-end trainability, controlled equal-budget comparison, interpretability of routing decisions, and length extrapolation beyond training context.

Would you like me to expand this into a full **Chapter 1 Introduction** or **Contributions** section with formal numbered claims (Contribution 1, 2, 3...)?

---

### I.9 — Check for newly added papers

*Source: literature session, message 304, assistant, 2026-11-22 16:45:43 UTC. Reproduced verbatim below.*

Confirmed: the folder **`C:\Users\Prova\Desktop\thesis\literure`** still contains exactly **28 files** — the same set I already analyzed. No new papers appear to have been added yet.

Could you do one of the following?

1. **Copy the new PDFs into** `C:\Users\Prova\Desktop\thesis\literure` **and let me know** — I'll immediately read and analyze them and update both the master literature review markdown and the Related Studies section.
2. **Tell me the filenames** (or a different folder path) where the new papers are located.
3. **Double-check** whether the files were saved to a different folder (e.g., a subfolder, or the `thesis` root instead of `literure`).

Once the new PDFs are in place, I'll:
- Read every new paper in full (abstract, datasets, methodology, results, limitations, future work)
- Update `literature_review_master.md` with the new entries (re-numbered and re-indexed)
- Update `Related_Studies.docx` to incorporate any work that changes the gap analysis or closest-prior-work positioning for your thesis

Just drop the files in and say the word.

---

### I.10 — Independent 28-paper analysis, papers 1–24

*Source: dynamic attention session, message 602, assistant, 2026-11-22 08:16:40 UTC. Reproduced verbatim below.*

I've now read and analyzed all 28 papers in the Dynamic Attention folder. Here is my comprehensive analysis:

---

#### Comprehensive Analysis of All 28 Papers in "C:\Users\Prova\Desktop\Dynamic Attention\Papers"

#### Overview

All 28 papers are research papers focused on **efficient attention mechanisms, sparse attention, long-context modeling, and Transformer variants**. The collection spans from 2019 to 2026 and includes papers from top venues (NeurIPS, ACL, TACL, IEEE Transactions on Computers, Sensors, arXiv preprints, techrxiv, SSRN). The common theme is addressing the **quadratic O(n²) computational and memory complexity of standard Transformer self-attention** when processing long sequences.

---

#### Detailed Paper-by-Paper Analysis

##### 1. `1232913.pdf` — "A document-level summary extraction model based on BigBird" (SPIE AIEA 2022)
**Author:** JiaQi Hao, Shandong Technology and Business University
**Pages:** 8

**Key Contributions:**
- Proposes **BigBirdSum**, a hierarchical document-level summary extraction model
- Uses BigBird (sparse attention) at the **sentence encoding layer** and Transformer at the **document encoding layer**
- Four components: input embedding, sentence encoding layer, document encoding layer, classification layer
- BigBird attention combines **random + local (sliding window) + global** attention → O(n) complexity
- [CLS] token aggregates sentence-level features; Transformer captures inter-sentence relationships
- Binary cross-entropy loss for sentence classification (extractive summarization)

**Datasets:** CNN/Daily Mail (310k docs), NYK50 (110k docs), Arxiv (215k docs)
**Results:**
| Dataset | Model | R-1 | R-2 | R-L |
|---------|-------|-----|-----|-----|
| CNN/Daily Mail | BigBirdSum | 42.23 | 19.67 | 39.01 |
| NYK50 | BigBirdSum | 46.76 | 26.45 | 42.71 |
| Arxiv | BigBirdSum | 46.71 | 19.09 | 41.75 |

**Hyperparameters:** batch=64, lr=1e-5, Adam, block length b=64, global attention g=2×b, sliding window w=3×b, random attention r=3×b, BigBird layers=2, Transformer layers=2

---

##### 2. `1904.10509v1.pdf` — "Generating Long Sequences with Sparse Transformers" (OpenAI, 2019)
**Authors:** Rewon Child, Scott Gray, Alec Radford, Ilya Sutskever
**Pages:** 10

**Key Contributions:**
- Introduces **sparse factorizations of the attention matrix** reducing complexity from O(n²) to O(√n × n)
- Two factorized attention schemes for 2D data (strided and fixed block patterns)
- Structured residual blocks and weight initialization for training deeper networks
- Sparse attention kernels for efficient computation
- Recomputation of attention weights during backward pass to reduce memory
- Achieves SOTA on enwik8 (1.00 BPC), text8 (1.10 BPC), CIFAR-10, ImageNet-64
- Can model sequences of 1M+ timesteps

---

##### 3. `1912.11637v1.pdf` — "Explicit Sparse Transformer: Concentrated Attention through Explicit Selection" (Peking University)
**Authors:** Guangxiang Zhao, Junyang Lin, Zhiyuan Zhang, Xuancheng Ren, Qi Su, Xu Sun
**Pages:** 15

**Key Contributions:**
- **Explicit Sparse Transformer** using top-k selection for sparse attention
- Only attends to the k most relevant keys per query, removing irrelevant attention
- Masking: sets non-top-k attention scores to −∞ before softmax
- Evaluated on Neural Machine Translation, Image Captioning, Language Modeling
- Inference speed **2× faster than sparsemax** in Transformer
- Addresses "lack of concentration" in vanilla attention where irrelevant words receive high credit

---

##### 4. `2004.05150v2.pdf` — "Longformer: The Long-Document Transformer" (Allen Institute for AI, 2020)
**Authors:** Iz Beltagy, Matthew E. Peters, Arman Cohan
**Pages:** 17

**Key Contributions:**
- **Longformer** with linear-scaling attention combining sliding window + global attention
- **Sliding window attention:** each token attends to w/2 tokens on each side → O(n×w)
- **Dilated sliding window:** increases receptive field without increasing computation
- **Global attention:** task-motivated (e.g., [CLS] for classification, question tokens for QA)
- Linear projections Qg,Kg,Vg for global attention (separate from sliding window)
- **LED (Longformer-Encoder-Decoder):** encoder-decoder variant for seq2seq tasks (summarization)
- Pretrained from RoBERTa checkpoint with copied position embeddings
- SOTA on text8 (1.00 BPC), enwik8 (0.99 BPC), WikiHop, TriviaQA, arXiv summarization

**Results (LED on arXiv summarization):**
| Model | R-1 | R-2 | R-L |
|-------|-----|-----|-----|
| LED-large (16K) | 46.63 | 19.62 | 41.83 |
| BigBird (4K) | 46.63 | 19.02 | 41.77 |

---

##### 5. `2022.acl-short.79.pdf` — "Efficient Classification of Long Documents Using Transformers" (ACL 2022)
**Authors:** Hyunji Hayley Park, Yogarshi Vyas, Kashif Shah
**Pages:** 8

**Key Contributions:**
- Comprehensive evaluation of long document classification models
- Four approaches: **document truncation (BERT)**, **efficient self-attention (Longformer)**, **chunk representations (ToBERT)**, **key sentence selection (CogLTX)**
- Two novel baselines: **BERT+TextRank**, **BERT+Random**
- Datasets: Hyperpartisan, 20NewsGroups, EURLEX-57K, Book Summary (plus Inverted EURLEX and Paired Book Summary variants)
- **Key finding:** More complex models (Longformer, ToBERT, CogLTX) often fail to outperform simple BERT truncation baseline; sophisticated models are 12× slower (Longformer) and 104× slower (CogLTX) in training

---

##### 6. `2022.fnp-1.10.pdf` — "Transformer-based Models for Long Document Summarisation in Financial Domain" (FNS @ LREC 2022)
**Authors:** Urvashi Khanna, Samira Ghodratnama, Diego Mollá, Amin Beheshti
**Pages:** 6

**Key Contributions:**
- Uses **Longformer-Encoder-Decoder (LED)** for long financial report summarization
- Multi-stage fine-tuning (arXiv → FNS) to avoid catastrophic forgetting
- FNS 2022 dataset: 3,000 training reports (English, Spanish, Greek)
- Extractive summarization, max 1000-word summaries
- Input: first 8192 tokens, target: first 1024 tokens

**Results (validation ROUGE F1):**
| System | R-1 | R-2 | R-L | R-SU4 |
|--------|-----|-----|-----|-------|
| macquarie3 | 0.443 | 0.302 | 0.432 | 0.352 |

---

##### 7. `2022_TC_Dynamic Sparse Attention for Scalable Transformer Acceleration.pdf` — "Dynamic Sparse Attention for Scalable Transformer Acceleration" (IEEE TC 2022)
**Authors:** Liu Liu, Zheng Qu, Zhaodong Chen, Fengbin Tu, Yufei Ding, Yuan Xie
**Pages:** 14

**Key Contributions:**
- **Dynamic Sparse Attention (DSA):** predicts sparse patterns dynamically per input
- Uses a **prediction path** with low-rank approximation and low-precision (INT4/INT2) computation
- Approximates QK^T → predicts sparse masks → saves computation on attention scores, softmax, and output
- **Model adaptation:** jointly fine-tunes model + prediction parameters
- Achieves **90-95% sparsity** without accuracy loss; up to 4.35× computation reduction
- On NVIDIA V100: 1.97× speedup on attention module, 1.71× on end-to-end inference, 0.12% accuracy loss

---

##### 8. `2025.findings-acl.242.pdf` — "DAM: Dynamic Attention Mask for Long-Context LLM Inference Acceleration" (ACL Findings 2025)
**Authors:** Hanzhi Zhang, Heng Fan, Kewei Sha, Yan Huang, Yunhe Feng (UNC)
**Pages:** 14

**Key Contributions:**
- **Dynamic Attention Mask (DAM):** generates adaptive sparse attention masks per attention map
- Two-stage framework:
  1. **Pattern capture:** frozen model processes sequences up to PCL (Pattern Capture Length), applies Box-Cox transformation, thresholds to generate "true masks"
  2. **Extended masks:** structural pattern matching (diagonal + vertical patterns) extrapolated beyond PCL
- Fine-tuning-free, no predefined mask structures
- Preserves heterogeneous attention patterns across layers and heads
- **Results:** matches full attention (0.8011 vs 0.7966 accuracy on LongEval), outperforms MoA, StreamingLLM, H2O at long contexts

---

##### 9. `2107.00641v1.pdf` — "Focal Self-attention for Local-Global Interactions in Vision Transformers" (Microsoft Research, 2021)
**Authors:** Jianwei Yang, Chunyuan Li, Pengchuan Zhang, et al.
**Pages:** 21

**Key Contributions:**
- **Focal self-attention:** fine-grained local attention + coarse-grained global attention
- **Focal Transformer:** multi-scale ViT variant
- Each token attends to closest surroundings at fine granularity, summarized tokens at coarse granularity
- Further away → coarser granularity
- **Results:** 83.5% Top-1 on ImageNet (51.1M params), 83.8% (89.8M params); 58.9 box mAP on COCO; 55.4 mIoU on ADE20K

---

##### 10. `2203.01932v2.pdf` — "Contextual Attention Network: Transformer Meets U-Net" (RWTH Aachen, 2022)
**Authors:** Reza Azad, Moein Heidari, Yuli Wu, Dorit Merhof
**Pages:** 13

**Key Contributions:**
- Medical image segmentation combining CNN (local features) + Transformer (global context)
- **Contextual attention mechanism** adaptively recalibrates feature space
- Image-level Contextual Representation (ICR) + Regional Importance Coefficients (RIC)
- Two-stream pipeline: CNN encoder + Transformer module
- SOTA on medical image segmentation datasets

---

##### 11. `2207.06101v1.pdf` — "Global-local Motion Transformer for Unsupervised Skeleton-based Action Learning" (Seoul National Univ, 2022)
**Authors:** Boeun Kim, Hyung Jin Chang, Jungho Kim, Jin Young Choi
**Pages:** 22

**Key Contributions:**
- **GL-Transformer** for unsupervised skeleton-based action recognition
- **Global and Local Attention (GLA)** mechanism: spatial-MHA and temporal-MHA
- Disentangles global body motion from local joint motions
- **Multi-Interval Pose Displacement Prediction (MPDP)** pretraining strategy
- Trainable spatial-temporal positional embedding applied at every block
- SOTA on NTU-60, NTU-120, NW-UCLA datasets

---

##### 12. `2304.04237v1.pdf` — "Slide-Transformer: Hierarchical Vision Transformer with Local Self-Attention" (Tsinghua University, 2023)
**Authors:** Xuran Pan, Tianzhu Ye, Zhuofan Xia, Shiji Song, Gao Huang
**Pages:** 16

**Key Contributions:**
- **Slide Attention:** efficient local attention module using depthwise convolutions instead of Im2Col
- Re-interprets Im2Col from row-based view (feature shifts) → replaces with depthwise convolutions
- **Deformed shifting module** with re-parameterization for flexible key/value positions
- Efficient on devices without CUDA (MPS, iPhone 12)
- SOTA on image classification, segmentation, detection across Swin, Focal, etc.

---

##### 13. `2406.05678v1 (1).pdf` — "SinkLoRA: Enhanced Efficiency and Chat Capabilities for Long-Context LLMs" (2024)
**Author:** Hengyu Zhang
**Pages:** 22

**Key Contributions:**
- **SinkLoRA:** update of LongLoRA with Sink Fixed Attention (SF-Attn)
- **SF-Attn:** segmentation & reassembly algorithm + global attention on "sink tokens"
- Achieves **92% of perplexity improvement** vs full attention (LongLoRA: 39%)
- Applies **H2O KV cache compression** for inference
- LongAlpaca-Plus dataset: 28,000 entries
- **Results:** 8B-Llama3 with SF-Attn: PPL 5.11 (4K), 4.86 (6K), 4.66 (8K)
- Topic retrieval: matches LongChat-13B with lower fine-tuning cost

---

##### 14. `2411.14109v1.pdf` — Binary extraction failed (PDF likely image-based/scanned)

---

##### 15. `2412.12465v3.pdf` — "Core Context Aware Transformers for Long Context Language Modeling" (ICML 2025)
**Authors:** Yaofo Chen, Zeng You, Shuhai Zhang, Haokun Li, Yirui Li, Yaowei Wang, Mingkui Tan
**Pages:** 20

**Key Contributions:**
- **CCA-Attention:** plug-and-play Core Context Aware Attention
- **Globality-aware pooling:** groups tokens, dynamically compresses each group into one "core token" based on significance
- **Locality-preserving:** incorporates neighboring tokens for local context
- Differentiable fusion of global + local modules
- Complexity: O(Lm + Ls) vs O(L²) for full attention
- **7.9× speedup** at 128K context with compatible accuracy
- Three training strategies: from scratch, full fine-tuning, partial fine-tuning

---

##### 16. `2502.11089v2.pdf` — "Native Sparse Attention: Hardware-Aligned and Natively Trainable Sparse Attention" (DeepSeek-AI, 2025)
**Authors:** Jingyang Yuan, Huazuo Gao, Damai Dai, et al.
**Pages:** 25

**Key Contributions:**
- **NSA:** Natively trainable sparse attention with hardware-aligned optimization
- Three attention paths: **compression** (coarse-grained), **selection** (fine-grained tokens), **sliding window** (local)
- Blockwise top-n token selection
- End-to-end trainable (no discrete operations breaking gradient flow)
- **27B parameter model, 260B tokens pretraining**
- **Results:** surpasses Full Attention on 7/9 general benchmarks; +0.087/+0.051 on multi-hop QA; perfect needle-in-haystack at 64K
- Speedups: 11.6× (decode), 9.0× (forward), 6.0× (backward) at 64K

---

##### 17. `2502.13189v1.pdf` — "MoBA: Mixture of Block Attention for Long-Context LLMs" (MoonshotAI, 2025)
**Authors:** Enzhe Lu, Zhejun Jiang, Jingyuan Liu, et al.
**Pages:** 15

**Key Contributions:**
- **MoBA:** applies Mixture-of-Experts principle to attention mechanism
- Partitions context into blocks; top-k gating routes each query to relevant KV blocks
- **Causality preserved:** no attention to future blocks; current block attention with causal mask
- Seamless transition between full and sparse attention
- Deployed in **Kimi** for long-context requests
- **Results:** scaling law comparable to full attention; sparsity up to 95.31%; computation time scaling much better than Flash Attention at 1M+ sequence length

---

##### 18. `2512.09238v2.pdf` — "Training-free Context-adaptive Attention for Efficient Long Context Modeling" (SCUT, 2026)
**Authors:** Zeng You, Yaofo Chen, Shuhai Zhang, et al.
**Pages:** 12

**Key Contributions:**
- **TCA-Attention:** training-free sparse attention
- Two phases: (1) offline calibration (head-specific sparsity budgets), (2) online token selection (context-adaptive)
- Accelerates **both prefilling and decoding**; reduces KV cache memory
- Bounded approximation error guarantee
- **Results:** 2.8× speedup, 61% KV cache reduction at 128K context
- Head-aware and context-adaptive (different heads have different redundancy patterns)

---

##### 19. `2608.29539v1.pdf` — "LoGo: Token-Level Dynamic Local-Global Attention" (ByteDance/ICT, 2026)
**Authors:** Yuqi Pan, Zheng Li, Bohao Tang, Zhen Qin, Guoqi Li
**Pages:** 22

**Key Contributions:**
- **LoGo:** token-level dynamic local-global attention
- Coupled local + global branches; learned gate predicts global-span preference per token
- Adaptive threshold maintains target global activation ratio
- Progressive masking schedule stabilizes training
- Query-sparse Triton kernels for practical speedups
- **Results:** matches full-attention Transformer scaling (200M–3.3B params); best long-range retrieval on RULER; 83.0 avg at 32K vs 78.9 for Transformer

---

##### 20. `3844505.pdf` — "A Survey on Transformer-Based Long-Range Dependency Modeling in Intelligent Document Understanding" (ACM Comput. Surv. 2026)
**Authors:** Xumu Jiang, Yu Zhang, Alireza Abbasi (UNSW)
**Pages:** 38

**Key Contributions:**
- Comprehensive survey of Transformer-based LRD modeling in IDU
- Taxonomy: **memory-focused**, **attention-focused**, **augmentation-focused** approaches
- Reviews 67 representative models from 200+ candidates (2018–2026)
- Memory-focused: Transformer-XL, Compressive Transformer, ERNIE-Doc, RMT, Cached Transformers, Product Key Memory, etc.
- Attention-focused: BigBird, Longformer, ETC, Star-Transformer, LongT5, LSG, Diffuser, Explicit Sparse Transformer, Routing Transformer, CoLT5, FSA-Transformer, etc.
- Augmentation-focused: Perceiver AR, Megabyte, Unlimiformer, FlashAttention, etc.
- Persistent issues: limited memory persistence, representation bottlenecks, retrieval noise, spatial dependency fidelity

---

##### 21. `MOGA_multi_objective_genetic_algorithms.pdf` — "MOGA: Multi-objective genetic algorithms" (IEEE 1995)
**Authors:** T. Murata, H. Ishibuchi
**Pages:** 6

**Note:** PDF text extraction failed; pages contain placeholder Japanese text "[テキストを入力してください]" (Please enter text). This appears to be a scanned/image-based PDF without extractable text layer.

---

##### 22. `NeurIPS-2020-big-bird-transformers-for-longer-sequences-Paper.pdf` — "Big Bird: Transformers for Longer Sequences" (NeurIPS 2020)
**Authors:** Manzil Zaheer, Guru Guruganesh, Avinava Dubey, et al. (Google Research)
**Pages:** 15

**Key Contributions:**
- **BigBird:** sparse attention reducing quadratic to linear complexity
- Three components: **g global tokens** (attend to all), **w local neighboring tokens** (sliding window), **r random tokens**
- **Theoretical:** universal approximator of sequence functions; Turing complete
- O(1) global tokens provide significant benefits
- Handles sequences **8× longer** than previous approaches on similar hardware
- Applications: QA, summarization, genomics (DNA sequences)
- BIGBIRD-ITC (internal transformer construction) and BIGBIRD-ETC (extended transformer construction)

---

##### 23. `NeurIPS-2021-sparse-is-enough-in-scaling-transformers-Paper.pdf` — "Sparse is Enough in Scaling Transformers" (NeurIPS 2021)
**Authors:** Sebastian Jaszczur, Aakanksha Chowdhery, Afroz Mohiuddin, et al. (Google/University of Warsaw/OpenAI)
**Pages:** 13

**Key Contributions:**
- **Scaling Transformers:** sparse layers for Q, K, V, output + sparse feedforward blocks
- **Dynamic sparsity:** model loads only subset of weights per token during decoding
- Sparse FFN: only 1-in-N activations non-zero; controller determines activation pattern
- Sparse QKV: only √d × d parameters vs d² in dense
- **Results:** 2.62× speedup (800M params), 20× speedup (17B params); matches dense Transformer perplexity
- **Terraformer:** reversible layers + sparse attention for long sequences; competitive with BigBird-Pegasus on arXiv summarization

---

##### 24. `NeurIPS-2024-streamingdialogue-prolonged-dialogue-learning-via-long-context-compression-with-minimal-losses-Paper-Conference.pdf` — "StreamingDialogue: Prolonged Dialogue Learning via Long Context Compression with Minimal Losses" (NeurIPS 2024)
**Authors:** Jia-Nan Li, Quan Tu, Cunli Mao, Zhengtao Yu, Ji-Rong Wen, Rui Yan
**Pages:** 28

**Key Contributions:**
- **StreamingDialogue:** compresses long dialogue history into "conv-attn sinks" (End-of-Utterance tokens)
- EoU tokens (e.g.,

---

### I.11 — Independent 28-paper analysis, papers 25–28 and synthesis

*Source: dynamic attention session, message 614, assistant, 2026-11-22 08:17:49 UTC. Reproduced verbatim below.*

Let me continue with the remaining papers and complete the comprehensive analysis.

---

##### 25. `sensors-23-03447-v3.pdf` — "PLG-ViT: Vision Transformer with Parallel Local and Global Self-Attention" (Sensors 2023)
**Authors:** Nikolas Ebert, Didier Stricker, Oliver Wasenmüller
**Pages:** 22

**Key Contributions:**
- **PLG-ViT:** Parallel Local-Global Vision Transformer backbone
- Fuses **local window self-attention** with **global self-attention** in parallel at each stage
- No shifted windows needed; local and global features computed simultaneously
- **Patch-sampling:** adaptive max- and average-pooling to generate global tokens of fixed window size
- **CCF-FFN:** convolution-based feed-forward network for extra inductive bias
- Hierarchical architecture with CNN stem + 4 stages
- **Results:** ImageNet-1K Top-1: 83.4% (Tiny, 27M), 84.0% (Small, 52M), 84.5% (Base, 91M); outperforms ConvNeXt, Swin Transformer, Focal Transformer

---

##### 26. `ssrn-4255744.pdf` — "Local or global? A novel transformer for Chinese named entity recognition based on multi-view and Sliding attention" (SSRN preprint)
**Authors:** Yuke Wang, Ling Lu, Wu Yang, Yinong Chen
**Pages:** 12

**Key Contributions:**
- **MVSA:** Multi-view and Sliding Attention model for Chinese NER
- **Relative positional encoding** for distance + direction information
- **Three global views:** past (left2right), future (right2left), whole (full-text) with masking
- **Weighted ternary multimodal fusion** to fuse the three global features (superior to binary fusion, Add, Concatenate)
- **Sliding attention:** 7-character block (central + 3 before + 3 after) simulating human reading habits
- **CRF** label prediction layer with Viterbi decoding
- **Results:** F1 scores — Weibo 70.49, MSRA 95.85, Resume 96.78, OntoNote4 82.35, E-commerce 82.3; SOTA among transformer-based models

---

##### 27. `tacl_a_00353.pdf` — "Efficient Content-Based Sparse Attention with Routing Transformers" (TACL 2021)
**Authors:** Aurko Roy, Mohammad Saffar, Ashish Vaswani, David Grangier (Google Research)
**Pages:** 16

**Key Contributions:**
- **Routing Transformer:** content-based sparse attention using online k-means clustering
- Queries and keys clustered; each query attends only to keys in the same cluster
- **Spherical k-means** on unit vectors (LayerNorm with scale/bias disabled)
- Complexity: **O(n^1.5 × d)** vs O(n² × d) for full attention (optimal k = √n)
- Avoids instantiating full attention matrix (unlike sparsemax/entmax approaches)
- **Results:** Wikitext-103 perplexity 15.8 (vs 18.3 baseline); PG-19 perplexity 33.2 (SOTA); ImageNet-64 3.43 bits/dim

---

##### 28. `techrxiv.174431756.65547803_v1.pdf` — "Long-Context Efficient Transformers: A Comprehensive Survey of Techniques, Applications, and Future Directions" (techrxiv, 2025)
**Authors:** Mei Liu, Jianyu Zhang, Yawen Bao, Chen Wang, Qi Chen
**Pages:** 34

**Key Contributions:**
- Comprehensive survey of long-context efficient transformers
- Taxonomy: **(1) Sparse Attention**, **(2) Low-Rank/Linearized Approximations**, **(3) Memory-Augmented**, **(4) Recurrent/Segment-Based**, **(5) Hybrid/Adaptive**
- Sparse Attention: Longformer (window + global), BigBird (local + random + global), Sparse Transformer (block-sparse)
- Low-Rank: Linformer (O(nk)), Performer (kernel trick, O(n))
- Memory-Augmented: Transformer-XL (recurrence), Compressive Transformer, Memformer, ETC
- Recurrent: segment-based processing
- Hybrid/Adaptive: dynamic sparsity selection
- Comparison table of time/memory complexity across methods
- Applications: document summarization, multi-hop QA, retrieval, multimodal tasks

---

#### Complete Paper Inventory (28 Papers Total)

| # | File | Venue/Year | Focus | Key Method |
|---|------|-----------|-------|------------|
| 1 | 1232913.pdf | SPIE 2022 | Document summarization | BigBirdSum (BigBird + Transformer hierarchical) |
| 2 | 1904.10509v1.pdf | OpenAI 2019 | Sequence generation | Sparse factorized attention (O(√n·n)) |
| 3 | 1912.11637v1.pdf | Preprint 2019 | NLP tasks | Explicit Sparse Transformer (top-k selection) |
| 4 | 2004.05150v2.pdf | 2020 | Long documents | Longformer (sliding window + global attention) |
| 5 | 2022.acl-short.79.pdf | ACL 2022 | Document classification | Benchmark of BERT/Longformer/ToBERT/CogLTX |
| 6 | 2022.fnp-1.10.pdf | LREC 2022 | Financial summarization | LED + multi-stage fine-tuning |
| 7 | 2022_TC_...pdf | IEEE TC 2022 | Transformer acceleration | Dynamic Sparse Attention (prediction path) |
| 8 | 2025.findings-acl.242.pdf | ACL 2025 | LLM inference | DAM (Dynamic Attention Mask) |
| 9 | 2107.00641v1.pdf | 2021 | Vision Transformer | Focal self-attention (local + coarse global) |
| 10 | 2203.01932v2.pdf | 2022 | Medical segmentation | Contextual Attention Network (CNN + Transformer) |
| 11 | 2207.06101v1.pdf | 2022 | Skeleton action | GL-Transformer (global-local attention) |
| 12 | 2304.04237v1.pdf | 2023 | Vision Transformer | Slide-Transformer (Slide Attention via depthwise conv) |
| 13 | 2406.05678v1 (1).pdf | 2024 | LLM fine-tuning | SinkLoRA (SF-Attn + H2O KV cache) |
| 14 | 2411.14109v1.pdf | — | — | (Binary/no extractable text) |
| 15 | 2412.12465v3.pdf | ICML 2025 | Long-context LM | CCA-Attention (core context + locality) |
| 16 | 2502.11089v2.pdf | 2025 | LLM sparse attention | NSA (Native Sparse Attention, hardware-aligned) |
| 17 | 2502.13189v1.pdf | 2025 | Long-context LLM | MoBA (Mixture of Block Attention) |
| 18 | 2512.09238v2.pdf | 2026 | LLM inference | TCA-Attention (training-free, context-adaptive) |
| 19 | 2608.29539v1.pdf | 2026 | LLM attention | LoGo (token-level dynamic local-global) |
| 20 | 3844505.pdf | ACM CSUR 2026 | IDU survey | Survey of LRD modeling in document understanding |
| 21 | MOGA_...pdf | IEEE 1995 | Genetic algorithms | MOGA (no extractable text) |
| 22 | NeurIPS-2020-big-bird-...pdf | NeurIPS 2020 | Long sequences | BigBird (global + local + random attention) |
| 23 | NeurIPS-2021-sparse-...pdf | NeurIPS 2021 | Scaling transformers | Scaling Transformers (sparse QKV + FFN) |
| 24 | NeurIPS-2024-streamingdialogue-...pdf | NeurIPS 2024 | Dialogue | StreamingDialogue (conv-attn sinks) |
| 25 | sensors-23-03447-v3.pdf | Sensors 2023 | Vision Transformer | PLG-ViT (parallel local-global attention) |
| 26 | ssrn-4255744.pdf | SSRN | Chinese NER | MVSA (multi-view + sliding attention) |
| 27 | tacl_a_00353.pdf | TACL 2021 | Sparse attention | Routing Transformer (k-means clustering) |
| 28 | techrxiv.174431756.65547803_v1.pdf | techrxiv 2025 | Survey | Survey of long-context efficient transformers |

---

#### Cross-Cutting Themes & Synthesis

##### Core Problem Addressed
All papers address the **quadratic O(n²) time and memory complexity of standard Transformer self-attention**, which becomes prohibitive for long sequences (documents, long-context LLMs, high-resolution vision, extended dialogues).

##### Major Solution Categories

**1. Sparse Attention Patterns (Predefined/Fixed)**
- **Longformer** (2004.05150): sliding window + global attention
- **BigBird** (NeurIPS 2020): global + local (sliding window) + random attention
- **Sparse Transformer** (1904.10509): strided/fixed block factorization
- **Explicit Sparse Transformer** (1912.11637): top-k selection
- **Routing Transformer** (tacl_a_00353): k-means clustering-based routing

**2. Dynamic / Adaptive Sparse Attention (Input-Dependent)**
- **Dynamic Sparse Attention** (2022_TC): prediction path approximates QK^T to predict masks
- **DAM** (2025.findings-acl): Box-Cox transformed masks, pattern matching
- **TCA-Attention** (2512.09238): training-free, head-specific + context-adaptive
- **LoGo** (2608.29539): token-level dynamic local-global with learned gate
- **MoBA** (2502.13189): Mixture of Experts applied to attention blocks

**3. Local + Global Hybrids**
- **Focal Transformer** (2107.00641): fine local + coarse global attention
- **Slide-Transformer** (2304.04237): Slide Attention via depthwise convolutions
- **PLG-ViT** (sensors-23-03447): parallel local-global self-attention
- **MVSA** (ssrn-4255744): multi-view (past/future/whole) + sliding attention
- **GL-Transformer** (2207.06101): global-local attention for skeleton motion

**4. Long-Context LLM Specific**
- **LED** (Longformer-Encoder-Decoder): seq2seq for summarization
- **SinkLoRA** (2406.05678): SF-Attn + H2O KV cache for Llama fine-tuning
- **NSA** (2502.11089): natively trainable sparse attention, hardware-aligned Triton kernels
- **StreamingDialogue** (NeurIPS 2024): conv-attn sinks (EoU tokens) for dialogue compression

**5. Surveys**
- **3844505**: Survey on LRD in Intelligent Document Understanding (38 pages, 67 models)
- **techrxiv**: Survey on long-context efficient transformers

##### Key Quantitative Results Summary

| Paper | Key Metric | Result |
|-------|-----------|--------|
| Longformer | text8 BPC | 1.00 (SOTA) |
| Longformer | enwik8 BPC | 0.99 (SOTA) |
| LED | arXiv R-1/R-2/R-L | 46.63/19.62/41.83 (16K) |
| BigBird | arXiv R-1/R-2/R-L | 46.63/19.02/41.77 (4K) |
| Routing Transformer | Wikitext-103 PPL | 15.8 (vs 18.3) |
| Routing Transformer | PG-19 PPL | 33.2 (SOTA) |
| Sparse Transformers | enwik8 BPC | 1.00 |
| Sparse Transformers | text8 BPC | 1.10 |
| Scaling Transformers | Decoding speedup | 2.62× (800M), 20× (17B) |
| DSA | Attention speedup (V100) | 1.97×; End-to-end 1.71× |
| DSA | Sparsity | 90-95% without accuracy loss |
| SinkLoRA | Perplexity vs full attention | 92% of improvement (vs LongLoRA 39%) |
| NSA | Speedup at 64K | 11.6× decode, 9.0× forward, 6.0× backward |
| MoBA | Sparsity | Up to 95.31% |
| TCA-Attention | Speedup at 128K | 2.8×; KV cache reduction 61% |
| LoGo | RULER-32K avg | 83.0 (vs 78.9 Transformer) |
| CCA-Attention | Speedup at 128K | 7.9× |
| PLG-ViT | ImageNet Top-1 (Base) | 84.5% (91M params) |
| MVSA | Resume NER F1 | 96.78 (SOTA) |
| DAM | LongEval accuracy | 0.7966 (vs 0.8011 full attention) |

##### Common Design Principles
1. **Sparsity reduces compute:** All methods reduce O(n²) to O(n), O(n log n), or O(n^1.5)
2. **Local + Global combination:** Most effective methods combine local (sliding window) attention with global tokens/mechanisms
3. **Hardware awareness:** Newer methods (NSA, MoBA, DSA) focus on Triton kernels, block-wise access, Tensor Core utilization
4. **Training-free approaches:** DAM, TCA-Attention avoid fine-tuning for deployment practicality
5. **Dynamic > Static:** Input-dependent sparse patterns outperform fixed masks on long-context tasks

##### Papers with Extraction Issues
- `2411.14109v1.pdf`: Binary/unextractable (5 pages per PyPDF2)
- `MOGA_multi_objective_genetic_algorithms.pdf`: Image/scanned PDF with placeholder Japanese text (6 pages, no extractable content)

##### Overall Assessment
This collection represents a comprehensive body of work on efficient Transformer attention, spanning from foundational sparse attention (Sparse Transformer, BigBird, Longformer 2019-2020) through vision adaptations (Focal, Slide, PLG-ViT) to modern long-context LLM optimizations (NSA, MoBA, TCA-Attention, LoGo, SinkLoRA, StreamingDialogue, DAM). The field has evolved from **static predefined patterns** → **dynamic input-adaptive patterns** → **hardware-aligned natively trainable sparse attention**, with increasing focus on both **prefilling and decoding acceleration** and **KV cache compression** for LLM deployment.

---

### I.12 — MoBA, NSA, and the first novelty claim

*Source: main thesis session, message 99, assistant, 2026-11-08 16:54:29 UTC. Reproduced verbatim below.*

#### 5. What MoBA and NSA actually do, and where your novelty #1 sits

(One correction to my earlier message first: I wrote "the three complex branches of MoBA/NSA". Strictly, **NSA** has three branches; **MoBA** has essentially two components. Here is each in plain terms.)

##### MoBA (Mixture of Block Attention, Kimi/Moonshot, 2025)

Settings from their paper: history is split into blocks of 512 keys. For a query token t:

1. Chop **all previous tokens** into consecutive chunks ("blocks") of 512 tokens each.
2. Produce one **score for each block**: the query's vector is compared (dot product — same score type attention itself uses) against an average of the key vectors in that block. Because a block with a high average score probably contains keys this query actually finds relevant.
3. **Keep only the top few blocks by score** (for example the best 2–3), and let t attend **only inside those blocks**, plus always the immediately-preceding local 512-token window.

Result: t reads maybe 3×512 = 1,536 tokens out of a 100,000-token history instead of all 100,000 — same information-gathering goal, ~1.5% of the attention work. The **selection is dynamic** (different queries pick different blocks — decided by content similarity scores) and it is **key-side** (it selects what is read, not how far the query looks).

##### NSA (Native Sparse Attention, DeepSeek, 2025)

For each query token, NSA computes **three separate attention outputs and adds them up with three learned gates** (one learned proportion per gate, per token, per head):

1. **Compressed branch (coarse overview)**: the entire history is condensed — every group of 32 tokens is averaged into 1 summary vector; t attends over all those summaries. Cheap: 100k tokens become ~3k summaries. Purpose: a low-resolution overview of the whole history.
2. **Selected branch (fine detail where needed)**: score the history in blocks of 64 tokens by content relevance to t, keep the top 16 blocks, and t attends **exactly inside those 16 blocks** (≈1,024 full-resolution tokens).
3. **Sliding-window branch (local)**: t attends to the standard local window (their setting: last 512 tokens) at full detail.

So NSA charges every query token a small, fixed cost; the *content* decides which 16 blocks are read. "Hardware-aligned" in the title refers to why everything is done in **blocks** rather than individual tokens: GPUs execute attention on contiguous rectangular chunks S Of Memory extremely efficiently; per-token irregular selection would slow the GPU severely, so design choices (32, 64, 512) are dictated partly by GPU efficiency.

##### So what exactly is YOUR novelty #1?

Notice what MoBA and NSA are **not** asking. Both preserve, for every query token, *some* access to the global past (compressed overhead, or a few selected blocks). Neither asks the simpler, cleaner question your project asks:

> **For this particular token, is global access needed at all — or is the local window enough?**

That framing has consequences that make a thesis around it:

- Your decision is **binary and minimal**: two branches, local or global, decided per token per layer. NSA has three interacting branches with block machinery; MoBA always selects top blocks even when unnecessary. Your system has one verifiable design decision instead of several coupled ones — which makes **systematic ablations** (changing one component at a time and re-running) meaningful and clean. Ablation-driven study of the *router itself* does not exist in this simple two-branch form.
- Your decision is **query-side**, theirs are key-side. Query-side choices directly answer "where does the model believe long-range context is needed", which leads into novelty #2.
- Be honest with yourself about scale: they train on billions of tokens on big GPU clusters and claim a new efficient architecture. You train a small model (your RTX 3060 — details in section 8) and contribute a **controlled small-scale study**: does a two-branch dynamic router beat a fixed ratio at equal compute, and what does the router's decision rule look like? That is a legitimate, defensible thesis contribution; it simply is not a "new world-record architecture" claim, and your proposal should not word it as one.

---

---

### I.13 — Novelty 2 terms: rare words, paragraph-initial tokens, coreference anchors

*Source: main thesis session, message 99, assistant, 2026-11-08 16:54:29 UTC. Reproduced verbatim below.*

#### 6. Novelty #2 terms: "rare words", "paragraph-initial tokens", "coreference anchors"

(Also a spelling correction: the term is *coreference* anchors, not "conference" — core·ference, meaning co-referring expressions.)

Novelty #2 is called an **interpretability analysis**: after training, you record the router's gate values for every token in new texts, and check *what kind of tokens received global attention*. If the answer to "which tokens?" turns out to be linguistically meaningful categories, you have shown the network discovered a genuine decision rule rather than random noise — that is the intellectual payoff. The three candidate categories I named:

- **Rare words**: low-frequency words — names ("Bukhara"), technical terms ("anisotropic", "mitochondria"). When the model reaches a rare word, the surrounding few tokens often do not establish what it means or refers to; the explanation typically sits earlier in the document (where the term was first introduced). Frequent words ("the", "and", "was") are predictable from nearby grammar alone. So a meaningful router would tend to send *rare* tokens global and *frequent* tokens local.
- **Paragraph-initial tokens**: the first tokens after a paragraph break. The immediately preceding text belongs to the previous paragraph's topic, so local context is temporarily *misleading*; information from across the document (what the whole text is about) is what helps a new topic sentence. A meaningful router would spike toward global attention at paragraph starts.
- **Coreference anchors**: tokens whose meaning points back to an entity introduced much earlier — principally **pronouns**: "he", "she", "it", "they", "this". Example: *"In 2019 the ministry announced a plan to digitize tax collection. Many districts resisted at first… By 2023, **it** had spread to every district."* Correctly interpreting "it" requires looking back hundreds of tokens to "the plan". **Anchor** here means the pronoun is the point where that back-reference must be resolved, so these tokens are where global attention is genuinely required.

The analysis method, concretely: for every test token you save (a) its gate value, (b) whether it is rare/frequent, (c) whether it starts a paragraph, (d) whether it is a pronoun or a name — then compute correlations/average gate values per category. Even a partial, messy positive result ("paragraph starts and pronouns receive 3× more global weight than random tokens") is a publishable-quality observation for a thesis; a null result documented carefully is still an honest finding.

---

---

## Part II — Structured analysis

## 1. Critical source caveat

`[UNRESOLVED]` The file `literature_review_master.md` is a **secondary compilation**. It contains per-paper summaries of abstract, datasets, methodology, results, limitations, and future work. It was not produced by reading the original PDFs in this session. The AI assistant read the compiled file only. Therefore:

- All numbers, claims, and limitations below are `[LITERATURE]` claims from the compilation.
- They must be checked against the original PDFs before being cited in the thesis.
- The compilation itself may contain transcription errors, misinterpretations, or fabricated details.
- The PDFs are present in the `literure` folder (28 files listed in Section 9), so verification is possible.

`[AI-SUGGESTION]` Before writing the related-work chapter, the researcher should verify at least the following for every cited paper: title, authors, venue, year, the specific numbers cited, and the exact wording of any limitation attributed to the authors.

### 1.1 Provenance of `Related_Studies.docx`

`[ESTABLISHED]` The file `C:\Users\Prova\Desktop\thesis\Related_Studies.docx` was generated by the AI assistant on 2026-11-13 during the literature-review session (message 249). It was **not** supplied by the supervisor and it is not an external requirement. The generation report describes it as approximately 3,900 words with 27 references, organized into fixed sparse patterns, content-based selection, natively trained dynamic sparse attention, post-hoc inference-time sparsity, local–global designs outside language modeling, evaluation pitfalls, and surveys. The full generation report is reproduced in Part I, item I.6.

`[UNRESOLVED]` The document has not been independently verified against the 28 PDFs, and no supervisor has reviewed or approved it. Its 27 references, its characterization of LoGo, and its gap claims must be checked before any of its text is used in the thesis. It is a draft output of this project, not evidence of supervisor approval.

**Correction to earlier records.** Several compaction summaries preserved in `conversation_archive.md` describe `Related_Studies.docx` as “unread” and as a possible source of supervisor-approved requirements. Those statements were accurate before 2026-11-13 but are now outdated. Part I of this document reproduces them verbatim because it is a historical record; this subsection records the corrected status.

### 1.2 Independent second analysis (2026-11-22)

`[ESTABLISHED]` On 2026-11-22 the assistant performed a second full read of the paper collection in `C:\Users\Prova\Desktop\Dynamic Attention\Papers`. The folder contained 32 PDFs; the final report analyzes 28 papers. That analysis is reproduced in Part I, items I.10–I.11. It is independent of `literature_review_master.md` and often reports more numeric detail: dataset sizes, hyperparameters, per-benchmark scores, page counts, and author lists.

`[UNRESOLVED]` The two analyses have not been reconciled. They may disagree on numbers, venue, attribution, or the number of papers analyzed (32 PDFs were found; 28 were reported). Neither analysis was checked against the PDFs in this session. Before citing a number, use the second analysis as a cross-check and then verify against the PDF itself. A disagreement between the two is evidence that verification is required, not evidence that either is correct.

---

## 2. Reference verification policy

Each paper entry below has a **Verification status** line with one of these values:

- **Compiled summary only** — the entry is based solely on `literature_review_master.md`; the original PDF has not been checked in this session.
- **Compiled summary + AI-recalled identifier** — the entry includes an arXiv ID or DOI supplied by the AI from general knowledge, not verified against the PDF or an official database.
- **Identifier present in compiled file** — the DOI or URL was written in the compiled file itself.
- **Identifier missing** — no DOI or URL was recorded in the compiled file; one must be found.

`[AI-SUGGESTION]` arXiv identifiers supplied by the AI should be checked at arxiv.org before citation. DOIs should be checked at doi.org.

---

## 3. Thematic map of the 28 papers

The compiled file groups the papers into five clusters:

1. **Foundational static sparse attention (2019–2021):** Sparse Transformers (#2), Explicit Sparse Transformer (#3), Longformer (#4), Big Bird (#22), Routing Transformer (#27). These establish predefined patterns that reduce quadratic cost.
2. **Hardware-aligned, natively trainable sparse attention for LLMs (2025–2026):** NSA (#16), MoBA (#17), LoGo (#19). These use dynamic, block- or token-level sparsity with custom kernels and train end-to-end.
3. **Inference-only / training-free acceleration:** DSA (#5), DAM (#8), TCA (#18), SinkLoRA (#13). Sparsity is decided at runtime from attention statistics, often without retraining.
4. **Local–global hybrid attention across domains:** Focal (#9), PLG-ViT (#25), Slide-Transformer (#12) in vision; CAN (#10) in medical segmentation; GL-Transformer (#11) in skeleton action; GLAFormer (#14) in hyperspectral imaging; MVSA (#26) in Chinese NER. The same local+global design pattern appears outside language modeling.
5. **Applications, compression, and surveys:** BigBirdSum (#1), financial LED (#7), long-document classification benchmark (#6), StreamingDialogue (#24), Sparse is Enough (#23), the two surveys (#20, #28), and MOGA (#21), which is an unrelated 1995 genetic-algorithm paper (see Section 8).

---

## 4. Paper-by-paper analysis

### Paper 1 — A document-level summary extraction model based on BigBird

- **Citation:** JiaQi Hao (2022). "A document-level summary extraction model based on BigBird." Proc. SPIE Vol. 12329, Third International Conference on Artificial Intelligence and Electromechanical Automation (AIEA 2022). DOI: 10.1117/12.2646928 (identifier present in compiled file).
- **Source PDF:** `1232913.pdf`.
- **Verification status:** Compiled summary only. DOI from compiled file; not resolved in this session.
- **Problem:** Single-model extractive summarizers lack multi-level feature representation for long documents.
- **Method:** BigBirdSum: BigBird sparse-attention sentence encoder (global + sliding window + random attention) followed by a standard Transformer document encoder and a sigmoid sentence-scoring layer. Input up to 4,096 tokens. Hyperparameters: Adam, LR 1e-5, batch 64, block length 64, 2 BigBird layers, 2 Transformer layers.
- **Datasets:** CNN/Daily Mail (310k documents), NYK50 (110k), ArXiv (215k).
- **Results:** CNN/Daily Mail ROUGE-1/2/L 42.23/19.67/39.01; NYK50 46.76/26.45/42.71; ArXiv 46.71/19.09/41.75. Modest and inconsistent gains over BERTSUM, HIBERT, LED, BigBird. No latency, FLOPs, or memory measurements.
- **Limitations:** No ablation of sparse components; extractive only; no runtime measurements; short paper; no significance testing.
- **Relevance to thesis:** Demonstrates fixed sparse attention (local + global + random) for long documents. Does not study learned per-token routing. Useful as an application example, not as a methodological competitor.

---

### Paper 2 — Generating Long Sequences with Sparse Transformers

- **Citation:** Rewon Child, Scott Gray, Alec Radford, Ilya Sutskever (2019). "Generating Long Sequences with Sparse Transformers." arXiv:1904.10509; NeurIPS 2019 (venue unverified). Identifier: arXiv:1904.10509 (AI-recalled, not verified in this session).
- **Source PDF:** `1904.10509v1.pdf`.
- **Verification status:** Compiled summary + AI-recalled identifier.
- **Problem:** Full attention is quadratic in sequence length.
- **Method:** Factorized sparse attention with predefined strided and fixed patterns. Two attention heads: one local, one strided or block-summary. Complexity O(n√n). Pre-activation residual blocks, gradient checkpointing, custom block-sparse GPU kernels, mixed precision.
- **Datasets:** CIFAR-10 (as byte sequences), Enwik8 (character-level), ImageNet-64, classical music audio.
- **Results:** CIFAR-10 2.80 bits/dim; Enwik8 0.99 bits/dim at 12,288 context; ImageNet-64 3.44 bits/dim; audio up to 1,048,576 timesteps. Fixed sparse attention ~2.4× faster per iteration than dense on Enwik8.
- **Limitations:** Patterns are data-independent; strided attention fails on aperiodic text (1.13 vs 1.00 bits/dim); fixed attention costs more than strided; sample quality degrades for very long audio; no understanding/transfer evaluation.
- **Relevance to thesis:** Foundational static sparse work. Establishes the problem and the pattern-based solution that the thesis replaces with a learned per-token decision.

---

### Paper 3 — Explicit Sparse Transformer (EST)

- **Citation:** Guangxiang Zhao, Junyang Lin, Zhiyuan Zhang, Xuancheng Ren, Qi Su, Xu Sun (2019/2020). "Explicit Sparse Transformer: Concentrated Attention through Explicit Selection." arXiv:1912.11637; ICLR 2020. Identifier: arXiv:1912.11637 (AI-recalled).
- **Source PDF:** `1912.11637v1.pdf`.
- **Verification status:** Compiled summary + AI-recalled identifier.
- **Problem:** Vanilla attention assigns credit to all context elements, distracting from the most relevant.
- **Method:** For each query row, keep only the top-k attention scores before softmax; mask the rest to negative infinity. k is a small fixed hyperparameter (typically 8). Applied to self-attention and cross-attention.
- **Datasets:** WMT 2014 En-De, IWSLT 2015 En-Vi, IWSLT 2014 De-En, MSCOCO captioning, enwik8.
- **Results:** NMT BLEU +0.3–0.5 over Transformer; COCO +0.3–0.7 metrics; enwik8 1.05 vs 1.06 bits/char. Inference about 2× faster than sparsemax. k=8 best; k=16 anomalous on En-Vi.
- **Limitations:** Full QKᵀ matrix still computed; no complexity reduction for long sequences; small accuracy gains; k must be tuned; LM result trails adaptive-span.
- **Relevance to thesis:** Content-based selection exists, but selection is top-k per row, not a learned choice between local and global modes. The thesis's router is a different decision.

---

### Paper 4 — Longformer

- **Citation:** Iz Beltagy, Matthew E. Peters, Arman Cohan (2020). "Longformer: The Long-Document Transformer." arXiv:2004.05150. Identifier: arXiv:2004.05150 (AI-recalled).
- **Source PDF:** `2004.05150v2.pdf`.
- **Verification status:** Compiled summary + AI-recalled identifier.
- **Problem:** Quadratic attention prevents long-document processing.
- **Method:** Sliding-window local attention (O(n·w)) + dilated sliding window + task-motivated global attention on selected tokens. Separate Qg/Kg/Vg projections for global attention, initialized from the sliding-window projections. Continued MLM pretraining from RoBERTa. LED encoder-decoder variant for summarization.
- **Datasets:** text8, enwik8, WikiHop, TriviaQA, HotpotQA, OntoNotes, IMDB, Hyperpartisan, arXiv summarization.
- **Results:** Char-LM text8 1.10 BPC, enwik8 1.00 BPC (large 0.99); WikiHop 75.0 vs RoBERTa 72.4; Hyperpartisan 94.8 vs 87.4; LED-large 16K on arXiv 46.63/19.62/41.83 ROUGE.
- **Limitations:** Global-attention locations are task-specific and hand-designed; chunked implementation supports only non-dilated windows; memory ~2× ideal; FP16 attention overflows; gains small where local context suffices.
- **Relevance to thesis:** Canonical fixed hybrid. The thesis replaces hand-designed global token selection with a learned per-token choice.

---

### Paper 5 — Dynamic Sparse Attention for Scalable Transformer Acceleration (DSA)

- **Citation:** Liu Liu, Zheng Qu, Zhaodong Chen, Fengbin Tu, Yufei Ding, Yuan Xie (2022). "Dynamic Sparse Attention for Scalable Transformer Acceleration." IEEE Transactions on Computers, Vol. 71, No. 12. DOI: 10.1109/TC.2022.3208206 (identifier present in compiled file).
- **Source PDF:** `2022_TC_Dynamic Sparse Attention for Scalable Transformer Acceleration.pdf`.
- **Verification status:** Compiled summary only; DOI from compiled file.
- **Problem:** Prior sparse attention uses static patterns; true attention sparsity is dynamic and input-dependent.
- **Method:** A lightweight prediction path (shared sparse random projection plus small trainable matrices) approximates attention scores and predicts which weights to keep. Masks from thresholds or top-k. Joint loss L = L_model + λ·L_MSE. Structural sparsity for GPU kernels; DOTA accelerator.
- **Datasets:** Long-Range Arena (Text Classification, Document Retrieval, Image Classification); oracle study on an unnamed QA-style dataset.
- **Results:** Up to 95% of attention weights masked without accuracy loss; DSA-99% still 64.04% on Text Classification vs 53.24% static local. GPU attention speedup 1.97×; DOTA accelerator up to 152.6× attention speedup.
- **Limitations:** Fine-tuning required; GPU gains need structural sparsity; fine-grained sparse kernels cannot beat dense GEMM at FP16; only 3 of 6 LRA tasks; new bottleneck shifts to linear layers.
- **Relevance to thesis:** Dynamic, input-dependent masking is conceptually close, but DSA predicts which entries within an attention matrix to keep. It is not a choice between local and global branches.

---

### Paper 6 — Efficient Classification of Long Documents Using Transformers

- **Citation:** Hyunji Hayley Park, Yogarshi Vyas, Kashif Shah (2022). "Efficient Classification of Long Documents Using Transformers." ACL 2022, Volume 2: Short Papers, pages 702–709. No DOI recorded.
- **Source PDF:** `2022.acl-short.79.pdf`.
- **Verification status:** Compiled summary only; identifier missing.
- **Problem:** No consensus benchmark for long-document classification with transformers.
- **Method:** Compares six systems on six datasets with shared hyperparameter search: BERT truncation, Longformer, ToBERT, CogLTX, BERT+TextRank, BERT+Random. Measures accuracy/F1, training time, inference time, GPU memory.
- **Datasets:** Hyperpartisan, 20NewsGroups, EURLEX-57K, Inverted EURLEX, CMU Book Summary, Paired Book Summary.
- **Results:** Complex sparse models beat simple baselines on only two datasets. Truncating BERT wins on most. Longformer about 12× slower than BERT. BERT+TextRank/Random outperform CogLTX on five of six datasets.
- **Limitations:** Only accuracy and micro-F1; small Hyperpartisan; most datasets place key information in the first 512 tokens; Longformer needed a larger GPU.
- **Relevance to thesis:** A cautionary result. Fixed sparse hybrids do not automatically justify their cost. The thesis's comparison must be cost-matched and include simple baselines.

---

### Paper 7 — Transformer-based Models for Long Document Summarisation in Financial Domain

- **Citation:** Urvashi Khanna, Samira Ghodratnama, Diego Mollá, Amin Beheshti (2022). "Transformer-based Models for Long Document Summarisation in Financial Domain." FNP @ LREC 2022, pages 73–78. No DOI recorded.
- **Source PDF:** `2022.fnp-1.10.pdf`.
- **Verification status:** Compiled summary only; identifier missing.
- **Problem:** Long financial reports are hard to summarize; annotated data is scarce.
- **Method:** LED (Longformer-Encoder-Decoder) fine-tuned as an extractive summarizer; input first 8,192 tokens; target first 1,024 tokens; post-processing extracts matching text. Sequential fine-tuning (arXiv → FNS) tested.
- **Datasets:** FNS 2022 annual reports (3,000 training reports), arXiv summarization as intermediate data.
- **Results:** Validation ROUGE-2 0.302; official test ROUGE-2 0.303 vs winning system 0.374. Sequential fine-tuning gave no significant improvement.
- **Limitations:** LED struggles with summary end spans; batch size 1; only English; below winning system on official test.
- **Relevance to thesis:** An application of a fixed hybrid (LED) in a domain setting. Low direct relevance to the routing question.

---

### Paper 8 — DAM: Dynamic Attention Mask for Long-Context LLM Inference Acceleration

- **Citation:** Hanzhi Zhang, Heng Fan, Kewei Sha, Yan Huang, Yunhe Feng (2025). "DAM: Dynamic Attention Mask for Long-Context Large Language Model Inference Acceleration." Findings of ACL 2025, pages 4663–4676. No DOI recorded.
- **Source PDF:** `2025.findings-acl.242.pdf`.
- **Verification status:** Compiled summary only; identifier missing.
- **Problem:** Static sparse masks ignore input-dependent attention structure and hurt retrieval.
- **Method:** Fine-tuning-free two-stage pipeline. Offline: capture attention maps from a frozen model at 512 tokens, normalize, Box-Cox transform, threshold, match against diagonal/vertical patterns. Online: apply true masks for short sequences, extrapolate extended masks for longer sequences.
- **Datasets:** LongEval (3.1K–38.7K tokens), LV-Eval (16K–256K), Multi-News (mask capture). Models: LLaMA-3.2-1B/3B, Vicuna 7B.
- **Results:** LongEval average 0.7966 vs 0.8011 full attention; LV-Eval at 64K 18.61 vs 19.29; 10.64 GB vs 38.10 GB at 8K on LLaMA 3.2 1B; 941 tokens/s vs 633 with FlashAttention.
- **Limitations:** Mask-generation overhead; assumes structured sparsity generalizes; memory for very long/streaming inputs; full attention maps needed once.
- **Relevance to thesis:** Dynamic masks at inference, but masks are extracted from a frozen model, not learned jointly. No per-token local/global branch choice.

---

### Paper 9 — Focal Self-attention for Local-Global Interactions in Vision Transformers

- **Citation:** Jianwei Yang, Chunyuan Li, Pengchuan Zhang, Xiyang Dai, Bin Xiao, Lu Yuan, Jianfeng Gao (2021). "Focal Self-attention for Local-Global Interactions in Vision Transformers." arXiv:2107.00641. Identifier: arXiv:2107.00641 (AI-recalled).
- **Source PDF:** `2107.00641v1.pdf`.
- **Verification status:** Compiled summary + AI-recalled identifier.
- **Problem:** Vision transformers use either coarse global attention or fine local attention, losing the other.
- **Method:** Focal self-attention: fine-grained local attention plus coarse pooled distant attention at multiple granularity levels. Hierarchical four-stage backbone.
- **Datasets:** ImageNet-1K, COCO, ADE20K.
- **Results:** ImageNet Top-1 82.2/83.5/83.8 (Tiny/Small/Base); beats Swin on detection and segmentation.
- **Limitations:** Extra cost from coarsened global tokens; slower than Swin at similar FLOPs; only two-level instantiation; heuristic granularity.
- **Relevance to thesis:** Demonstrates local+global complementarity in vision, but with fixed heuristic design, not learned per-token routing in language.

---

### Paper 10 — Contextual Attention Network: Transformer Meets U-Net (CAN)

- **Citation:** Reza Azad, Moein Heidari, Yuli Wu, Dorit Merhof (2022). "Contextual Attention Network: Transformer Meets U-Net." arXiv:2203.01932. Identifier: arXiv:2203.01932 (AI-recalled).
- **Source PDF:** `2203.01932v2.pdf`.
- **Verification status:** Compiled summary + AI-recalled identifier.
- **Problem:** CNN/UNet segmentation lacks long-range dependencies; transformers mishandle local detail.
- **Method:** Two-stream architecture: U-Net with boundary heatmap + ViT-style patch transformer producing image-level and region-level signals; contextual attention module fuses them.
- **Datasets:** ISIC 2017/2018, PH2, SegPC-2021.
- **Results:** ISIC 2017 DSC 0.9164; ISIC 2018 0.9059; PH2 0.9414; SegPC mIoU 0.9395.
- **Limitations:** Medical imaging; small-scale training; no attention efficiency analysis; PH2 below FAT-Net.
- **Relevance to thesis:** Local+global fusion in another domain; no per-token routing.

---

### Paper 11 — Global-local Motion Transformer for Unsupervised Skeleton-based Action Learning (GL-Transformer)

- **Citation:** Boeun Kim, Hyung Jin Chang, Jungho Kim, Jin Young Choi (2022). "Global-local Motion Transformer for Unsupervised Skeleton-based Action Learning." arXiv:2207.06101. Identifier: arXiv:2207.06101 (AI-recalled).
- **Source PDF:** `2207.06101v1.pdf`.
- **Verification status:** Compiled summary + AI-recalled identifier.
- **Problem:** Prior skeleton pretraining learns local, not global, attention.
- **Method:** Disentangled global translational and local joint motion; spatial and temporal multi-head attention; multi-interval pose displacement prediction pretraining.
- **Datasets:** NTU-RGB+D 60/120, NW-UCLA.
- **Results:** NTU-60 linear 76.3% xsub / 83.8% xview; NTU-120 66.0/68.7; NW-UCLA 90.4%.
- **Limitations:** Dense attention is memory-heavy; interval set dataset-dependent; small model; no efficiency measurements.
- **Relevance to thesis:** Global-local disentanglement in another domain; not text, not sparse routing.

---

### Paper 12 — Slide-Transformer

- **Citation:** Xuran Pan, Tianzhu Ye, Zhuofan Xia, Shiji Song, Gao Huang (2023). "Slide-Transformer: Hierarchical Vision Transformer with Local Self-Attention." arXiv:2304.04237. Identifier: arXiv:2304.04237 (AI-recalled).
- **Source PDF:** `2304.04237v1.pdf`.
- **Verification status:** Compiled summary + AI-recalled identifier.
- **Problem:** Local attention in vision is inefficient with Im2Col or custom CUDA kernels.
- **Method:** Reinterprets Im2Col as feature shifts implemented by depthwise convolutions; deformed shifting module with re-parameterization. Plug-in for PVT, Swin, CSwin, NAT.
- **Datasets:** ImageNet-1K, COCO, ADE20K.
- **Results:** +0.5 to +2.9 Top-1 across backbones; 3.7–3.9× faster than Im2Col local attention; mobile speedups.
- **Limitations:** Vision only; local-only module; no global branch; helps mainly in early stages.
- **Relevance to thesis:** Efficient local attention implementation, not the dynamic local/global switch.

---

### Paper 13 — SinkLoRA

- **Citation:** Hengyu Zhang (2024). "SinkLoRA: Enhanced Efficiency and Chat Capabilities for Long-Context Large Language Models." arXiv:2406.05678. Identifier: arXiv:2406.05678 (AI-recalled).
- **Source PDF:** `2406.05678v1 (1).pdf`.
- **Verification status:** Compiled summary + AI-recalled identifier.
- **Problem:** LongLoRA's shifted sparse attention is inefficient and disrupts head structure.
- **Method:** Sink Fixed Attention: segmentation and reassembly of shifted head groups + global attention over four initial sink tokens; H2O KV-cache compression; LoRA fine-tuning.
- **Datasets:** LongAlpaca-plus (28k instructions), PG19, Proof-pile, LongBench, passkey retrieval, OpenBookQA.
- **Results:** 92% of full-attention perplexity improvement; Llama2-7B 8.60/8.17/7.85 at 4K/6K/8K vs full 8.59/8.16/7.83; LongBench 38.8 vs LongLoRA 36.8.
- **Limitations:** Weak on synthetic tasks; 16K cap; H2O discards evicted context; single-author preprint; PPL-only ablations.
- **Relevance to thesis:** Fixed global sink tokens, not learned per-token routing. Low direct relevance.

---

### Paper 14 — GLAFormer

- **Citation:** Ziyi Wang, Feng Gao, Junyu Dong, Qian Du (2024). "Global and Local Attention-Based Transformer for Hyperspectral Image Change Detection." arXiv:2411.14109; IEEE GRSL format. Identifier: arXiv:2411.14109 (AI-recalled).
- **Source PDF:** `2411.14109v1.pdf`.
- **Verification status:** Compiled summary + AI-recalled identifier.
- **Problem:** Transformers overemphasize global features and lose local detail in hyperspectral change detection.
- **Method:** GLAM splits heads into global attention over pooled maps and local window attention; CGFN cross-gated feed-forward network.
- **Datasets:** River, Farmland, Hermiston.
- **Results:** OA 97.81/98.95/97.23; Kappa 83.72/97.14/91.68; average Kappa gain 2.77% over prior SOTA.
- **Limitations:** Remote sensing; small datasets; no computational cost comparison; fixed window sizes.
- **Relevance to thesis:** Local+global parallel branches in another modality; no learned per-token switch.

---

### Paper 15 — Core Context Aware Transformers (CCA)

- **Citation:** Yaofo Chen, Zeng You, Shuhai Zhang, Haokun Li, Yirui Li, Yaowei Wang, Mingkui Tan (2025). "Core Context Aware Transformers for Long Context Language Modeling." ICML 2025; arXiv:2412.12465. Identifier: arXiv:2412.12465 (AI-recalled).
- **Source PDF:** `2412.12465v3.pdf`.
- **Verification status:** Compiled summary + AI-recalled identifier.
- **Problem:** Long contexts contain redundancy; full attention wastes computation.
- **Method:** CCA-Attention: globality-aware pooling compresses token groups into significance-weighted core tokens; locality-preserving module attends to neighbors; concatenated K/V. Linear complexity. Triton kernel. Fine-tuning from pretrained LLMs.
- **Datasets:** SlimPajama (2.10B tokens at 32K; 5B at 80K), LongBench/LongBench-E, multi-document QA, RULER, MMLU, Proof-pile.
- **Results:** LLaMA2-7B-32K LongBench-E 21.86 vs vanilla 22.11; 3.5× faster first-token latency; 46% memory reduction. LLaMA3.1-8B-128K 37.81 vs 37.93. Multi-doc EM 34.4 vs 36.0. RULER 62.56 vs 63.71.
- **Limitations:** Slightly below vanilla on RULER; coarse global branch; requires fine-tuning; pooling quality matters.
- **Relevance to thesis:** Close relative: global compression + local window. But CCA compresses keys (key-side) and uses fixed groups; the thesis chooses per-token between local and global (query-side).

---

### Paper 16 — Native Sparse Attention (NSA)

- **Citation:** Jingyang Yuan, Huazuo Gao, Damai Dai, Junyu Luo, Liang Zhao, Zhengyan Zhang, Zhenda Xie, Y.X. Wei, Lean Wang, Zhiping Xiao, Yuqing Wang, Chong Ruan, Ming Zhang, Wenfeng Liang, Wangding Zeng (2025). "Native Sparse Attention: Hardware-Aligned and Natively Trainable Sparse Attention." arXiv:2502.11089; ACL 2025. Identifier: arXiv:2502.11089 (AI-recalled).
- **Source PDF:** `2502.11089v2.pdf`.
- **Verification status:** Compiled summary + AI-recalled identifier.
- **Problem:** Sparse attention methods often fail to convert FLOP savings into real speedups and lack training support.
- **Method:** Three branches fused with learned gates: (1) compressed coarse tokens (block 32, stride 16, learned MLP compression); (2) selected fine blocks (block 64, top-n=16, importance from compression-branch scores); (3) sliding window (w=512). GQA-optimized Triton kernels. Natively trainable end-to-end.
- **Datasets:** 270B tokens of 8K text; evaluation on MMLU, MMLU-PRO, CMMLU, BBH, GSM8K, MATH, DROP, MBPP, HumanEval, LongBench, NIAH 64K, AIME 24.
- **Results:** 27B model average 0.456 vs full attention 0.443; LongBench 0.469 vs 0.437; NIAH perfect at 64K; forward up to 9.0× and backward up to 6.0× at 64K; decoding 11.6× speedup.
- **Limitations:** Efficiency only at long contexts; comparisons with sparse baselines are inference-only; some LongBench subsets excluded; blockwise clustering not fully explained; pretraining at 8K extended with YaRN.
- **Relevance to thesis:** Closest architectural neighbor with three branches. The thesis studies the minimal two-branch (local vs global) version, which NSA does not isolate.

---

### Paper 17 — MoBA: Mixture of Block Attention

- **Citation:** Enzhe Lu, Zhejun Jiang, Jingyuan Liu, Yulun Du, Tao Jiang, Chao Hong, Shaowei Liu, Weiran He, Enming Yuan, Yuzhi Wang, Zhiqi Huang, Huan Yuan, Suting Xu, Xinran Xu, Guokun Lai, Yanru Chen, Huabin Zheng, Junjie Yan, Jianlin Su, Yuxin Wu, Neo Y. Zhang, Zhilin Yang, Xinyu Zhou, Mingxing Zhang, Jiezhong Qiu (2025). "MoBA: Mixture of Block Attention for Long-Context LLMs." arXiv:2502.13189; NeurIPS 2025. Identifier: arXiv:2502.13189 (AI-recalled).
- **Source PDF:** `2502.13189v1.pdf`.
- **Verification status:** Compiled summary + AI-recalled identifier.
- **Problem:** Extending context is blocked by quadratic attention; existing remedies are static, inference-only, or require training from scratch.
- **Method:** MoE-style gating: split context into blocks; gate score = query · mean-pooled block keys; top-k block selection; current block always selected with causal mask. FlashAttention + MoE dispatch. Hybrid training recipes (MoBA then full; last layers full).
- **Datasets:** In-house corpora (10.8B–36.9B tokens), Llama 3.1 8B continual pretraining (100B tokens, 128K→1M), AGIEval, BBH, CEval, GSM8K, HellaSWAG, Loogle, MMLU, HumanEval, LongBench@32K, RULER@128K, NIAH to 1M.
- **Results:** 8K scaling matches full attention within 1e-3; Llama-8B-1M-MoBA near-parity on 16 benchmarks (RULER@128K 0.7818 vs 0.7849); up to 6.5× attention speedup at 1M prefill.
- **Limitations:** Pure MoBA suboptimal for SFT; trailing loss slightly higher at long contexts; generation still uses full attention; gate is non-learned mean-pool inner product.
- **Relevance to thesis:** MoE-style routing concept is directly relevant, but MoBA is key-side block selection, not query-side local/global mode choice. Its gate is not learned.

---

### Paper 18 — Training-free Context-adaptive Attention (TCA)

- **Citation:** Zeng You, Yaofo Chen, Shuhai Zhang, Zhijie Qiu, Tingyu Wu, Yingjian Li, Yaowei Wang, Mingkui Tan (2026). "Training-free Context-adaptive Attention for Efficient Long Context Modeling." arXiv:2512.09238. Identifier: arXiv:2512.09238 (AI-recalled).
- **Source PDF:** `2512.09238v2.pdf`.
- **Verification status:** Compiled summary + AI-recalled identifier.
- **Problem:** Existing sparse methods use fixed patterns, cover only prefill or decoding, or require retraining.
- **Method:** Offline calibration sets head-specific sparsity budgets via a single forward pass; online token selection retains core tokens using a redundancy metric; local subset = most recent 4,096 tokens. Triton implementation.
- **Datasets:** LongBench-E at 64K, RULER 4K–128K, MMLU, GSM8K, HumanEval, OlympiadBench, MT-Bench-101. Models: LLaMA-3.1-8B-Instruct, Qwen2.5-7B-Instruct.
- **Results:** LongBench-E 53.51 vs full 53.19; RULER@128K 88.72 best; 2.8× prefill speedup; 61% KV-cache reduction.
- **Limitations:** Quality degrades on globally dependent tasks under aggressive compression; one-time calibration; parity not superiority on Qwen; conservative decode policy.
- **Relevance to thesis:** Adaptive sparsity at inference, but no learned router during training and no mode choice between local and global.

---

### Paper 19 — LoGo: Token-Level Dynamic Local-Global Attention

- **Citation:** Yuqi Pan, Zheng Li, Bohao Tang, Zhen Qin, Guoqi Li (2026). "LoGo: Token-Level Dynamic Local-Global Attention." arXiv:2608.29539 (preprint, dated September 1, 2026). Identifier: arXiv:2608.29539 (AI-recalled; verify existence and access). **Date/ID note:** an arXiv ID beginning `2608` corresponds to August 2026, while the compiled summary says September 1, 2026. Verify both the identifier and the date before citing.
- **Source PDF:** `2608.29539v1.pdf`.
- **Verification status:** Compiled summary + AI-recalled identifier. This is the closest prior work and the main novelty risk.
- **Problem:** Standard transformers give every token the same attention budget; fixed local-global hybrids waste global computation on locally predictable tokens.
- **Method:** Local branch (window 128) + global branch (full causal), sharing main projections; lightweight per-head decoupling transformation (~1% extra parameters, identity-initialized); token-level gate p_t = sigmoid(x_t·w_g); layer-specific adaptive threshold b_th updated by b_th ← b_th + γ·sign(F − ρ), with target ρ=0.5 and γ=5e-4; ContextNorm (head-wise RMSNorm) on selected outputs; fusion (1−p)·local + p·global; progressive masking (threshold starts at −2.0, all tokens global for ~20% of training); query-sparse Triton kernels; dense KV cache.
- **Datasets:** In-house corpus; scaling runs 200M–3.3B parameters at 20 tokens/parameter (8,192 max length); controlled 1.5B runs: 100B tokens at 8K, then context extension to 32K and 128K (10B tokens each); evaluation: training loss, WikiText, Lambada, commonsense (Lambada, PIQA, HellaSwag, WinoGrande, ARC-Easy, ARC-Challenge), short-context recall (FDA, SWDE, SQuAD, TriviaQA, NQ, DROP), RULER 8K–64K.
- **Results:** 3.3B: loss 1.996 vs 2.000, WikiText PPL 14.785 vs 14.911, Lambada 8.009 vs 8.216, CSR 58.26 vs 58.11. 1.5B matched budget: loss 2.112 vs 2.119, Lambada 7.50 vs 8.36. RULER 32K: 83.0 vs full 78.9, inter-layer 80.2, intra-layer 75.8; 128K: 65.4 vs 58.1/58.5/47.6. Efficiency 1.99× forward+backward at 64K vs dense Triton FlashAttention.
- **Limitations:** Dense KV cache O(T), no memory savings; batched decoding dense unless all-local; routing shared across heads; Triton kernel slower than CUDA dense FlashAttention except at high sparsity; caps at 3.3B; no SFT evaluation.
- **Relevance to thesis:** The closest competitor. The thesis must cite LoGo explicitly and position itself as a minimal two-branch controlled study with systematic interpretability, inference-time budget control, and length-generalization analysis. `[AI-SUGGESTION]` The core mechanism is not novel; the study is. This conclusion is based on the compiled summary and must be checked against the paper.

---

### Paper 20 — A Survey on Transformer-Based Long-Range Dependency Modeling in Intelligent Document Understanding

- **Citation:** Xumu Jiang, Yu Zhang, Alireza Abbasi (2026). "A Survey on Transformer-Based Long-Range Dependency Modeling in Intelligent Document Understanding." ACM Computing Surveys, Vol. 58, No. 16, Article 416. DOI: 10.1145/3844505 (identifier present in compiled file).
- **Source PDF:** `3844505.pdf`.
- **Verification status:** Compiled summary only; DOI from compiled file.
- **Problem:** Long-range dependencies in documents span sections, pages, and modalities.
- **Method:** Systematic review of 200+ candidates (2018–early 2026), selecting 67 models into three families: memory-focused, attention-focused (hybrid sparse, relevance-based sparse, hierarchical), and augmentation-focused.
- **Results:** Qualitative synthesis; notes recency bias, token bottlenecks, retrieval noise, loss of 2D spatial fidelity, predefined sparsity missing cross-block dependencies, hierarchical pooling bottlenecks, and deployment challenges.
- **Limitations:** 67 manually selected models; metrics not strictly comparable; Transformer-only; some table entries incomplete; IDU-focused.
- **Relevance to thesis:** Useful taxonomy and open-challenge language for the related-work chapter. Its future directions include adaptive, structure-aware sparsity, which aligns with the thesis.

---

### Paper 21 — MOGA: Multi-Objective Genetic Algorithms

- **Citation:** Tadahiko Murata, Hisao Ishibuchi (1995). "MOGA: Multi-Objective Genetic Algorithms." Proc. 1995 IEEE International Conference on Evolutionary Computation (ICEC), Perth, Australia, pp. 289–294. No DOI recorded.
- **Source PDF:** `MOGA_multi_objective_genetic_algorithms.pdf`.
- **Verification status:** Compiled summary only; identifier missing.
- **Problem:** Multi-objective optimization with genetic algorithms.
- **Method:** Random-weight scalarization at each selection event; elite preservation from a tentative Pareto set.
- **Results:** Better-distributed Pareto solutions than VEGA and Niched Pareto GA on small synthetic problems.
- **Limitations:** 1995; non-neural; small synthetic problems; no statistical replication.
- **Relevance to thesis:** **Not relevant.** This is a name collision. The thesis literature should instead consider "MoGA: Mixture-of-Groups Attention" (ICLR 2026), which appeared in a web search during the conversation. See Section 8.

---

### Paper 22 — Big Bird: Transformers for Longer Sequences

- **Citation:** Manzil Zaheer, Guru Guruganesh, Avinava Dubey, Joshua Ainslie, Chris Alberti, Santiago Ontanon, Philip Pham, Anirudh Ravula, Qifan Wang, Li Yang, Amr Ahmed (2020). "Big Bird: Transformers for Longer Sequences." NeurIPS 2020; arXiv:2007.14062 (AI-recalled). Identifier: arXiv:2007.14062 (AI-recalled).
- **Source PDF:** `NeurIPS-2020-big-bird-transformers-for-longer-sequences-Paper.pdf`.
- **Verification status:** Compiled summary + AI-recalled identifier.
- **Problem:** Quadratic attention limits sequence length to about 512 tokens.
- **Method:** Sparse attention graph with random keys + sliding window + global tokens. Theoretical expressivity results (universal approximator, Turing complete under assumptions). BIGBIRD-ITC and BIGBIRD-ETC variants.
- **Datasets:** Pretraining corpora, Natural Questions, HotpotQA, TriviaQA, WikiHop, Arxiv/PubMed/BigPatent summarization, genomics (GRCh37, promoters, chromatin).
- **Results:** QA SOTA at the time; summarization gains; genomics promoter F1 99.9; 8× longer sequences on similar hardware.
- **Limitations:** Decoder retains full attention; random edges inefficient; performance depends heavily on global tokens; negative result on furthest-vector search under sparse attention.
- **Relevance to thesis:** Fixed global + local + random pattern. The thesis replaces fixed global tokens with a learned per-token choice between local and global.

---

### Paper 23 — Sparse is Enough in Scaling Transformers

- **Citation:** Sebastian Jaszczur, Aakanksha Chowdhery, Afroz Mohiuddin, Łukasz Kaiser, Wojciech Gajewski, Henryk Michalewski, Jonni Kanerva (2021). "Sparse is Enough in Scaling Transformers." NeurIPS 2021. No DOI recorded.
- **Source PDF:** `NeurIPS-2021-sparse-is-enough-in-scaling-transformers-Paper.pdf`.
- **Verification status:** Compiled summary only; identifier missing.
- **Problem:** Large transformers are expensive to train and slow to decode.
- **Method:** Sparse variants of QKV, feed-forward, and loss layers; dynamic sparse feed-forward with a learned controller and Straight-Through Gumbel-Softmax; multiplicative QKV layer; Terraformer with LSH attention, reversible blocks, recurrence.
- **Datasets:** C4, GLUE, arXiv summarization, synthetic algorithmic tasks.
- **Results:** Decoding 2.62× (800M) to 37.64× (17B) faster; perplexity matches dense on C4; Terraformer competitive with BigBird-Pegasus on arXiv.
- **Limitations:** Speedups inference-only; Gumbel-Softmax slows training; unbatched CPU decoding; sparse loss layer can degrade perplexity.
- **Relevance to thesis:** Shows sparsity across layers can match dense at equal parameters, but not local-vs-global per-token choice.

---

### Paper 24 — StreamingDialogue

- **Citation:** Jia-Nan Li, Quan Tu, Cunli Mao, Zhengtao Yu, Ji-Rong Wen, Rui Yan (2024). "StreamingDialogue: Prolonged Dialogue Learning via Long Context Compression with Minimal Losses." NeurIPS 2024. No DOI recorded.
- **Source PDF:** `NeurIPS-2024-streamingdialogue-...-Paper-Conference.pdf`.
- **Verification status:** Compiled summary only; identifier missing.
- **Problem:** Long dialogues suffer quadratic cost and consistency loss.
- **Method:** Compress dialogue history into End-of-Utterance "conversational attention sinks"; cache first token, all sinks, and most recent two utterances; short-memory reconstruction and long-memory reactivation training.
- **Datasets:** PersonaChat, Multi-Session Chat, Topical-Chat, MultiWOZ.
- **Results:** 4× speedup, 18× memory reduction; beats StreamingLLM/BigBird/MemBART on dialogue metrics.
- **Limitations:** Dialogue-specific; extra training cost; selective sink caching unexplored; privacy concerns.
- **Relevance to thesis:** Low direct relevance; dialogue-specific compression.

---

### Paper 25 — PLG-ViT

- **Citation:** Nikolas Ebert, Didier Stricker, Oliver Wasenmüller (2023). "PLG-ViT: Vision Transformer with Parallel Local and Global Self-Attention." Sensors, Vol. 23, Article 3447. DOI: 10.3390/s23073447 (identifier present in compiled file).
- **Source PDF:** `sensors-23-03447-v3.pdf`.
- **Verification status:** Compiled summary only; DOI from compiled file.
- **Problem:** Vision transformers need both local and global interactions without quadratic cost.
- **Method:** Parallel local window attention + global attention on pooled fixed-size windows, channel splitting, convolutional feed-forward network.
- **Datasets:** ImageNet-1K, COCO, ADE20K, BDD100K, AGAR.
- **Results:** ImageNet Top-1 83.4/84.0/84.5 (Tiny/Small/Base); beats Swin and ConvNeXt; linear complexity in resolution.
- **Limitations:** Vision only; parallel branches, not learned per-token choice; global module benefit modest.
- **Relevance to thesis:** Local+global parallel branches in vision; no learned routing.

---

### Paper 26 — Local or global? A novel transformer for Chinese NER

- **Citation:** Yuke Wang, Ling Lu, Wu Yang, Yinong Chen (2022). "Local or global? A novel transformer for Chinese named entity recognition based on multi-view and Sliding attention." SSRN preprint 4255744. Identifier: SSRN 4255744 (identifier present in compiled file).
- **Source PDF:** `ssrn-4255744.pdf`.
- **Verification status:** Compiled summary only; SSRN identifier from compiled file; not peer reviewed.
- **Problem:** Chinese NER needs distance, direction, and both global and local character context.
- **Method:** MVSA: relative positional encoding; three global views (past, future, whole) fused by weighted ternary fusion; sliding attention with 7-character window; CRF.
- **Datasets:** Weibo NER, MSRA, Resume, OntoNote4, E-commerce NER.
- **Results:** F1 70.49/95.85/96.78/82.35; improvements over TENER; strong on Resume.
- **Limitations:** Chinese NER only; SSRN preprint; depends on external lexicon; one MVSA layer.
- **Relevance to thesis:** Fixed local+global combination for NER; not learned routing.

---

### Paper 27 — Efficient Content-Based Sparse Attention with Routing Transformers

- **Citation:** Aurko Roy, Mohammad Saffar, Ashish Vaswani, David Grangier (2021). "Efficient Content-Based Sparse Attention with Routing Transformers." Transactions of the ACL, Vol. 9, pp. 53–68. Identifier: arXiv:2003.05997 (AI-recalled; TACL version is the compiled source).
- **Source PDF:** `tacl_a_00353.pdf`.
- **Verification status:** Compiled summary + AI-recalled identifier.
- **Problem:** Prior efficient attention either fixes patterns regardless of content or must instantiate the full attention matrix.
- **Method:** Online mini-batch spherical k-means clusters queries and keys; each query attends only to keys in its cluster; balanced routing with top n/k tokens per cluster; half the heads local, half routing. Complexity O(n^1.5·d).
- **Datasets:** WikiText-103, enwik8, PG-19, ImageNet-64, CIFAR-10.
- **Results:** WikiText-103 PPL 15.8 vs Transformer-XL 18.3; PG-19 33.2 vs Compressive 33.6; ImageNet-64 3.425 bits/dim; enwik8 0.99 bits/byte.
- **Limitations:** Slower wall-clock than pure local; memory-expensive training on long sequences; recipe not uniform (PG-19 routing only in last 2 layers); CIFAR-10 gains possibly noise.
- **Relevance to thesis:** Content-based routing ancestor. Clusters queries/keys many-to-many; the thesis routes each token to one of two modes. Different decision space.

---

### Paper 28 — Long-Context Efficient Transformers: A Comprehensive Survey

- **Citation:** Mei Liu, Jianyu Zhang, Yawen Bao, Chen Wang, Qi Chen (2025). "Long-Context Efficient Transformers: A Comprehensive Survey of Techniques, Applications, and Future Directions." TechRxiv preprint. DOI: 10.36227/techrxiv.174431756.65547803/v1 (identifier present in compiled file).
- **Source PDF:** `techrxiv.174431756.65547803_v1.pdf`.
- **Verification status:** Compiled summary only; DOI from compiled file; not peer reviewed.
- **Problem:** Quadratic attention bottleneck for long documents, dialogues, and multimodal data.
- **Method:** Five-category taxonomy: sparse attention, low-rank/linearized, memory-augmented, recurrent/segment-based, hybrid/adaptive. Reviews theory and compiled benchmarks.
- **Results:** Compiled table: PG-19 PPL Compressive 26.4 best among listed; LRA average Nyströmformer 59.5; relative efficiency at 16K Performer 2.5× best. Notes efficiency–expressiveness trade-off, length generalization, benchmark standardization, theory, energy, interpretability as open challenges.
- **Limitations:** Preprint; no original experiments; numbers from heterogeneous studies; omits state-space models.
- **Relevance to thesis:** Useful for framing the open challenges (dynamic sparsity, length generalization, interpretability) that the thesis addresses.

---

## 5. Cross-cutting gap synthesis

`[AI-SUGGESTION]` Based on the compiled literature, the following gaps are relevant to the thesis. They are hypotheses, not established facts, until verified against the original papers.

| Gap | What the literature shows | What the thesis could add |
|---|---|---|
| Minimal two-branch formulation | LoGo, NSA, MoBA, CCA all bundle routing with extra machinery (three branches, block selection, compression, decoupling, normalization). No paper isolates the minimal two-branch local/global router. | A controlled ablation of the minimal mechanism. |
| Systematic interpretability | LoGo reports qualitative allocation patterns. No paper provides category-level statistics, cross-corpus validation, and correlation with linguistic features. | A quantitative router analysis. |
| Compute-adaptive inference | LoGo's threshold is fixed after training; fixed hybrids cannot change pattern at inference. No paper studies a deployment-time global-budget knob for a fixed trained router. | A quality-versus-FLOPs curve from one trained model. |
| Length generalization of routing | LoGo extends context through additional training; no paper tests whether routing decisions remain sensible at unseen lengths without extension. | A train-short/evaluate-long study. |
| Small-scale controlled comparison | Dynamic sparse papers train at 1B+ parameters on large clusters. No reproducible small-scale study exists. | A 50–70M parameter controlled comparison on one consumer GPU. |
| Budget-control method comparison | LoGo uses an adaptive threshold; MoE-style systems use auxiliary losses. No direct comparison in the local/global routing setting. | A comparison of load-balancing loss versus adaptive threshold (if time allows). |

---

## 6. LoGo deep dive and positioning

### 6.1 What LoGo did

`[LITERATURE]` LoGo (arXiv:2608.29539) is a token-level dynamic local-global attention mechanism. It combines:

1. A local branch with a 128-token window.
2. A global branch with full causal context.
3. Shared main attention projections.
4. A lightweight per-head decoupling transformation for the global branch.
5. A token-level gate p_t = sigmoid(x_t·w_g).
6. A layer-specific adaptive threshold updated to maintain a target global ratio (ρ = 0.5).
7. ContextNorm (head-wise RMSNorm) on selected outputs.
8. Soft fusion (1−p)·local + p·global.
9. Progressive masking to stabilize early training.
10. Query-sparse Triton kernels.

It was trained at 200M–3.3B parameters on 20 tokens per parameter, with a controlled 1.5B run at 100B tokens and context extension to 32K/128K.

### 6.2 LoGo's results

- 3.3B: training loss 1.996 vs 2.000, WikiText PPL 14.785 vs 14.911, Lambada 8.009 vs 8.216, commonsense 58.26 vs 58.11.
- 1.5B matched budget: loss 2.112 vs 2.119, Lambada 7.50 vs 8.36.
- RULER 32K: 83.0 vs full 78.9, inter-layer 80.2, intra-layer 75.8.
- RULER 128K: 65.4 vs 58.1, 58.5, 47.6.
- Efficiency: 1.99× forward+backward at 64K vs dense Triton FlashAttention.

### 6.3 LoGo's limitations

- Dense KV cache O(T); no memory savings.
- Batched decoding uses dense kernels unless the microbatch is entirely local.
- Routing shared across all heads in a layer.
- Triton kernel slower than optimized CUDA dense FlashAttention except at high sparsity.
- Evaluation caps at 3.3B parameters; no SFT/instruction-tuned evaluation.
- Interpretability is qualitative, not systematic.
- No inference-time budget study.
- No length-generalization study without extension training.

### 6.4 The thesis's positioning

`[AI-SUGGESTION]` The thesis should state:

> Recent work has shown that token-level dynamic selection between local and global attention can match full-attention quality at reduced computation (LoGo, 2026). However, existing systems bundle this mechanism with additional engineering components, report routing behavior only qualitatively, and do not study inference-time budget control or length generalization. This thesis isolates the minimal two-branch routing mechanism, provides a systematic quantitative analysis of what the router learns, and studies two open questions: whether one trained model can operate at multiple compute budgets at inference, and whether routing decisions remain sensible on sequences longer than those seen during training.

The thesis must not claim to invent the core mechanism. It must cite LoGo and explain the difference.

### 6.5 Seven proposed differences from LoGo

`[AI-SUGGESTION]` These are the differences discussed in Session 12. They are positioning claims, not verified facts about LoGo. Each must be checked against the LoGo paper before it appears in the thesis.

| # | Dimension | LoGo (as reported in the compiled summary) | Proposed thesis | Status |
|---|---|---|---|---|
| 1 | Scale | 200M–3.3B parameters; 20 tokens/parameter | 50–70M parameters; 0.5B tokens | Proposed; budget-driven |
| 2 | Mechanism complexity | Local + global branches with decoupling, ContextNorm, adaptive threshold, progressive masking, Triton kernels | Minimal two-branch router with a linear gate and a simple balancing loss | Proposed; not yet tested |
| 3 | Data | In-house corpus; large-scale pretraining | Public 0.5B-token sample (FineWeb-Edu/C4, not finalized) | Proposed; license pending |
| 4 | Interpretability | Qualitative allocation patterns, per the compiled summary | Category statistics, layer/position analysis, attention-distance measurement, causal interventions | Proposed; the main differentiator |
| 5 | Inference budget | Threshold fixed after training, per the compiled summary | Top-\(p\) global-budget sweep on one trained model | Proposed; train–test mismatch risk |
| 6 | Length generalization | Context extension through additional training | Zero-shot evaluation at 2×/4× training length without extension | Proposed; positional-encoding confound |
| 7 | Reproducibility | Custom kernels and large-scale compute | Consumer-GPU code, configs, logs, and analysis scripts | Proposed; depends on release policy |

`[AI-SUGGESTION]` The five claimed contributions that follow from these differences are: (1) a minimal controlled comparison, (2) systematic routing interpretability, (3) inference-time budget control, (4) length generalization without extension training, and (5) a reproducible small-scale artifact. They are restated in `methodology.md`, Section 2.4. None has been approved or demonstrated.

---

## 7. Reference verification table

| # | Short name | Year | Identifier recorded | Identifier source | Verification status |
|---|---|---|---|---|---|
| 1 | BigBirdSum | 2022 | DOI 10.1117/12.2646928 | Compiled file | Compiled summary only |
| 2 | Sparse Transformers | 2019 | arXiv:1904.10509 | AI-recalled | Needs verification |
| 3 | Explicit Sparse Transformer | 2020 | arXiv:1912.11637 | AI-recalled | Needs verification |
| 4 | Longformer | 2020 | arXiv:2004.05150 | AI-recalled | Needs verification |
| 5 | DSA | 2022 | DOI 10.1109/TC.2022.3208206 | Compiled file | Compiled summary only |
| 6 | Efficient Classification | 2022 | None recorded | — | Identifier missing |
| 7 | Financial LED | 2022 | None recorded | — | Identifier missing |
| 8 | DAM | 2025 | None recorded | — | Identifier missing |
| 9 | Focal | 2021 | arXiv:2107.00641 | AI-recalled | Needs verification |
| 10 | CAN | 2022 | arXiv:2203.01932 | AI-recalled | Needs verification |
| 11 | GL-Transformer | 2022 | arXiv:2207.06101 | AI-recalled | Needs verification |
| 12 | Slide-Transformer | 2023 | arXiv:2304.04237 | AI-recalled | Needs verification |
| 13 | SinkLoRA | 2024 | arXiv:2406.05678 | AI-recalled | Needs verification |
| 14 | GLAFormer | 2024 | arXiv:2411.14109 | AI-recalled | Needs verification |
| 15 | CCA | 2025 | arXiv:2412.12465 | AI-recalled | Needs verification |
| 16 | NSA | 2025 | arXiv:2502.11089 | AI-recalled | Needs verification |
| 17 | MoBA | 2025 | arXiv:2502.13189 | AI-recalled | Needs verification |
| 18 | TCA | 2026 | arXiv:2512.09238 | AI-recalled | Needs verification |
| 19 | LoGo | 2026 | arXiv:2608.29539 | AI-recalled | Needs verification |
| 20 | ACM survey | 2026 | DOI 10.1145/3844505 | Compiled file | Compiled summary only |
| 21 | MOGA (genetic algorithms) | 1995 | None recorded | — | Irrelevant; see Section 8 |
| 22 | Big Bird | 2020 | arXiv:2007.14062 | AI-recalled | Needs verification |
| 23 | Sparse is Enough | 2021 | None recorded | — | Identifier missing |
| 24 | StreamingDialogue | 2024 | None recorded | — | Identifier missing |
| 25 | PLG-ViT | 2023 | DOI 10.3390/s23073447 | Compiled file | Compiled summary only |
| 26 | MVSA | 2022 | SSRN 4255744 | Compiled file | Compiled summary only; not peer reviewed |
| 27 | Routing Transformer | 2021 | arXiv:2003.05997 | AI-recalled | Needs verification |
| 28 | TechRxiv survey | 2025 | DOI 10.36227/techrxiv.174431756.65547803/v1 | Compiled file | Compiled summary only; not peer reviewed |

`[UNRESOLVED]` All "needs verification" entries must be checked before citation. All "identifier missing" entries require a DOI or stable URL before the thesis is submitted.

---

## 8. The MOGA name collision

`[CONTRADICTION]` Paper 21 in the compiled file is "MOGA: Multi-Objective Genetic Algorithms" (Murata & Ishibuchi, 1995), an evolutionary-computation paper with no connection to transformer attention. During the conversation, a web search surfaced a different paper: "MoGA: Mixture-of-Groups Attention for End-to-End Video Generation" (ICLR 2026), which uses a lightweight learned token router to assign tokens to groups for sparse attention. The two share an acronym but are unrelated.

`[UNRESOLVED]` Decide which paper the literature review intended:

- If the thesis is about local/global attention routing, the 1995 MOGA paper is irrelevant and should be removed from the related-work chapter.
- If the ICLR 2026 MoGA paper is relevant, it must be obtained and added, and the 1995 paper removed or cited only as an unrelated example.
- The PDF in the folder (`MOGA_multi_objective_genetic_algorithms.pdf`) is the 1995 paper. The 2026 paper is not in the folder.

`[AI-SUGGESTION]` Verify the existence and bibliographic details of the ICLR 2026 MoGA paper before citing it. The web search result is not an independent verification.

---

## 9. Papers and resources mentioned in the conversation but not in the compiled file

The following were mentioned by the AI during the conversation, usually from general knowledge or a web search. They are **not** part of the compiled 28-paper file and must be verified separately before citation.

| Resource | Why mentioned | Status |
|---|---|---|
| Gemma 2 / Gemma 3 technical reports | Fixed local/global interleaving (roughly 5:1) as production baseline | `[LITERATURE]` from web search; verify exact ratios and layer placement |
| gpt-oss technical report | Fixed hybrid attention; mentioned in the web search result | `[LITERATURE]`; verify |
| CoLT5 (Ainslie et al., 2023) | Routing tokens between light and heavy attention branches; close in spirit | `[AI-SUGGESTION]`; not in compiled file; verify |
| MoSA (Piękos et al., 2025, arXiv:2505.00315) | Mixture of Sparse Attention with expert-choice routing; appeared in web search | `[LITERATURE]` from web search; verify |
| MoGA (Mixture-of-Groups Attention, ICLR 2026) | Learned token router; appeared in web search | `[LITERATURE]` from web search; verify; see Section 8 |
| Switch Transformer (Fedus et al., 2021) | Load-balancing loss for MoE routing | `[ESTABLISHED]` concept; verify citation |
| FlexAttention (PyTorch) | Implementation tool for custom attention patterns | `[ESTABLISHED]` tool; check current API |
| FlashAttention (Dao et al., 2022) | Efficient attention kernel | `[ESTABLISHED]`; verify citation |
| nanoGPT (Karpathy) | Reference implementation for small GPT training | `[AI-SUGGESTION]` tool; verify license and suitability |
| Chinchilla scaling law (Hoffmann et al., 2022) | 20 tokens per parameter guideline | `[ESTABLISHED]`; verify citation |
| RULER benchmark | Long-context evaluation | `[LITERATURE]`; verify citation |
| LongBench | Long-context evaluation | `[LITERATURE]`; verify citation |
| WikiText-103, PG-19, Lambada | Evaluation datasets | `[ESTABLISHED]` datasets; verify versions and splits |
| FineWeb-Edu, C4 | Pretraining corpora | `[AI-SUGGESTION]` choices; verify licensing and availability |

---

## 10. How to use this literature review in the thesis

`[AI-SUGGESTION]`

1. **Related-work chapter structure:**
   - Static sparse attention (Sparse Transformer, Longformer, Big Bird).
   - Content-based and dynamic sparse attention (Routing Transformer, EST, DSA, DAM, TCA).
   - Local-global hybrids in language and other domains (Longformer, Big Bird, CCA, LoGo, vision hybrids).
   - Long-context LLM systems (NSA, MoBA, LoGo).
   - Surveys and open challenges.
2. **Positioning paragraph:** cite LoGo explicitly, state the minimal two-branch contribution, and list the three analysis questions.
3. **Gap table:** reproduce the gap synthesis from Section 5 with citations.
4. **Verification:** check every number and claim against the original PDF before submission.
5. **Remove irrelevant entries:** the 1995 MOGA paper should not appear as attention-related work.

---

## 11. What this literature review does not establish

- It does not establish that the thesis's proposed mechanism will work.
- It does not establish that the thesis's novelty claims are accepted by the supervisor or examiners.
- It does not establish that the compiled summaries are accurate.
- It does not establish that the 2026 papers (LoGo, TCA, MoGA, the ACM survey) are peer-reviewed or accessible.
- It does not establish that the datasets and benchmarks named are the best choices for this thesis.

These are recorded as unresolved questions in `open_questions.md`.

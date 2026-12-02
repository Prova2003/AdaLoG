# Master Literature Review — Efficient Long-Context & Sparse-Attention Transformers

**Source folder:** `C:\Users\Prova\Desktop\thesis\literure\` (28 research papers)
**Compiled:** November 13, 2026
**Coverage per paper:** Abstract · Dataset(s) Used · Methodology · Results · Limitations · Future Work

---

## Contents

1. A document-level summary extraction model based on BigBird — `1232913.pdf`
2. Generating Long Sequences with Sparse Transformers — `1904.10509v1.pdf`
3. Explicit Sparse Transformer: Concentrated Attention through Explicit Selection — `1912.11637v1.pdf`
4. Longformer: The Long-Document Transformer — `2004.05150v2.pdf`
5. Dynamic Sparse Attention for Scalable Transformer Acceleration — `2022_TC_Dynamic Sparse Attention for Scalable Transformer Acceleration.pdf`
6. Efficient Classification of Long Documents Using Transformers — `2022.acl-short.79.pdf`
7. Transformer-based Models for Long Document Summarisation in Financial Domain — `2022.fnp-1.10.pdf`
8. DAM: Dynamic Attention Mask for Long-Context Large Language Model Inference Acceleration — `2025.findings-acl.242.pdf`
9. Focal Self-attention for Local-Global Interactions in Vision Transformers — `2107.00641v1.pdf`
10. Contextual Attention Network: Transformer Meets U-Net — `2203.01932v2.pdf`
11. Global-local Motion Transformer for Unsupervised Skeleton-based Action Learning — `2207.06101v1.pdf`
12. Slide-Transformer: Hierarchical Vision Transformer with Local Self-Attention — `2304.04237v1.pdf`
13. SinkLoRA: Enhanced Efficiency and Chat Capabilities for Long-Context Large Language Models — `2406.05678v1 (1).pdf`
14. Global and Local Attention-Based Transformer for Hyperspectral Image Change Detection — `2411.14109v1.pdf`
15. Core Context Aware Transformers for Long Context Language Modeling — `2412.12465v3.pdf`
16. Native Sparse Attention: Hardware-Aligned and Natively Trainable Sparse Attention — `2502.11089v2.pdf`
17. MoBA: Mixture of Block Attention for Long-Context LLMs — `2502.13189v1.pdf`
18. Training-free Context-adaptive Attention for Efficient Long Context Modeling — `2512.09238v2.pdf`
19. LoGo: Token-Level Dynamic Local-Global Attention — `2608.29539v1.pdf`
20. A Survey on Transformer-Based Long-Range Dependency Modeling in Intelligent Document Understanding — `3844505.pdf`
21. MOGA: Multi-Objective Genetic Algorithms — `MOGA_multi_objective_genetic_algorithms.pdf`
22. Big Bird: Transformers for Longer Sequences — `NeurIPS-2020-big-bird-transformers-for-longer-sequences-Paper.pdf`
23. Sparse is Enough in Scaling Transformers — `NeurIPS-2021-sparse-is-enough-in-scaling-transformers-Paper.pdf`
24. StreamingDialogue: Prolonged Dialogue Learning via Long Context Compression with Minimal Losses — `NeurIPS-2024-streamingdialogue-...-Paper-Conference.pdf`
25. PLG-ViT: Vision Transformer with Parallel Local and Global Self-Attention — `sensors-23-03447-v3.pdf`
26. Local or global? A novel transformer for Chinese NER based on multi-view and Sliding attention — `ssrn-4255744.pdf`
27. Efficient Content-Based Sparse Attention with Routing Transformers — `tacl_a_00353.pdf`
28. Long-Context Efficient Transformers: A Comprehensive Survey of Techniques, Applications, and Future Directions — `techrxiv.174431756.65547803_v1.pdf`

---

## Overview at a Glance

| # | Paper Title | Venue / Year | Core Contribution | Main Dataset(s) |
|---|-------------|--------------|-------------------|-----------------|
| 1 | A document-level summary extraction model based on BigBird | SPIE AIEA 2022 | BigBirdSum: hierarchical extractive summarizer with BigBird sparse-attention sentence encoder (4096-token inputs) | CNN/Daily Mail, NYK50, Arxiv |
| 2 | Generating Long Sequences with Sparse Transformers | NeurIPS 2019 | Strided/fixed factorized self-attention, O(n²)→O(n√n), block-sparse GPU kernels | Enwik8, CIFAR-10, ImageNet-64, classical music audio |
| 3 | Explicit Sparse Transformer: Concentrated Attention through Explicit Selection | ICLR 2020 | Explicit top-k selection before softmax; sparsemax/entmax-quality at ~2× faster inference | WMT14 En-De, IWSLT15/14, MSCOCO, enwik8 |
| 4 | Longformer: The Long-Document Transformer | arXiv 2020 | Linear-cost sliding-window + dilated + task-motivated global attention; LED seq2seq variant | text8/enwik8, WikiHop, TriviaQA, HotpotQA, IMDB, arXiv summarization |
| 5 | Dynamic Sparse Attention for Scalable Transformer Acceleration | IEEE Trans. Computers 2022 | DSA: low-cost prediction path generates 90–95% sparse masks; GPU + DOTA accelerator speedups | Long-Range Arena |
| 6 | Efficient Classification of Long Documents Using Transformers | ACL 2022 (short) | Benchmark showing complex sparse-attention classifiers often beaten by simple baselines | Hyperpartisan, 20NewsGroups, EURLEX-57K, book-summary sets |
| 7 | Transformer-based Models for Long Document Summarisation in Financial Domain | FNP @ LREC 2022 | Three LED systems for FNS 2022 shared task incl. sequential arXiv→FNS fine-tuning | FNS 2022 annual reports, arXiv summarization |
| 8 | DAM: Dynamic Attention Mask for Long-Context LLM Inference Acceleration | Findings of ACL 2025 | Fine-tuning-free two-stage dynamic masks from captured attention maps | LongEval, LV-Eval |
| 9 | Focal Self-attention for Local-Global Interactions in Vision Transformers | arXiv 2021 | Fine-grained local + coarse pooled-distant attention (Focal Transformers) | ImageNet-1K/22K, COCO, ADE20K |
| 10 | Contextual Attention Network: Transformer Meets U-Net | arXiv 2022 | CNN/UNet + Transformer branch with contextual attention for medical segmentation | ISIC 2017/2018, PH2, SegPC-2021 |
| 11 | Global-local Motion Transformer for Unsupervised Skeleton-based Action Learning | arXiv 2022 | GL-Transformer: global-local attention over disentangled skeleton motions | NTU-RGB+D 60/120, NW-UCLA |
| 12 | Slide-Transformer: Hierarchical Vision Transformer with Local Self-Attention | arXiv 2023 | Im2Col re-implemented as feature shifts via depthwise conv; plug-in local attention | ImageNet-1K, COCO, ADE20K |
| 13 | SinkLoRA: Enhanced Efficiency and Chat Capabilities for Long-Context LLMs | arXiv 2024 | Sink Fixed Attention replacing LongLoRA's shifted sparse attention; H2O KV-cache inference | LongAlpaca-plus, PG19, LongBench, passkey retrieval |
| 14 | Global and Local Attention-Based Transformer for Hyperspectral Image Change Detection | IEEE GRSL 2024 | GLAFormer: GLAM global/local module + cross-gated FFN for HSI change detection | River, Farmland, Hermiston |
| 15 | Core Context Aware Transformers for Long Context Language Modeling | ICML 2025 | CCA-Attention: significance-weighted core tokens + local windows, linear complexity | SlimPajama, LongBench, RULER, MMLU |
| 16 | Native Sparse Attention: Hardware-Aligned and Natively Trainable Sparse Attention | arXiv (DeepSeek-AI) 2025 | NSA: compression + blockwise top-n + sliding window, GQA-optimized Triton kernels, natively trainable | 270B-token pretraining; MMLU, BBH, GSM8K, LongBench, NIAH |
| 17 | MoBA: Mixture of Block Attention for Long-Context LLMs | arXiv (Moonshot AI) 2025 | MoE-style gating routes queries to top-k KV blocks; full↔sparse seamless switching | Llama 3.1 8B → 1M context; AGIEval, RULER, LongBench |
| 18 | Training-free Context-adaptive Attention for Efficient Long Context Modeling | arXiv 2026 | Offline per-head sparsity calibration + online core-token selection, no retraining | LongBench-E, RULER, MMLU, GSM8K |
| 19 | LoGo: Token-Level Dynamic Local-Global Attention | arXiv 2026 | Token-level learned local/global spans with budget controller; query-sparse Triton kernels | In-house 100B-token corpus; RULER-128K, commonsense suites |
| 20 | A Survey on Transformer-Based Long-Range Dependency Modeling in Intelligent Document Understanding | ACM Computing Surveys 2026 | Survey of 67 models into memory/attention/augmentation-focused taxonomies | (Survey) WikiText-103, LRA, DocVQA, etc. |
| 21 | MOGA: Multi-Objective Genetic Algorithms | IEEE ICEC 1995 | Multi-objective GA with random-weight crossover selection + elite Pareto preservation | Synthetic Pareto/flowshop/fuzzy-rule test problems |
| 22 | Big Bird: Transformers for Longer Sequences | NeurIPS 2020 | Global + sliding-window + random sparse attention with expressivity guarantees | NQ, HotpotQA, TriviaQA, ArXiv/PubMed/BigPatent, genome data |
| 23 | Sparse is Enough in Scaling Transformers | NeurIPS 2021 | Sparsify every layer (dynamic-sparse FF, multiplicative QKV); Terraformer | C4, GLUE, arXiv summarization |
| 24 | StreamingDialogue: Prolonged Dialogue Learning via Long Context Compression with Minimal Losses | NeurIPS 2024 | EoU "conversational attention sinks" compress dialogue history; SMR/LMR learning | PersonaChat, MSC, Topical-Chat, MultiWOZ |
| 25 | PLG-ViT: Vision Transformer with Parallel Local and Global Self-Attention | Sensors 2023 | Parallel local-window + pooled-global attention on split channels, linear in resolution | ImageNet-1K, COCO, ADE20K, BDD100K |
| 26 | Local or global? A novel transformer for Chinese NER based on multi-view and Sliding attention | SSRN 2022 | Multi-view masked global attention + 7-char sliding window for Chinese NER | Weibo NER, MSRA, Resume, OntoNote4, E-commerce NER |
| 27 | Efficient Content-Based Sparse Attention with Routing Transformers | TACL 2021 | Online spherical k-means routing of queries/keys mixed with local attention | Wikitext-103, enwik8, PG-19, ImageNet-64, CIFAR-10 |
| 28 | Long-Context Efficient Transformers: A Comprehensive Survey of Techniques, Applications, and Future Directions | TechRxiv 2025 | Survey taxonomizing sparse/low-rank/memory/recurrent/hybrid efficient transformers | (Survey) PG-19, BookSum, GovReport, LRA |

---

## Thematic Map

The collection clusters into five groups that together trace the evolution of efficient long-context Transformer research:

- **Foundational static sparse attention (2019–2021):** #2 Sparse Transformers, #3 Explicit Sparse Transformer, #4 Longformer, #22 Big Bird, #27 Routing Transformer — predefined patterns (strided/fixed, sliding window, global, random, content-based clustering) that reduce the O(n²) attention cost while retaining expressivity.
- **Hardware-aligned, natively trainable sparse attention for LLMs (2025–2026):** #16 NSA, #17 MoBA, #19 LoGo — dynamic, block/token-level sparsity with custom Triton kernels, trainable end-to-end and deployed at 128K–1M contexts.
- **Inference-only / training-free acceleration:** #5 DSA, #8 DAM, #18 training-free context-adaptive attention, #13 SinkLoRA (fine-tuning-efficiency) — sparsity decided at runtime from attention statistics, often fine-tuning-free.
- **Local–global hybrid attention across domains:** #9 Focal, #25 PLG-ViT, #12 Slide-Transformer (vision); #10 Contextual Attention U-Net (medical segmentation); #11 GL-Transformer (skeleton action); #14 GLAFormer (hyperspectral change detection); #26 Chinese NER — the same local+global design pattern transplanted beyond language modeling.
- **Applications, compression, and surveys:** #1 BigBirdSum, #7 financial LED summarization, #6 long-document classification benchmark, #24 StreamingDialogue (context compression via attention sinks), #23 Sparse is Enough (sparse scaling), #20 and #28 (surveys), plus #21 MOGA — a 1995 multi-objective genetic algorithm paper (evolutionary optimization background, non-Transformer).

---

## Detailed Paper Analyses


## 1. A document-level summary extraction model based on BigBird
**File:** `1232913.pdf`
**Authors:** JiaQi Hao (Shandong Technology and Business University)
**Venue/Year:** Proc. of SPIE Vol. 12329, Third International Conference on Artificial Intelligence and Electromechanical Automation (AIEA 2022), 2022 (doi: 10.1117/12.2646928)

### Abstract
Traditional single-model document-level summary extraction methods lack multi-level feature representations and cannot extract feature information from documents well. The paper proposes BigBirdSum, which uses the BigBird model (with its sparse attention mechanism) to encode sentence features and a standard Transformer to encode document-level features, yielding a hierarchical word–sentence–document representation for extractive summarization. Placing BigBird in the sentence encoding layer increases the input sequence length (from BERT's 512 to 4096 tokens), letting the model attend to more comprehensive context while reducing time and space complexity relative to full attention. Comparative experiments on generic datasets demonstrate the method's effectiveness, especially for long-text summarization.

### Dataset(s) Used
- **CNN/Daily Mail** (news; Hermann et al. 2015): 310k documents (287k train / 11k test), avg. document length 675 words, summary 48 words.
- **NYK50** — New York Times corpus (Durrett et al. 2016; called "NYK50" in the paper): 110k documents (100k train / 9k test), 693-word documents, 52-word summaries.
- **Arxiv** (long scientific articles; Cohan et al. 2018): 215k documents (203k train / 6k test), 4,938-word documents, 220-word summaries.

### Methodology
BigBirdSum has four components: (1) input embedding (word + positional embeddings, RoBERTa-initialized tokenizer); (2) a BigBird sentence encoding layer that replaces full self-attention with sparse attention combining **global** attention (on [CLS]-type tokens), a **sliding window** of width w (w/2 tokens each side), and **random** attention (r random keys per query), with [CLS] outputs taken as sentence vectors; (3) a document encoding layer of standard Transformer layers over sentence vectors (with positional embeddings) to model sentence–document relations; (4) a classification layer with sigmoid + binary cross-entropy loss that scores sentences for extraction. Hyperparameters: Adam, LR 1e-5, batch 64, attention block length b=64, global tokens g=2×b, window w=3×b, random r=3×b, 2 BigBird layers, 2 Transformer layers, PyTorch; sentence-encoding input length 4096.

### Results
- **CNN/Daily Mail** (R-1/R-2/R-L): BigBirdSum **42.23/19.67/39.01** vs BERTSUM 42.25/19.23/38.63 (BERTSUM highest R-1), SSE 41.72/19.29/38.98, HIBERT 41.42/19.03/38.85, BERT 40.92/18.58/37.41, NeuSum 40.15/17.56/36.43, Lead3 40.24/17.50/36.37, SummaRuNNer 39.10/15.70/34.80, Transformer 39.40/16.52/35.67. vs BERT: +1.31 R-1, +1.11 R-2, +1.60 R-L; best R-2 and R-L overall.
- **NYK50**: BigBirdSum **46.76/26.45/42.71** vs HIBERT 49.15/29.79/41.32 (HIBERT best R-1/R-2 but 1.39 lower R-L), BERTSUM 46.34/26.03/42.30, BERT 48.06/28.72/40.21, Transformer 47.12/27.76/39.24, EXTRACTION 43.99/25.19/36.79, Lead 40.27/21.80/34.47; beats BERTSUM on all three metrics.
- **Arxiv** (long text): BigBirdSum **46.71/19.09/41.75** vs BIGBIRD 46.63/19.02/41.77, LED-large 44.40/17.94/39.76 (R-1 +2.31 over LED-large, +0.08 over BigBird), Pegasus 44.21/16.95/38.83, Dancer 42.70/16.54/38.44, Extr-Abst-TLM 41.62/14.69/38.03, Transformer 28.52/6.70/25.58, Transformer+RoBERTa 31.98/8.13/29.53 (the latter two fail due to the 512 limit).
- Length study (CNN/DM & NYK50 test sets split into 512/1024/1536/2048 tokens): BERTSUM is best at 512 but degrades sharply as length grows, while BigBirdSum (input up to 4096) performs better on longer inputs. No wall-clock latency, FLOPs, or memory numbers are actually reported — efficiency is only asserted qualitatively.

### Limitations
- No explicit limitations section.
- Gains are modest and inconsistent: BERTSUM wins R-1 on CNN/DM; HIBERT wins R-1/R-2 on NYK50; BigBird's R-L (41.77) marginally exceeds BigBirdSum's (41.75) on Arxiv.
- Claimed time/space complexity reductions are not backed by any runtime or memory measurements.
- Extractive only; evaluated only on English news/scientific corpora; no ablation of the sparse-attention components (w, r, g); short 8-page paper with limited experimental detail; no significance testing.

### Future Work
Not explicitly stated. Implied: tuning the sparse-attention hyperparameters, extending the hierarchical sparse-attention design to abstractive or other long-document tasks, and further scaling input length beyond 4096.

---

## 2. Generating Long Sequences with Sparse Transformers
**File:** `1904.10509v1.pdf`
**Authors:** Rewon Child, Scott Gray, Alec Radford, Ilya Sutskever (OpenAI)
**Venue/Year:** arXiv:1904.10509v1 [cs.LG], April 2019 (later published at NeurIPS 2019; the PDF itself is the arXiv v1)

### Abstract
Transformers are powerful sequence models but require time and memory that grow quadratically with sequence length. The paper introduces sparse factorizations of the attention matrix that reduce this to O(n√n) by splitting full attention into several cheaper attention operations that together approximate dense attention while keeping every position reachable within a constant number of steps. It also contributes (a) an architecture/initialization scheme (pre-activation residuals with rescaled weights) that enables training networks with hundreds of layers, (b) recomputation of attention weights during the backward pass to save memory, and (c) fast block-sparse attention kernels. Sparse Transformers model sequences tens of thousands of timesteps long using hundreds of layers, set new state of the art for density modeling of Enwik8, CIFAR-10, and ImageNet-64 from raw bytes, and can in principle model sequences of one million or more timesteps.

### Dataset(s) Used
- **CIFAR-10** (images as 3072-byte sequences; 48k train / 2k validation / test).
- **Enwik8** (character-level; first 10^8 bytes of Wikipedia; 90M train / 10M validation+test).
- **ImageNet 64×64** (downsampled images; evaluation on validation set).
- **Classical music raw audio** (Dieleman et al. 2018 dataset; µ-law encoded at 12 kHz; no comparison to other work because processing details were unavailable).

### Methodology
**Factorized self-attention:** p attention heads (p=2 here), each attending only to a subset A(m)_i of previous positions, chosen so every (i, j) pair is connected via a path of length ≤ p+1, giving O(n·√n) cost. Two 2-D patterns: **strided** (head 1 attends the previous l positions; head 2 attends every l-th position, l≈√n) — good for images/music with periodic structure; **fixed** (positions attend within their block of size l, plus c "summary" cells per block that all future positions attend to; c∈{8,16,32}, l∈{128,256}) — needed for aperiodic data like text. Heads are integrated by interleaving per residual block, merging, or multi-head attention. **Scaling to hundreds of layers:** pre-activation residual blocks, GELU, and initializing the residual output projections with 1/√(2N) scaling. **Memory:** attention and feed-forward activations are recomputed during backprop (gradient checkpointing), enabling 100+-layer training on 16,384-token sequences. **Kernels:** custom block-sparse GPU kernels with fused softmax that never compute the upper (masked) triangle; mixed-precision training (FP16 activations/gradients, FP32 weights; query-key products cast to FP32 when sampling). Data-dependent embeddings encode image (row/column/channel) or attention-grid positions.

### Results
- **CIFAR-10:** 2.80 bits/dim (2.798±0.004 across 3 seeds; 59M-param, 128-layer strided model) vs previous SOTA PixelSNAIL 2.85. Per-iteration time: strided 0.38 s vs dense attention 0.54 s (dense reached 2.82 bpd; fixed 2.85 bpd).
- **Enwik8:** 0.99 bits/dim (0.992±0.001; 95M-param, 30-layer, 8-head fixed model, context 12,288, stride 128, c=32), matching 277M Transformer-XL (0.99) and beating 88M Transformer-XL (1.03). Fixed sparse attention: 0.99 bpd at 0.55 s/iter vs dense 1.00 bpd at 1.31 s/iter (~2.4× faster/iter); strided failed on text (1.13). Longer evaluation contexts monotonically improve bits/byte (0.9952 at 6,144-token context → 0.9908 at 12,160).
- **ImageNet 64×64:** 3.44 bits/dim (152M, 48 layers, 16 heads; trained 7 days on 64 V100s) vs previous best SPN 150M 3.52.
- **Raw classical audio:** 1.97 bits/byte at 65,536 timesteps (152M), 2.17 at 262,144 (25M), 2.99 at 1,048,576 (3M). Quadrupling sequence length required roughly an 8× (4·√4) reduction in model capacity; factorized attention made >1M-timestep sequences trainable in principle.

### Limitations
- Predefined, data-independent sparsity cannot capture the data-dependent/global attention patterns observed in dense models (Figs. 2c–d); strided attention underperforms on aperiodic text (1.13 vs 1.00 dense).
- Fixed attention costs more than strided by a factor of c.
- For very long audio sequences, sample quality degrades due to drastically reduced model capacity (only 3M parameters at 1M timesteps).
- No direct baseline comparison for audio; decoder-only autoregressive focus — no evaluation on understanding/transfer-learning tasks; efficiency reported as time/iteration rather than full FLOPs/latency/memory profiles.

### Future Work
Not explicitly stated. Implied: learned or data-dependent sparsity patterns; combining the method with orthogonal techniques (e.g., Transformer-XL memory, multi-scale generation); softening the validity criterion (e.g., purely local layers) as an inductive bias; extending factorizations beyond p=2 dimensions.

---

## 3. Explicit Sparse Transformer: Concentrated Attention through Explicit Selection
**File:** `1912.11637v1.pdf`
**Authors:** Guangxiang Zhao, Junyang Lin, Zhiyuan Zhang, Xuancheng Ren, Qi Su, Xu Sun (Peking University)
**Venue/Year:** arXiv:1912.11637v1 [cs.CL], December 2019 (later published at ICLR 2020; the PDF itself is the arXiv v1)

### Abstract
Self-attention in the vanilla Transformer assigns credit to all context elements, which distracts from the most relevant information. The paper proposes the Explicit Sparse Transformer (EST), which improves attention concentration through explicit selection of the most relevant segments: for each query row, only the top-k largest attention scores are kept (others masked to −∞) before softmax. Experiments on neural machine translation, image captioning, and language modeling show consistent improvements over the vanilla Transformer. Compared with previous sparse-attention methods (sparsemax/entmax variants), EST achieves comparable or better results with significantly lower training and testing time — e.g., inference speed is twice that of sparsemax in a Transformer. Code is released.

### Dataset(s) Used
- **WMT 2014 En-De** (~4.5M sentence pairs; shared 32k subword vocabulary; newstest2013 dev, newstest2014 test).
- **IWSLT 2015 En-Vi** (~133k TED-talk pairs; vocab ≈17.2k source / 7.8k target; tst2012 dev, tst2013 test).
- **IWSLT 2014 De-En** (160k train / 7k dev / ~7k test; BPE vocab 14,000).
- **MSCOCO 2014 Karpathy split** (image captioning; 123,287 images with 5 captions each; val/test 5,000 images each).
- **enwik8** (character-level LM; 100M bytes, 90M/5M/5M train/val/test; 205-token vocabulary).

### Methodology
Compute scores P = QK^T/√d as usual; per row i, find the k-th largest score t_i; apply mask M(P,k) that keeps entries ≥ t_i and sets the rest to −∞; then softmax and multiply by V. Applied to both self-attention and decoder context (cross) attention. Backpropagation treats the threshold t_i as a constant, so gradients flow only through the selected entries. k is a small hyperparameter (typically 8). The method differs from sparsemax/entmax (which require iterative normalization and are GPU-slow) and from pattern-based sparsification (Child et al. 2019) which imposes locality constraints; EST needs no chunking/blocking and preserves long-distance dependencies. Implemented in a few lines on top of standard Transformer code (tensor2tensor/fairseq); Transformer-XL base model is used for LM.

### Results
- **NMT (BLEU):** En-De **29.4** vs Transformer impl. 29.1 (+0.3; Vaswani 2017 reported 28.4); En-Vi **31.1** vs 30.6 (+0.5); De-En **35.6** vs 35.3 (+0.3). (DynamicConv 29.7/35.2; Local Joint Self-attention 29.7/35.7.)
- **Image captioning (COCO Karpathy):** EST 35.7 BLEU-4 / 28.0 METEOR / 113.8 CIDEr vs Transformer 35.3/27.7/113.1 (+0.4/+0.3/+0.7); UpDown gets 36.2 BLEU-4.
- **enwik8 (BPC):** Explicit Sparse Transformer-XL (base, 41M params) **1.05** vs Transformer-XL 41M 1.06; Adaptive-span 39M remains better at 1.02.
- **Speed (IWSLT De-En, PyTorch, FP16 training, inference batch 128):** training 48K tokens/s (Transformer 49K; sparsemax 39K; Entmax-1.5 40K; Entmax-α 13K); inference 6.6K tokens/s vs Transformer 7.0K, sparsemax 3.0K (≈2× faster), Entmax-α 0.6K (≈11× faster), Entmax-1.5 4.9K.
- **k analysis:** performance rises then falls with k on En-Vi/De-En; k=8 gives consistent gains (k∈{4,8,16,32} tested; k=16 is an anomaly on En-Vi). **Ablation:** sparsifying only during training already improves En-Vi dev BLEU 27.4→27.7 (train+predict: 27.8), suggesting a regularization effect on the overparameterized Transformer. Attention visualizations show vanilla Transformer's top decoder layer collapses onto the last source token while EST aligns to relevant positions.

### Limitations
- No explicit limitations section.
- The full QK^T score matrix is still computed, so top-k masking does not reduce the O(n²) complexity of long sequences — the paper targets attention quality, not long-context scalability (inference is even slightly slower than vanilla Transformer: 6.6K vs 7.0K tokens/s).
- Accuracy gains are small (+0.3–0.5 BLEU; +0.3–0.7 captioning metrics).
- k must be tuned; performance degrades for large k and k=16 behaves anomalously on En-Vi.
- LM result trails adaptive-span (1.05 vs 1.02 BPC); only the base Transformer-XL was implemented due to limited TPU resources (stated in a footnote); speed benchmarks limited to one small dataset with third-party entmax implementations.

### Future Work
Not explicitly stated. Implied: adaptive/learned selection of k, combining explicit top-k selection with local or pattern-based sparsity for long-context efficiency, and scaling to larger models (e.g., the big Transformer-XL variant) and additional tasks.

---

## 4. Longformer: The Long-Document Transformer
**File:** `2004.05150v2.pdf`
**Authors:** Iz Beltagy, Matthew E. Peters, Arman Cohan (Allen Institute for Artificial Intelligence)
**Venue/Year:** arXiv:2004.05150v2 [cs.CL], 2020 (v2 dated December 2, 2020)

### Abstract
Transformer self-attention scales quadratically with sequence length, preventing the processing of long documents. Longformer's attention mechanism scales linearly with sequence length and is a drop-in replacement for standard self-attention, combining windowed local attention with task-motivated global attention on a few selected tokens. Following prior long-sequence work, Longformer achieves state-of-the-art character-level language modeling on text8 and enwik8. In contrast to most prior work, it is also pretrained (continuing from RoBERTa) and finetuned on downstream document-level tasks, consistently outperforming RoBERTa and setting new state of the art on WikiHop and TriviaQA. The paper further introduces Longformer-Encoder-Decoder (LED), an encoder-decoder variant for long-document seq2seq tasks, demonstrated on arXiv summarization.

### Dataset(s) Used
- **text8 / enwik8** (character-level LM; 100M characters each, 90/5/5 train/dev/test split).
- **Pretraining corpus** (compiled for MLM): Books (0.5B tokens, avg. doc 95.9K words), English Wikipedia (2.1B, avg. 506), Realnews subset >1,200 tokens (1.8B, avg. 1.7K), Stories (2.1B, avg. 7.8K).
- **Finetuning:** WikiHop (avg. 1,535 wordpieces), TriviaQA Wikipedia setting (6,589), HotpotQA distractor setting (1,316), OntoNotes coreference (506), IMDB (300), Hyperpartisan News detection (705; only 645 documents total).
- **arXiv summarization** (Cohan et al. 2018; 90th-percentile document length 14.5K tokens).

### Methodology
**Attention patterns:** (1) sliding window (each token attends to w/2 neighbors per side; O(n·w)); (2) dilated sliding window (gap size d; receptive field ℓ·d·w across ℓ layers; dilation configured per head); (3) task-motivated **global attention** on pre-selected locations (e.g., [CLS] for classification, all question tokens for QA), made symmetric, with separate projections Qg/Kg/Vg initialized from the sliding-window Qs/Ks/Vs. **Implementations:** a slow loop version (testing), a chunked banded-matrix-multiplication version (non-dilated, used for pretraining/finetuning, ~2× ideal memory), and a custom CUDA kernel built with TVM supporting dilation (used for char-LM). **Char-LM:** Transformer-XL-based (memory disabled), relative sinusoidal positions, staged training over 5 phases (sequence length 2,048→23,040; window sizes increasing 32→512 from bottom to top layers; dilation on 2 heads only). **Pretraining/finetuning:** continued MLM from the RoBERTa checkpoint; window size 512 (same compute as RoBERTa); position embeddings extended to 4,096 by copying RoBERTa's 512 embeddings; 65K updates at sequence length 4,096. **LED:** initialized from BART; encoder uses local window 1,024 + global attention on the first <s> token, decoder uses full attention; position embeddings extended to 16K (copied 16×); base (6+6 layers) and large (12+12 layers) sizes.

### Results
- **Char-LM (small models):** new SOTA — text8 **1.10 BPC** test (41M params; vs T12 1.18, Adaptive 1.11, BP-Transformer 1.11) and enwik8 **1.00 BPC** test (vs Transformer-XL 1.06, Reformer 1.05, Adaptive 1.02, BP-Transformer 1.02).
- **Char-LM (large):** enwik8 **0.99 BPC** with 102M params — matches Sparse Transformer (~100M, 0.99), beats comparable Transformer-XL 88M (1.03), slightly under Adaptive Span 209M (0.98) and Compressive 277M (0.97).
- **Ablations (text8, 150K steps):** increasing window 32→512 best (1.21 dev BPC) vs fixed w=230 (1.23) vs decreasing 512→32 worst (1.24); dilation on 2 heads 1.20 vs no dilation 1.21.
- **MLM pretraining:** Longformer-base dev BPC 1.705 after 65K updates vs RoBERTa-base 1.846; copy-initialized position embeddings are crucial (1.957 vs 10.299 with random init).
- **Finetuning (dev, Longformer-base vs RoBERTa-base):** WikiHop **75.0 vs 72.4**, TriviaQA 75.2 vs 74.3, HotpotQA 64.4 vs 63.5, OntoNotes 78.6 vs 78.4, IMDB 95.7 vs 95.3, Hyperpartisan **94.8 vs 87.4** (F1/accuracy/joint-F1 per task).
- **Leaderboard (May 2020, Longformer-large):** WikiHop **81.9 F1** (SOTA, +3.6) and TriviaQA **77.3 F1** (SOTA, +4.0); HotpotQA 73.2 joint F1 — second behind HGN 74.2 (ETC-large 73.6).
- **WikiHop ablations:** seq-512 with n² attention scores 71.7 (below RoBERTa 72.4), confirming gains come from long context, not extra pretraining; removing global attention + separate projections drops accuracy to 65.5 (−8.3).
- **LED on arXiv:** LED-large 16K context: **46.63/19.62/41.83** ROUGE-1/2/L, slightly beating BigBird 4K (46.63/19.02/41.77) without LED pretraining; LED-large 4K: 44.40/17.94/39.76; validation-set scaling: R-1 35.21 (1K) → 44.48 (4K) → 46.23 (16K).

### Limitations
- Global-attention locations are task-specific and hand-designed.
- The chunked implementation supports only non-dilated windows and uses ~2× the memory of a perfectly optimized banded implementation; the TVM CUDA kernel matches (not exceeds) full-attention speed, and a faster version would require low-level GPU expertise.
- Large-model LM evaluation limited to enwik8 due to expense; Adaptive Span/Compressive are slightly better with 2×+ parameters (and are a poor fit for pretrain-finetune, as the authors note).
- FP16 attention overflows/NaNs, so attention is kept in FP32.
- Task gains are small where local context suffices (OntoNotes, IMDB, TriviaQA modest); HotpotQA trails GNN-based models by ~1 point; Longformer-large WikiHop processes only the first 4,096-token chunk due to memory; LED is not pretrained, leaving gains unrealized.

### Future Work
Explicitly stated: study other pretraining objectives (especially for LED), increase the sequence length (beyond 4,096/16K), and explore other tasks that might benefit from the model.

## 5. Dynamic Sparse Attention for Scalable Transformer Acceleration
**File:** `2022_TC_Dynamic Sparse Attention for Scalable Transformer Acceleration.pdf`
**Authors:** Liu Liu, Zheng Qu, Zhaodong Chen, Fengbin Tu, Yufei Ding, Yuan Xie (UC Santa Barbara)
**Venue/Year:** IEEE Transactions on Computers, Vol. 71, No. 12, December 2022 (published online September 2022; DOI 10.1109/TC.2022.3208206)

### Abstract
The paper observes that although attention sparsity is widely exploited for long-sequence Transformers, prior methods impose static or fixed sparse patterns, while the true sparse patterns in attention are dynamic and input-dependent. It proposes Dynamic Sparse Attention (DSA), which augments standard attention with a lightweight "prediction path" that approximates attention scores and predicts which attention weights to keep, saving the QK^T, softmax, and AV computations on unimportant entries. DSA achieves better accuracy–efficiency trade-offs than static sparse patterns or low-rank replacements while preserving full attention's expressive power. Beyond the algorithm, the paper analyzes how to realize DSA on GPUs (customized kernels, structural sparsity) and on a specialized accelerator called DOTA, translating theoretical MAC savings into practical wall-clock speedup and energy savings.

### Dataset(s) Used
- Long-Range Arena (LRA) benchmark suite: three tasks — Text Classification (binary, sequence length 2000), Document Retrieval (~4K tokens), and Image Classification. The Long ListOps and Pathfinder tasks are explicitly excluded.
- Models are built on the vanilla transformer provided by LRA (JAX implementation).
- An oracle-sparsity study reports Exact Match/F1 (question-answering-style metrics; the underlying dataset is not named in the main text).

### Methodology
- Prediction path: a shared sparse random projection matrix P ∈ {-1,0,1}^(d×k) plus small trainable matrices W̃Q, W̃K (reduced dimension k, scale s=k/d) compute approximate scores S̃ = Q̃K̃^T at INT2/4/8 precision. Sparse masks M are derived from S̃ by thresholds or top-k selection.
- Model adaptation: fine-tuning (or training from scratch) with joint loss L = L_Model + λ·L_MSE, which implicitly learns a low-rank, task-adjustable attention score; no architecture change to the original transformer.
- Computation is reformulated as SDDMM (QK^T) and SpMM (AV) plus sparse softmax; structural variants (1×4 and 1×8 column-vector sparsity) are introduced so sparse kernels beat dense GEMM under FP16 on GPU.
- DOTA accelerator: four compute Lanes, each with SRAM, a Reconfigurable Matrix Multiplication Unit (32×16 array of multi-precision FX16/INT8/INT4/INT2 PEs), a Detector for thresholding/mask generation with a scheduling unit, and a Multi-Function Unit; token-parallel dataflow with workload balancing and out-of-order execution.

### Results
- Oracle study: dropping attention weights <0.001 removes 75–95% of weights with no loss (EM 81.50 / F1 88.70 vs. base 81.49 / 88.70); <0.01 removes 94–97% with EM 80.51 / F1 87.85.
- On LRA, DSA masks up to 95% of attention weights without accuracy loss and even slightly improves accuracy at 90–95% sparsity; DSA-99% still achieves 64.04% on Text Classification vs. 53.24% (static local 99% sparsity) and 54.16% (short-sequence dense). Prediction accuracy is ~85–95%.
- Predictor sweep (DSA-90%, Text Classification): accuracy stable for s=0.1–0.33 (65.25–65.63 vs. base 65.12); INT4 65.56, INT8 65.69, INT2 64.23, random mask 60.42.
- Theoretical: 2.79–4.35× MAC reduction with 1.17–1.33% prediction overhead; sparse softmax speeds up 3.0–709.9×; softmax is 47% of attention runtime at l=4096.
- GPU (V100, FP16, 95% sparsity): attention-module speedup 1.97× and end-to-end 1.71× with −0.12% accuracy (1×8); 1.23×/1.19× and −0.06% (1×4). SpMM/SDDMM kernel speedups 1.57×/0.94× (1×4), 1.94×/1.15× (1×8), 1.85×/1.09× (fine-grained). Significant peak-memory reduction vs. dense attention and vs. Performer/Reformer/Linformer latency baselines.
- DOTA accelerator vs. GPU: DOTA-C (accuracy drop <0.5%) averages 152.6× attention and 9.2× end-to-end speedup; DOTA-A (<1.5%) 341.8× and 9.5×; vs. ELSA on attention, 4.5× (DOTA-C) and 10.6× (DOTA-A) faster.

### Limitations
- GPU gains require structural (vector/block) sparsity: fine-grained sparse kernels cannot beat dense GEMM at FP16; DSA-90 on GPU cannot amortize the INT8 approximation overhead (only comparable to dense).
- Evaluation covers only 3 of 6 LRA tasks (ListOps and Pathfinder excluded); most detailed accuracy analysis is on Text Classification.
- Fine-tuning/model adaptation is required; INT2 prediction degrades accuracy; vector sparsity trades accuracy against fine-grained sparsity.
- New bottleneck shifts to Linear (GEMM) computation, which DSA itself does not address.

### Future Work
Not explicitly stated. Implied: optimize the Linear stages with weight pruning/quantization on DOTA; scale to ultra-long 8K–16K sequences where linear-complexity baselines show better scalability; scale out multiple DOTA accelerators for sequence-level parallelism.

## 6. Efficient Classification of Long Documents Using Transformers
**File:** `2022.acl-short.79.pdf`
**Authors:** Hyunji Hayley Park (University of Illinois), Yogarshi Vyas (AWS AI Labs), Kashif Shah (Microsoft; work done while at Amazon)
**Venue/Year:** ACL 2022, Volume 2: Short Papers, pages 702–709

### Abstract
Several approaches exist for classifying long documents with Transformers (truncation, efficient sparse attention, chunking, key-sentence selection), but there is no consensus benchmark for fair comparison. This paper provides a comprehensive evaluation of representative models from each approach on unified, diverse datasets — covering binary, multi-class, and multi-label tasks and different placements of classification-relevant information in documents — measuring accuracy/F1 as well as training time, inference time, and GPU memory. The central finding is that more complex models (Longformer, ToBERT, CogLTX) often fail to outperform simple baselines and behave inconsistently across datasets, despite much higher time and space costs. The authors advocate comprehensive baselines and datasets that better represent long-document classification, and propose simple but strong baseline models.

### Dataset(s) Used
- Hyperpartisan (binary; 516 train / 64 dev / 65 test; avg 744.2 BERT tokens; 53.5% documents >512 tokens).
- 20NewsGroups (20-class; 10,182 / 1,132 / 7,532; avg 368.8 tokens; 14.7% long).
- EURLEX-57K (multi-label, 4,271 labels; 45,000 / 6,000 / 6,000; avg 708.0 tokens; 51.3% long).
- Inverted EURLEX — EURLEX with sections reordered so key information sits at the end.
- CMU Book Summary (multi-label, 227 genre labels; 10,230 / 1,279 / 1,279; avg 574.3 tokens; 38.8% long).
- Paired Book Summary — two book summaries concatenated (5,115 / 639 / 639; avg 1,148.6 tokens; 75.5% long).

### Methodology
Six systems representing four paradigms are fine-tuned and compared with shared hyperparameter search (Adam, lr ∈ {5e-5, 3e-5, 0.005}, dropout 0.1, 20 epochs, best-on-validation selection, results averaged over 5 seeds): (1) BERT truncation to first 512 tokens; (2) Longformer (sparse self-attention up to 4,096 tokens, global-attention [CLS] head); (3) ToBERT — hierarchical chunks of 200 tokens with a Transformer layer over BERT chunk representations (reimplemented from the paper's specification); (4) CogLTX — jointly trained BERT models that select key sentences. Two novel simple baselines are introduced: BERT+TextRank (first 512 tokens plus up to 512 tokens of TextRank-ranked sentences, concatenated representations) and BERT+Random (first 512 tokens plus 512 random-sentence tokens). Metrics: accuracy for Hyperpartisan/20NewsGroups; micro-F1 for the multi-label sets; runtime and GPU memory measured relative to BERT on Hyperpartisan.

### Results
- Full test set (accuracy/micro-F1 %): BERT 92.00 / 84.79 / 73.09 / 70.53 / 58.18 / 52.24 (Hyperpartisan, 20News, EURLEX, Inverted EURLEX, Book Summary, Paired Book Summary); BERT+TextRank 91.15 / 84.99 / 72.87 / 71.30 / 58.94 / 55.99; BERT+Random 89.23 / 84.65 / 73.22 / 71.47 / 59.36 / 56.58; Longformer 95.69 / 83.39 / 54.53 / 56.47 / 56.53 / 57.76; ToBERT 89.54 / 85.52 / 67.57 / 67.31 / 58.16 / 57.08; CogLTX 94.77 / 84.63 / 70.13 / 70.80 / 58.27 / 55.91.
- Sophisticated models beat baselines on only two datasets: Hyperpartisan (Longformer best, 95.69) and Paired Book Summary (Longformer 57.76, ToBERT 57.08, the hardest dataset where BERT is worst at 52.24). Elsewhere the truncating BERT baseline wins (e.g., EURLEX: BERT 73.09 vs. Longformer 54.53). BERT+TextRank/Random outperform CogLTX on five of six datasets.
- On long (>512-token) documents only, the same trend holds (e.g., EURLEX: BERT 66.76 vs. Longformer 44.66).
- Efficiency (relative to BERT): Longformer ≈12× training and inference time (32 GB); CogLTX 104.52× training and 12.53× inference time (<16 GB); ToBERT 1.19×/1.70× but 32 GB; BERT+TextRank/Random ≈2× at 16 GB.

### Limitations
- ToBERT could not be reproduced on 20NewsGroups (GPU OOM; originally reported numbers used), and their CogLTX reimplementation scores 85.15% on 20NewsGroups vs. the originally reported 87.00%.
- Only accuracy and micro-F1 are considered; macro-F1 and other metrics not explored.
- Hyperpartisan is very small (516 training documents), and most datasets place key information within the first 512 tokens, which advantages truncation.
- Longformer/ToBERT required a larger GPU (A100 40 GB) than the baselines (V100 16 GB).

### Future Work
Stated: future studies should evaluate across diverse datasets and information-placement settings (the Inverted EURLEX and Paired Book Summary repurposing are offered as new test beds), and should always include simple BERT/RoBERTa and selection-based baselines to build robust models. Implied: better models for settings with two distinct information blocks (Paired Book Summary) where all models remain weak.

## 7. Transformer-based Models for Long Document Summarisation in Financial Domain
**File:** `2022.fnp-1.10.pdf`
**Authors:** Urvashi Khanna, Samira Ghodratnama, Diego Mollá, Amin Beheshti (Macquarie University)
**Venue/Year:** 4th Financial Narrative Processing Workshop (FNP) @ LREC 2022, Marseille, 24 June 2022, pages 73–78 (ELRA)

### Abstract
Summarizing long financial documents (annual reports averaging ~80–180 pages) is hard because large-scale annotated datasets are scarce and gold summaries require domain experts. The paper presents the authors' systems for the FNS 2022 Financial Narrative Summarisation shared task, built on the Longformer-Encoder-Decoder (LED), whose efficient local+global sparse attention handles inputs up to 16K tokens. The task is formulated as extractive summarisation, and the effect of multi-stage (sequential) fine-tuning — an intermediate fine-tuning stage on a larger related dataset before the target FNS data — is investigated as a way to improve generalisation on niche domains and avoid catastrophic forgetting. The systems achieve promising ROUGE results on the validation set, outperforming previously published state-of-the-art systems on most metrics.

### Dataset(s) Used
- FNS 2022 shared task dataset: annual financial reports from UK (focus), Spanish, and Greek companies published as PDFs; 3,000 training reports with 9,873 summaries, 363 validation reports with 1,250 summaries, and 500 test reports (no gold summaries). Reports have 3–7 gold reference summaries each, which are sections of the report selected by experts (not independently written). Summaries are capped at 1,000 words.
- arXiv summarisation dataset (Cohan et al., 2018) — used as the intermediate fine-tuning stage for sequential fine-tuning, since no large-scale financial summarisation dataset was available.

### Methodology
- LED ("led-large-16384" from HuggingFace) is fine-tuned as an extractive summariser: the input is the first 8,192 tokens of the report; the target is the first 1,024 tokens of a chosen gold summary (the one containing a continuous text block in the report and overlapping most with other references, following Orzhenovskii 2021). The model generates 1,024 tokens; because ROUGE was low when using all generated tokens, post-processing locates the generated text within the source report and extracts the matching 1,000 words as the final summary.
- Hyperparameters: source length 8,192; target length 1,024; epochs 3 or 5; learning rate 5e-5; batch size 1 (due to compute limits); beam size 2 or 4. "macquarie1" and "macquarie2" are two direct fine-tuning variants; "macquarie3" applies sequential fine-tuning (arXiv → FNS) with identical hyperparameters.
- Evaluation with ROUGE-1, ROUGE-2, ROUGE-L, and ROUGE-SU4 F-measures (ROUGE-2 F1 is the official shared-task ranking metric).

### Results
- Validation set: macquarie2 R-1/F 0.442, R-2/F 0.302, R-L/F 0.434, R-SU4/F 0.353; macquarie3 0.443 / 0.302 / 0.432 / 0.352; macquarie1 0.436 / 0.294 / 0.426 / 0.345. Compared with prior published systems — UoBNLP (0.480 / 0.250 / 0.400 / 0.290), TFIDF-SUM-3 (0.433 / 0.209 / 0.374 / 0.250), and MUSE (0.243 / 0.040 / 0.238 / 0.079) — their systems beat prior state of the art on all metrics except R-1/F.
- Official FNS 2022 test results (R-2/F): top-ranked system (LIPI) 0.374 vs. macquarie1 0.303, macquarie3 0.302, macquarie2 0.301 — i.e., other participants outperformed them on the test set.
- Sequential fine-tuning showed no significant improvement over direct fine-tuning.

### Limitations
- LED identifies the beginning of narrative sections well but struggles to identify the end span of summaries in very long documents; LED scales to 16K input tokens but not to 16K decoder output tokens (its design assumes short outputs), which the authors link to the failure of staged fine-tuning to help.
- Sequential fine-tuning gave no measurable benefit.
- Only English (UK) summarisation was attempted despite the trilingual task.
- Batch size limited to 1 by computational constraints.
- On the official test set their systems were below the winning system.

### Future Work
Stated: to locate the end span of the summary, truncate the input into smaller chunks, feed each to the language model, and concatenate the extracted summaries; additionally explore graph-based neural networks to better capture inter-sentence relationships.

## 8. DAM: Dynamic Attention Mask for Long-Context Large Language Model Inference Acceleration
**File:** `2025.findings-acl.242.pdf`
**Authors:** Hanzhi Zhang, Heng Fan, Kewei Sha, Yan Huang, Yunhe Feng (University of North Texas; LLaVi Lab)
**Venue/Year:** Findings of the Association for Computational Linguistics: ACL 2025, pages 4663–4676

### Abstract
Long-context LLM inference is bottlenecked by the quadratic cost of self-attention. Existing sparse-attention methods impose static, predefined masks (sliding window/global) or layer-/head-level predefined patterns that ignore the heterogeneous, input-dependent attention structures of individual attention maps, hurting retrieval accuracy in long-sequence tasks. The paper introduces DAM (Dynamic Attention Mask), a fine-tuning-free method that assigns adaptive sparse masks at the granularity of each attention map (per layer and head), capturing heterogeneous patterns without predefined mask structures. By learning context-aware attention structures from a frozen pretrained model and extrapolating their structural regularities, DAM stays highly aligned with full-attention models, keeping retrieval performance nearly intact while reducing memory and compute, providing a scalable alternative for long-context LLM deployment.

### Dataset(s) Used
- LongEval benchmark — key-value/line retrieval, 100 items per sequence-length level, inputs 3.1K–38.7K tokens (200–3,100 lines), tested up to ~40K (and discussed to 104K) tokens.
- LV-Eval benchmark — long-context QA at 16K–256K lengths (reported up to 64K), including single-hop datasets (cmrc-mixup, multifieldqa-en-mixup, multifieldqa-zh-mixup) and multi-hop datasets (dureader-mixup, loogle-CR-mixup, loogle-MR-mixup, hotpotwikiqa-mixup, lic-mixup).
- Multi-News — used as the dataset from which attention maps are captured to generate masks.
- Models: LLaMA-3.2-1B-Instruct, LLaMA-3.2-3B-Instruct, Vicuna 7B; hardware 4×A100 40GB, 2×H100 80GB, 1×A100 40GB.

### Methodology
Two-stage pipeline: (1) Mask generation — a frozen pretrained model processes inputs truncated to the Pattern Capture Length (PCL, L = min(S, L_max); PCL = 512 in experiments). Mean attention maps per layer/head are normalized and feature-amplified with a Box-Cox transformation (λ = 0.5) to make small/intermediate values visible; binary thresholding (τ = 0.3) yields "true masks" M^(ℓ,h). Structural pattern matching against a pool of diagonal (P_diag,r) and vertical (P_vert,c) patterns computes match scores γ_k; patterns with γ_k ≥ µ (µ = 0.8; robust across 0.7–1.0) are summed into "extended masks." (2) Inference — for S ≤ L the true mask is applied; for S > L the extended mask extrapolates the L×L true mask to S×S using matched structural positions. Masks are applied to attention logits before softmax (masked logits set to −∞), requiring no weight updates or custom kernels. Configuration is derived from observed behavior (e.g., dense LLaMA 3.2 3B OOMs beyond 8K tokens on an A100 40GB).

### Results
- LongEval line retrieval: DAM averages 0.7966 accuracy vs. 0.8011 for full attention across 3.1K–38.7K tokens; MoA and StreamingLLM drop sharply beyond 20K tokens to 0.394 and 0.356. DAM tracks dense-model accuracy across all lengths and keyword positions on both LLaMA 3.2 3B and 1B (where MoA/StreamingLLM degrade from ~6K and H2O degrades almost immediately).
- LV-Eval: at 64K tokens, DAM scores 18.61 vs. 19.29 for full attention; MoA 7.56, StreamingLLM 7.47, H2O 7.59.
- Efficiency: LLaMA 3.2 1B at 8K uses 10.64 GB with DAM vs. 38.10 GB dense (dense OOMs beyond 8K); DAM also enables 8K inference for LLaMA 3.2 3B and Vicuna 7B where dense attention OOMs (Vicuna 7B: 39.14 GB at 2K with DAM vs. OOM dense). Throughput: LLaMA 1B at 4K reaches 941 tokens/s with DAM vs. 633 with FlashAttention (≈33% lower latency); FLOPs reduced from O(L²) to O(sL), s ≪ L.

### Limitations
- (Stated in Section 7) Dynamic mask generation adds preprocessing overhead compared with fixed masks; optimizing mask generation remains a challenge.
- The approach assumes attention's structured sparsity can be learned and generalized, which may not align with optimal information flow for every task.
- Multi-million-token or continuously streaming inputs remain difficult because of memory needed to store and extend masks.
- Full attention maps must be computed once during the mask-capture stage (an upfront cost); throughput at 8K is below FlashAttention's tiling-driven spikes in their measurements.

### Future Work
Stated in Section 7: adaptive learning mechanisms that refine sparsity patterns based on downstream task performance, and hybrid models integrating retrieval-based or memory-augmented techniques for extreme-length/streaming contexts. Implied: fusing DAM's sparse layout with memory-efficient tile-based kernels such as FlashAttention (noted in the efficiency discussion).

## 9. Focal Self-attention for Local-Global Interactions in Vision Transformers
**File:** `2107.00641v1.pdf`
**Authors:** Jianwei Yang, Chunyuan Li, Pengchuan Zhang, Xiyang Dai, Bin Xiao, Lu Yuan, Jianfeng Gao (Microsoft Research Redmond & Microsoft Cloud + AI)
**Venue/Year:** arXiv preprint 2107.00641v1 (cs.CV), July 2021 — marked "Preprint. Under review."

### Abstract
The paper argues that prior efficient vision transformers use either coarse-grained global attention (losing fine local detail) or fine-grained local attention (losing long-range context), both of which cripple the modeling power of full self-attention. It introduces **focal self-attention**, where each token attends its closest surrounding tokens at fine granularity and distant tokens at coarse granularity (spatially pooled summaries), enabling efficient coverage of the entire feature map. Built on this, the **Focal Transformer** achieves 83.5% (51.1M params) and 83.8% (89.8M params) Top-1 on ImageNet at 224×224, consistently outperforming Swin Transformers as backbones across six object detectors, and sets new SoTA on COCO detection/instance segmentation and ADE20K segmentation.

### Dataset(s) Used
- **ImageNet-1K** — image classification (1.28M images), 224×224; Focal-Large is initialized from a Swin-Large ImageNet-22K-pretrained checkpoint and fine-tuned on ImageNet-1K (not pretrained from scratch on 22K).
- **COCO 2017** — object detection/instance segmentation, 118K training / 5K mini-val images, plus test-dev for SoTA systems (RetinaNet, Mask R-CNN, Cascade/ATSS/RepPointsV2/Sparse R-CNN, HTC++, DyHead).
- **ADE20K** — semantic segmentation (UperNet), 20K/2K train/val.

### Methodology
Focal self-attention works at the **window level**: the feature map is partitioned into windows of size 7×7 (queries per window), and for each window keys/values are gathered at L granularity levels via **sub-window pooling** — level 0 attends fine-grain neighboring tokens (focal region size 13), level 1 attends pooled tokens (focal window size 7) with region size {7, 5, 3, 1} across the four stages. A learnable per-level relative position bias is added. Complexity is O((L + Σ_l (s_r_l)²)·(M·N)·d) vs. quadratic O((MN)²d) for full attention; at high resolution it yields a much larger receptive field per attended token. The architecture is a 4-stage hierarchical (multi-scale) backbone with 2 focal levels per layer (Focal-Tiny/Small/Base mirroring Swin sizes). For detection at higher resolution, focal sizes are increased to (15, 13, 9, 7). Notably, window shift (as in Swin) is unnecessary since cross-window interaction already exists at both granularities.

### Results
- **ImageNet-1K Top-1:** Focal-Tiny 82.2% (Swin-T 81.2, DeiT-S 79.9, PVT-S 79.8); Focal-Small 83.5% (Swin-S 83.1, ViL-M 83.3); Focal-Base 83.8% (Swin-B 83.4).
- **COCO (1× schedule):** Focal-T RetinaNet 43.7 box mAP vs. Swin-T 42.0; Mask R-CNN 44.8 APb / 41.0 APm vs. Swin-T 43.7/39.8; Focal-B 46.3/43.2 vs. Swin-B 45.0/42.3.
- **COCO (3× + MS):** Focal-T 45.5 RetinaNet APb and 47.2/42.7 Mask R-CNN; gains of +0.3 to +1.1 over Swin at comparable size/FLOPs.
- **Four other detectors (3×):** Focal-T beats Swin-T by +1.0 (Cascade R-CNN, 51.5 vs 50.5), +2.3 (ATSS, 49.5 vs 47.2), +1.2 (RepPointsV2, 51.2 vs 50.0), +1.1 (Sparse R-CNN, 49.0 vs 47.9).
- **System-level SoTA:** Focal-L + HTC++ (multi-scale) 58.1/50.9 mini-val, 58.4/51.3 test-dev box/mask mAP; Focal-L + DyHead 58.7 test-dev box mAP — new SoTA with fewer FLOPs (1081G vs 965G comparable; 1165G vs 1470G for HTC++) and fewer params than Swin-L.
- **ADE20K:** Focal-L UperNet 54.0 single-scale / 55.4 multi-scale mIoU (Swin-L 52.1/53.5).
- **Ablations:** window-only model drops to 80.1 Top-1 / 38.8 bbox mAP; local and global branches are complementary; removing window shift from Focal does not hurt (82.2 vs 81.9 with); Focal-Tiny with 4 stage-3 layers (81.4) exceeds Swin-Tiny with 6 (81.2); faster learning convergence than Swin; but inference is slower than Swin at similar FLOPs.

### Limitations
- Extra computational and memory cost from attending coarsened global tokens in addition to local ones (stated).
- Slower measured runtime than Swin at similar FLOPs (token extraction + global pooling overhead; appendix).
- Only a two-level (local + single coarse level) instantiation of the focal idea was explored; heuristic rather than learned granularity selection.
- The system-level model relies on Swin's 22K-pretrained weights for initialization rather than its own 22K pretraining (limited resources, stated).

### Future Work
- Reduce the extra cost, e.g., via fewer transformer layers (depth ablation "scratched the surface").
- Apply focal attention to monolithic vision transformers and to transformers in both vision and language domains (stated).
- Implied: automatic/optimal choice of focal window/region sizes, and hardware-efficient kernels for windowed focal attention.

## 10. Contextual Attention Network: Transformer Meets U-Net
**File:** `2203.01932v2.pdf`
**Authors:** Reza Azad, Moein Heidari, Yuli Wu, Dorit Merhof (RWTH Aachen University; Iran University of Science and Technology; Fraunhofer MEVIS)
**Venue/Year:** arXiv preprint 2203.01932v2 (eess.IV), March 2022 (LNCS-style formatting; no venue stated in the PDF)

### Abstract
CNN/UNet-based medical image segmentation fails to build long-range dependencies due to the convolution's limited receptive field, while prior transformer-based medical segmentation models capture global context but mishandle local information and object-level interactions, blurring boundaries. The paper proposes a **Contextual Attention Network (CAN)** that couples a Transformer branch (for long-range contextual dependency) with a CNN encoder (for local semantics) plus an object-level representation (boundary heatmap), and a **contextual attention module** that adaptively recalibrates CNN features using image-level and region-level signals from the Transformer. It reports state-of-the-art results on several large-scale public medical segmentation datasets.

### Dataset(s) Used
- **ISIC 2017, ISIC 2018, PH2** — skin lesion (dermoscopy) segmentation benchmarks; images downsized from 576×767 to 256×256, standard train/val/test splits following prior literature.
- **SegPC-2021** — multiple myeloma plasma cell segmentation (microscopy, bone marrow aspirate slides); 290 training images split into train/val, original challenge validation set used as test.

### Methodology
A **two-stream** architecture. Stream 1: a semi U-Net with an ImageNet-pretrained ResNet encoder and a 4-block decoder, which additionally predicts a **boundary heatmap** B via a 1×1 convolution + sigmoid to model object-level/regional interaction. Stream 2: a ViT-style patch transformer (non-overlapping patches, 1-D learned positional embeddings, MSA+MLP blocks, 4 heads) producing two signals: the **image-level contextual representation (ICR)** (reshaped last-layer features through 1×1 conv + sigmoid) and **region importance coefficients (RIC)** (per-patch foreground distribution). The **contextual attention module** then (i) channel-normalizes CNN features à la squeeze-and-excitation, (ii) adds the boundary map to emphasize boundary areas, (iii) scales features by RIC, and (iv) concatenates ICR and aggregates with 1×1 conv + BN + activation. Trained end-to-end with a joint loss: segmentation cross-entropy + boundary BCE + RIC MSE (weighted by λ1–λ3). Optimized with Adam, batch size 4, LR 1e-4, 100 epochs on an RTX 3090; evaluated with DSC, sensitivity, specificity, accuracy, and mIOU.

### Results
- **ISIC 2017:** DSC 0.9164 (SE 0.9128, ACC 0.9660) vs. best prior MCGU-Net 0.8927, FAT-Net 0.8500, TransUNet 0.8123, U-Net 0.8159.
- **ISIC 2018:** DSC 0.9059 (ACC 0.9603) vs. MCGU-Net 0.895, FAT-Net 0.8903, U-Net 0.8545; achieved without any augmentation strategy, unlike FAT-Net.
- **PH2:** DSC 0.9414 (ACC 0.9647) — slightly below FAT-Net (0.9440, ACC 0.9703) here, while beating TransUNet (0.8840), MedT (0.9122), U-Net (0.8936); the paper claims superiority on "almost all" benchmarks.
- **SegPC-2021:** mIOU 0.9395 vs. frequency recalibration U-Net 0.9392, XLAB 0.9360, U-Net baseline 0.7665; notably strong on highly overlapping cells.
- **Ablation (ISIC 2018):** full model DSC 0.906; removing the Transformer branch → 0.905; removing boundary module → 0.896; removing contextual attention module → 0.901 — every module contributes.

### Limitations
- No explicit limitations section in the paper.
- Small-scale training setup (batch size 4, single RTX 3090); evaluation at reduced 256×256 resolution.
- Depends on an ImageNet-pretrained ResNet encoder; the Transformer operates on full-image patch sequences (no token-sparsification or efficiency analysis is reported — attention cost not measured).
- On PH2 it does not surpass FAT-Net despite overall SoTA claims; gains over the strongest baseline on SegPC are marginal (0.9395 vs 0.9392 mIOU).

### Future Work
Not explicitly stated. Implied: extension to 3D volumes and other imaging modalities, larger multi-center validation, and attention-mechanism variants for boundary refinement (in line with the authors' stated motivation of adaptively combining local and global representations).

## 11. Global-local Motion Transformer for Unsupervised Skeleton-based Action Learning
**File:** `2207.06101v1.pdf`
**Authors:** Boeun Kim, Hyung Jin Chang, Jungho Kim, Jin Young Choi (Seoul National University; Korea Electronics Technology Institute; University of Birmingham)
**Venue/Year:** arXiv preprint 2207.06101v1 (cs.CV), July 2022 (LNCS/ECCV-style formatting; no venue stated in the PDF)

### Abstract
Existing transformer pretraining for skeleton-based action learning (H-transformer) predicts only instantaneous joint velocities from adjacent frames, learning local rather than global attention, and ignores person-to-person interactions. The paper proposes **GL-Transformer**, whose **global-local attention (GLA)** mechanism lets global body motions and local joint motions attend to each other in both spatial and temporal multi-head attention modules, and a novel pretraining objective, **multi-interval pose displacement prediction (MPDP)**, that predicts displacement direction and magnitude over multiple time intervals to induce long-range attention. It also adds natural-speed masked sequences and trainable "tight" positional embeddings. It outperforms state of the art by notable margins on NTU-60, NTU-120, and NW-UCLA under the linear evaluation protocol and semi-supervised settings.

### Dataset(s) Used
- **NTU-RGB+D 60 (NTU-60)** — 56,880 3D skeleton sequences, 60 action classes, up to 2 actors, 25 joints/person; evaluated cross-subject (xsub) and cross-view (xview).
- **NTU-RGB+D 120 (NTU-120)** — 113,945 sequences, 120 classes; xsub and cross-setup (xset) splits.
- **NW-UCLA** — 1,494 sequences, 10 subjects, 20 joints, 10 classes; views 1–2 train, view 3 test.

### Methodology
Input sequences are disentangled into **global translational motion** (trajectory of the center/spine joint, per person) and **local joint motions** (joints relative to center), each linearly embedded. The model stacks N=4 GL-Transformer blocks, each containing **spatial-MHA** (inter-joint, global(body)-from/to-local(joint), and person-to-person attention over concatenated multi-person tokens) and **temporal-MHA** (attention between any two frames for all persons). A **trainable spatial-temporal positional embedding** is injected into every block ("tight" embedding) rather than once at the input. **Natural-speed input** with attention masks: sequences keep their original length up to Tmax (300 NTU / 50 NW-UCLA), padded with [PAD] dummy tokens whose attention columns are masked to −∞. **MPDP** pretraining: predict, via softmax classification heads, the direction (27 classes: per-axis +/−/none) and quantized magnitude of pose displacement between frame t and t−n for multiple intervals (best: n ∈ {1, 5, 10}); loss is a weighted sum of direction and magnitude cross-entropies over frames, persons, and intervals. Evaluation: frozen backbone + linear classifier; also semi-supervised fine-tuning on 5%/10% labels. Config: AdamW, LR 5e-4 (×0.99/epoch), 120 epochs NTU / 300 NW-UCLA, batch 128.

### Results
- **NTU-60 (linear):** 76.3% xsub / 83.8% xview vs. H-transformer 69.3/72.8 (+7.0/+11.0), CrosSCLR-joint 72.9/79.9, 'TS' Colorization 71.6/79.9.
- **NTU-120 (linear):** 66.0% xsub / 68.7% xset vs. CrosSCLR-joint 58.8/53.3, CRRL 56.2/57.0.
- **NW-UCLA (linear):** 90.4% vs. 'TS' Colorization 90.1, H-transformer 83.9.
- **Semi-supervised:** NTU-60 5%/10% — 64.5/68.6 xsub, 68.5/74.9 xview (beats CrosSCLR, ASSL, MS2L); NW-UCLA 58.5/74.3.
- **Ablations (NTU-60):** raw pose 71.1/73.5 → local-only motions 74.2/81.9 → global+local disentanglement (GLA) 75.4/82.8; adding magnitude prediction 75.7/82.9; intervals {1,5,10} best 76.3/83.8, adding interval 15 lowers performance (75.7/83.4); person-to-person attention raises NTU-120 xsub from 64.9→66.0 (two-person classes 71.6→73.5); trainable tight PE 76.3/83.8 vs. sinusoidal 75.5/83.3; natural-speed input 76.3/83.8 vs. sampling-150 frames 75.1/80.2; random joint corruption hurts (20% corrupted → 72.4/79.0) since MPDP is not a reconstruction task.

### Limitations
- Dense full self-attention in space and time is memory- and compute-hungry; the authors explicitly note memory usage/computation are expected to be reduced via sparse attention, i.e., the current model does not use it.
- Best interval set {1, 5, 10} is dataset-dependent — adding a 15-frame interval degrades accuracy (max interval limited by inter-frame dependency).
- Pretraining with corrupted/masked joints degrades performance (no masking-based pretraining support like BERT/MAE-style schemes).
- Small model (4 blocks; per-joint embedding D=6) evaluated mainly on benchmark recognition; no efficiency/latency measurements reported.

### Future Work
- Learn richer skeleton features jointly (e.g., positions and bones) for richer representations.
- Adopt sparse attention (citing Sparse Transformers and Longformer) to reduce memory and computation (stated).
- Scale to a larger model pretrained on many skeleton sequences extracted from unspecified web videos, and apply to other downstream human-action tasks (stated).

## 12. Slide-Transformer: Hierarchical Vision Transformer with Local Self-Attention
**File:** `2304.04237v1.pdf`
**Authors:** Xuran Pan, Tianzhu Ye, Zhuofan Xia, Shiji Song, Gao Huang (Department of Automation, BNRist, Tsinghua University)
**Venue/Year:** arXiv preprint 2304.04237v1 (cs.CV), April 2023

### Abstract
Existing efficient attention in vision transformers uses sparse global attention (PVT, DAT) or window attention (Swin, CSwin), which compromises local feature learning or relies on hand-crafted patterns. **Local attention** (each query attends only its neighboring pixels) combines convolution's inductive bias with self-attention's dynamic feature selection, but prior implementations either use the inefficient Im2Col function or custom CUDA kernels that don't generalize to non-CUDA devices. The paper proposes **Slide Attention**, which re-interprets Im2Col from a row-based view (each row = feature map shifted in one direction), replaces shifts with efficient **depthwise convolutions**, and adds a **deformed shifting module** (re-parameterized learnable conv path) that relaxes fixed key/value positions to deformed local features. It is plug-compatible with several advanced ViTs and various hardware (GPU, Metal Performance Shaders, iPhone), with consistent gains across benchmarks.

### Dataset(s) Used
- **ImageNet-1K** — classification, 1.28M train / 50K val images, 300 epochs.
- **COCO** — object detection/instance segmentation, 118K train / 5K val (Mask R-CNN, Cascade Mask R-CNN, RetinaNet; 1× and 3× schedules).
- **ADE20K** — semantic segmentation, 20K train / 2K val (SemanticFPN and UperNet).

### Methodology
The Slide Attention module realizes k×k local attention using only common convolution ops: (1) a **row-based view of Im2Col** proves that building key/value matrices column-wise (one column per query's local window) is equivalent to stacking k² rows, each being the feature map shifted in one direction (u,v); (2) each such shift is implemented as a **depthwise convolution with a designed one-hot kernel**, and the k² convolutions boil down to a single group convolution, exploiting optimized conv kernels on any hardware; (3) a **deformed shifting module** adds a parallel path with randomly-initialized learnable depthwise kernels (a linear combination of local features, analogous to deformable convolutions), merged with the fixed shift path at inference via **re-parameterization** (RepVGG-style) so capacity increases at zero inference cost. The module is a plug-in for early stages (stages 1–2) of five backbones: PVT, PVTv2, Swin, CSwin, and NAT, with window size k=3.

### Results
- **ImageNet-1K:** Slide-PVT-T 78.0 (+2.9 over PVT-T), Slide-PVT-S 81.7 (+1.9), Slide-PVT-M 82.9 (+1.7), Slide-PVT-L 83.9 (+2.2); Slide-Swin-T 82.3 (+1.0), Slide-Swin-S 83.7 (+0.7), Slide-Swin-B 84.2 (+0.7); Slide-CSwin-B 84.7 (+0.5); Slide-NAT-S 84.3 (+0.6). Based on PVT it achieves 0.5% higher accuracy with only 60% FLOPs; PVTv2/Swin variants match or beat larger baselines at 60–70% FLOPs.
- **Local-attention head-to-head (Swin-T setting, RTX 3090):** Ours 82.3% @ 790 FPS vs. SASA 81.6 @ 644, SAN 81.4 @ 670, NAT 81.8 @ 821; NAT-Mini setting: Ours 82.4 @ 998 FPS vs. NAT 81.8 @ 1045.
- **COCO (Mask R-CNN 1×):** Slide-PVT-T 40.4 APb vs. PVT-T 36.7 (+3.7); Slide-PVT-S 42.8 vs. 40.4; RetinaNet: Slide-PVT-S 42.4 vs. 38.7; Cascade Mask R-CNN 3×: Slide-Swin-T 51.1 vs. 50.4, Slide-Swin-S 52.5 vs. 51.9, Slide-Swin-B 52.7 vs. 51.9 APb. Small-object detection improves by up to 4.5%.
- **ADE20K:** SemanticFPN Slide-PVT-T 38.43 mIoU vs. 36.57; UperNet Slide-Swin-T 45.67 vs. 44.51, Slide-Swin-S 48.46 vs. 47.64, Slide-Swin-B 48.58 vs. 48.13.
- **Runtime:** On iPhone 12, Slide attention (Swin-small) beats the vanilla Swin-Base with a 1.7× speedup; up to 2.3× speedup over baselines on Metal Performance Shaders, and 3.7×–3.9× over Im2Col-based local attention.
- **Ablations:** Applying slide attention to stages 1–2 only is best (82.3); extending to stages 3 (82.2) or all four stages (81.3, −1.0) hurts, confirming conv-like modules belong at early stages; k=3 is the best efficiency/accuracy trade-off — larger windows give only marginal gains at large runtime cost.

### Limitations
- Enlarging the local window yields only marginal accuracy improvements with sharply increased inference time (stated, Appendix F) — long-range coverage is not addressed by this module.
- The module helps mainly at early stages; applying it to deeper stages degrades performance (−1.0 Top-1 when applied to all four stages).
- It is a local (fixed-neighborhood) attention pattern; cross-window communication relies on the host backbone's remaining global/window attention stages rather than being provided by the module itself.

### Future Work
- A better performance–efficiency trade-off with larger window sizes is explicitly named an "important future direction."
- Implied: combining slide attention with long-range or sparse attention mechanisms to cover global context beyond the local window, and further hardware-agnostic optimizations for edge devices.

## 13. SinkLoRA: Enhanced Efficiency and Chat Capabilities for Long-Context Large Language Models
**File:** `2406.05678v1 (1).pdf`
**Authors:** Hengyu Zhang (Monash University; corresponding author)
**Venue/Year:** arXiv preprint (cs.CL, 2406.05678v1, June 2024), marked "Preprint. Under review."

### Abstract
The paper targets the quadratic cost of self-attention when extending LLM context lengths. It builds on LongLoRA, whose Shifted Sparse Attention (S2-Attn) enables context extension but is inefficient, reaching only 39% of the perplexity improvement of full attention because the cyclic head shift disrupts attention-head structure and causes unnecessary inter-group information exchange. The proposed SinkLoRA improves the work partitioning via Sink Fixed Attention (SF-Attn): a segmentation-and-reassembly algorithm that proportionally returns cyclically shifted attention-head groups to their un-shifted state, combined with global attention over a few initial "sink attention tokens," achieving 92% of the perplexity improvement of full attention after fine-tuning. It further integrates the SOTA H2O KV-cache compression algorithm for optional accelerated inference, and fine-tunes with a self-collected LongAlpaca-plus dataset. Code, models, datasets, and demos are released on GitHub.

### Dataset(s) Used
- **LongAlpaca-plus** (self-collected instruction-tuning set, 28,000 entries): Natural Questions 44% (12,320), RedPajama 27% (7,560), Book Summarization 18% (5,040), LongQA 11% (3,080).
- **Evaluation:** PG19 (validation split, perplexity), Proof-pile (test split, perplexity), LongBench (bilingual, 21 tasks / 6 categories), LongChat topic retrieval (3k–16k contexts), synthetic passkey retrieval, OpenBookQA (for H2O KV-budget accuracy).

### Methodology
SinkLoRA is a complete update of LongLoRA: LoRA fine-tuning with trainable embedding/normalization layers, Position Interpolation, Flash-Attention2, and DeepSpeed. SF-Attn replaces the cyclic shift of S2-Attn with a segmentation & reassembly algorithm: the second half of attention heads is shifted by half the group size with wrap-around, attention is computed within fixed groups, and the output is shifted back before the feed-forward layer, making sparse shifted attention behave like fixed window attention with clean head structure and no information leakage between groups. On top, the first four tokens are designated "sink attention tokens" that attend to all tokens and are attended by all tokens (Longformer/BigBird-style global attention, StreamingLLM-inspired), keeping combined complexity at O(n log n). At inference, an H2O-based KV-cache eviction class is added (LongLoRA only supports full attention at inference), enabling flexible deployment with reduced KV budgets.

### Results
- Llama2-7B (train ctx 8192, proof-pile PPL): SF-Attn 8.60/8.17/7.85 at 4096/6144/8192 eval vs Full-Attn 8.59/8.16/7.83 and S2-Attn 9.10/8.82/8.60. Llama3-8B: SF-Attn 5.11/4.86/4.66 vs Full-Attn 5.10/4.85/4.65, S2-Attn 5.40/5.24/5.13.
- Max fine-tunable context on 2×A100: 16,384 for both 7B and 8B models; 7B at 16k reaches PPL 8.05 (eval 16384); RTX 4090 feasible for 7B at 8192.
- Training efficiency: ~1.8× less memory and ~1.8× faster than full fine-tuning (retaining LongLoRA's efficiency).
- Passkey retrieval (fine-tuned at 32,768): no accuracy degradation up to 33k–36k context vs LongLoRA's 30k–34k.
- Topic retrieval: Ours-8B scores 1.00/1.00/1.00/0.98/0.96 at 3k/6k/10k/13k/16k, comparable to LongChat-13B (1.00/1.00/1.00/0.98/0.90) at lower fine-tuning cost.
- LongBench: Ours-7B avg 38.8 (best code score 59.2, beating GPT-3.5-Turbo's 54.1) vs LongLoRA-7B 36.8 and GPT-3.5-Turbo 44.0; weakest on Synthetic (22.3 vs 37.8).
- H2O inference (Llama-3-8B, PG19 validation): Full 9.2/6.9/4.7 hours at 50/75/100% KV budget vs H2O 6.2/5.8/4.4 — up to ~1.5× faster while maintaining accuracy; the "Local" strategy degrades on OpenBookQA as budget shrinks.
- Ablations (PG19): SF-Attn 8.64 vs S2-Attn+Global 8.91, S2-Attn+S&R 8.86, S2-Attn 9.09; shift-up only 9.35, shift-back only 9.60; SF-Attn beats Sparse Fixed (8.85/8.50/8.24), Stride (8.81/8.47/8.22) and Random (8.78/8.44/8.20) variants.

### Limitations
- No dedicated limitations section; LongBench shows a clear weakness on synthetic tasks (22.3 vs GPT-3.5's 37.8).
- Fine-tuning experiments capped at 16k context on the 2×A100 testbed (32k only demonstrated via passkey retrieval).
- H2O-based token eviction discards evicted context entirely (an issue the paper itself notes for such methods in related work).
- Single-author preprint; evaluation scale and writing polish are limited (e.g., minor inconsistencies between tables).
- Ablations are PPL-only on PG19; no wall-clock kernel-level benchmarks for SF-Attn itself.

### Future Work
Stated: further optimizing the attention mechanisms, exploring compatibility of SinkLoRA with other LLM types and position encodings, and investigating more advanced KV-cache management techniques for more flexible/efficient inference.

## 14. Global and Local Attention-Based Transformer for Hyperspectral Image Change Detection
**File:** `2411.14109v1.pdf`
**Authors:** Ziyi Wang, Feng Gao (corresponding), Junyu Dong (Ocean University of China); Qian Du (Mississippi State University)
**Venue/Year:** IEEE Geoscience and Remote Sensing Letters (manuscript in GRSL format), arXiv v1: 21 Nov 2024

### Abstract
Transformer-based hyperspectral image (HSI) change detection performs well, but existing attention mechanisms represent local features poorly: Transformers overemphasize global features, losing local detail, and their FFNs are limited in non-linear transformation and susceptible to noise. The paper proposes GLAFormer, containing a Global and Local Attention Module (GLAM) that fuses high-frequency and low-frequency signals, and a Cross-Gated Feed-Forward Network (CGFN) that emphasizes salient features and suppresses noise. GLAM splits attention heads into global attention over downsampled (pooled) feature maps and local non-overlapping window attention. Experiments on three HSI datasets show superiority over state-of-the-art change detection methods; code is released.

### Dataset(s) Used
- **River** dataset (river in Jiangsu Province, China) — EO-1 Hyperion imagery.
- **Farmland** dataset (Yancheng City, Jiangsu Province, China).
- **Hermiston** dataset (irrigated farmland, Hermiston City, Oregon, USA).
- All multi-temporal; 3% of samples for training, 2% validation, remainder testing.

### Methodology
Two patches (T1, T2) of the same area pass through two parallel GLAFormer encoders (4 blocks, 8 heads), whose features are fused and mapped to a change map by convolutional and fully connected layers. Each GLAFormer block = GLAM + CGFN. **GLAM:** input channels are evenly split (reducing parameters and complexity); the local branch applies standard self-attention within non-overlapping 3×3 windows (with 1×1 conv Q/K/V projections) to capture high-frequency detail; the global branch average-pools each 3×3 window into 9 tokens that serve as keys/values while queries come from the original feature map, capturing low-frequency/global dependencies; outputs are concatenated. **CGFN:** two parallel paths with multi-scale depth-wise convolutions (3×3 and 5×5 plus 1×1 projections), cross-gating via element-wise multiplication with GELU-activated gates, element-wise summation, and a residual connection, amplifying informative features and mitigating noise. Training: PyTorch, 100 epochs, single NVIDIA 4090, Adam (lr 0.0006), batch 128, 9×9 input patches, embedding dimension 256; metrics are Overall Accuracy (OA) and Kappa.

### Results
- River: GLAFormer OA 97.81%, Kappa 83.72 — best among IR-MAD (94.07/62.96), SSA-SiamNet (94.87/72.43), SSCNN-S (95.53/75.67), CDFormer (94.92/72.76), SSTFormer (96.72/81.63), CSDBF (95.56/75.61), GTMSiam (97.11/82.93); +0.70% OA, +0.78% Kappa over GTMSiam.
- Farmland: OA 98.95%, Kappa 97.14 (+1.58%/+3.11% over GTMSiam); Hermiston: OA 97.23%, Kappa 91.68 (+1.57%/+4.42% over GTMSiam); average Kappa gain of 2.77% across the three datasets vs the previous SOTA GTMSiam.
- Qualitatively, GLAFormer produces change maps closer to ground truth with cleaner boundaries and less noise (e.g., only GLAFormer and SSTFormer detect subtle alterations in a Farmland region).
- Ablations (OA): Basic Transformer 97.19/97.87/94.42; w/o GLAM 97.17/98.54/95.20; w/o CGFN 97.64/98.66/96.97; full GLAFormer 97.81/98.95/97.23 on River/Farmland/Hermiston — both modules are necessary.

### Limitations
- No explicit limitations section.
- Evaluation restricted to three relatively small Hyperion-based datasets with only 3% training samples; no public large-scale benchmark.
- No reported computational cost comparison (FLOPs/latency/parameters) against baselines, despite the channel-splitting design being motivated by efficiency.
- Fixed 3×3 window/pooling sizes and a fixed 4-block/8-head configuration; hyperparameter sensitivity is not analyzed.

### Future Work
Not explicitly stated. Implied: extending the global/local attention design to other remote-sensing tasks and sensors, reporting or improving hardware efficiency of the architecture, and evaluating robustness across more diverse change-detection scenarios.

## 15. Core Context Aware Transformers for Long Context Language Modeling
**File:** `2412.12465v3.pdf`
**Authors:** Yaofo Chen, Zeng You, Shuhai Zhang, Haokun Li, Yirui Li, Yaowei Wang, Mingkui Tan (SCUT, Peng Cheng Lab, Pazhou Lab, HIT)
**Venue/Year:** ICML 2025 (PMLR 267, Vancouver); arXiv v3: 4 Aug 2025

### Abstract
As context length L grows (e.g., 128K), much of the context becomes redundant, hurting representation quality and wasting compute/storage. The paper proposes CCA-Attention, a plug-and-play replacement for self-attention with two complementary modules: (1) a Globality-aware pooling module that groups input tokens and dynamically compresses each group into one significance-weighted "core token," so attention focuses on core context and reduces redundancy; and (2) a Locality-preserving module that attends to neighboring tokens for fine-grained local context. CCA-Attention can be integrated into pretrained LLMs with minimal fine-tuning, achieving linear-time attention, and experiments show superiority in long-context modeling and efficiency over state-of-the-art methods.

### Dataset(s) Used
- **SlimPajama** (627B-token open replica of the LLaMA pretraining mix: 82% web, 4.5% GitHub code, 4.5% Wikipedia, 4.5% books, 2.5% ArXiv, 2.0% StackExchange) — fine-tuning corpus (2.10B tokens at 32K; 5B tokens at 80K).
- **LongBench / LongBench-E** (bilingual, 21 tasks, 4,750 test samples; LongBench-E length-balanced, 95% of samples <31K).
- **Multi-document QA EM score** from Lost in the Middle (NaturalQuestions-Open + Wikipedia; 20 docs at 4K up to 755 docs at 128K).
- Supplementary: **RULER** (8K–64K), **MMLU** (5-shot), **Proof-pile** (perplexity ablations).

### Methodology
Input tokens are split into m = ⌊L/g⌋ groups of size g. Group-wise weighted pooling computes each group's core token via the last token's query attending over the group's keys (softmax-weighted sum), yielding m core tokens C; keys/values for the global branch (K_G, V_G) are derived from C, while the local branch uses the original tokens within a window of s tokens (with alignment (i−s) mod g so every key participates). Final attention concatenates global and local keys/values: Att_i = softmax(Q_i[K̄_G; K̄_L]ᵀ/√d)[V̄_G; V̄_L]. Proposition 1 proves full "reachability": every token still accesses all preceding tokens through core tokens. Complexity is O(Lm + Ls) for fixed-length inputs and O(L²/g + Ls) autoregressive; KV-cache storage is O(L/g + s). Defaults g = 16, s = 1024; RoPE base frequency raised from 10,000 to 500,000; Triton kernel implementation; three training strategies (from scratch, full fine-tuning, partial fine-tuning of only W_Q, W_K, W_V); 1,000 steps, micro-batch 1, grad-accum 8 on A800 GPUs.

### Results
- LongBench-E avg score: LLaMA2-7B-32K: CCA 21.86 vs vanilla 22.11, MInference 21.14, LM-Infinite 18.76, StreamingLLM 14.95; first-token latency 2.59 s (3.5× vs 9.15 s), memory 19.12 GB (46%↓). LLaMA2-7B-80K: CCA 22.24 vs vanilla 22.42, MInference 22.08; FTL 6.42 s (5.7×), memory 33.86 GB (44%↓).
- Newer models (32K contexts): LLaMA3.1-8B-128K: CCA 37.81 vs vanilla 37.93, MInference 37.74; 3.1× FTL, 49%↓ memory. Qwen2.5-7B-128K: CCA 38.08 vs vanilla 38.38, MInference 36.72; 3.9× FTL, 45%↓ memory.
- Multi-doc EM (4K–128K): CCA avg 34.4 vs vanilla 36.0, MInference 34.3; CCA wins at short (4K: 39.3 vs MInference 39.0) and very long lengths (64K: 35.3 vs vanilla 34.6; 128K: 32.0 vs 30.3).
- Efficiency at 128K: 7.9× prefill speedup vs full attention (15.89 s vs 124.85 s); KV cache 4.5 GB vs 64 GB; unlike MInference, it accelerates both prefill and decoding.
- Supplementary: RULER avg 62.56 vs vanilla 63.71 (MInference 61.83); MMLU CCA consistently above full attention (e.g., 13B-16K: 48.11 vs 27.17); vs LongLoRA: 21.86 vs 21.58 with 3.5× FTL and 46% memory reduction (LongLoRA defaults to full attention at inference). Ablations: weighted pooling PPL 2.85 vs mean/max 2.99; PPL rises with g (2.75 at g=2 → 2.93 at g=64) and falls with s (2.98 at s=256 → 2.73 at s=4096); partial FT 21.96 vs full FT 22.24 avg. Inference flexibility: g 16→2 and s 4096→1024 raises LongBench-E from 20.54 to 22.69 at 2.80→3.89 s latency.

### Limitations
- Slightly below vanilla full attention on RULER average (62.56 vs 63.71) and on some LongBench-E categories (e.g., summarization/few-shot for 80K), since global information is compressed to core tokens.
- Global branch is coarse-grained; performance depends on the quality of group-wise weighted pooling, and very large g can over-compress (PPL degrades from 2.75 to 2.93 as g goes 2→64).
- Requires fine-tuning (at least partial, of W_Q/W_K/W_V) to adapt pretrained LLMs; inference-time (g, s) adjustments trade latency vs accuracy.
- No explicit limitations section in the paper.

### Future Work
Not explicitly stated. Implied: deployment under varying user traffic via runtime (g, s) adjustment; extending the plug-and-play module to more LLM families and longer contexts; refining the pooling/compression mechanism to close the remaining gap to full attention.

## 16. Native Sparse Attention: Hardware-Aligned and Natively Trainable Sparse Attention
**File:** `2502.11089v2.pdf`
**Authors:** Jingyang Yuan, Huazuo Gao, Damai Dai, Junyu Luo, Liang Zhao, Zhengyan Zhang, Zhenda Xie, Y.X. Wei, Lean Wang, Zhiping Xiao, Yuqing Wang, Chong Ruan, Ming Zhang, Wenfeng Liang, Wangding Zeng (DeepSeek-AI; Peking University; University of Washington)
**Venue/Year:** arXiv preprint (cs.CL, 2502.11089v2, 27 Feb 2025), DeepSeek-AI

### Abstract
Long-context modeling is bottlenecked by attention, which accounts for an estimated 70–80% of decoding latency at 64k contexts. Existing sparse-attention methods often fail to convert theoretical FLOP savings into real speedups (phase-restricted sparsity, incompatibility with GQA/MQA) and mostly lack training-time support. The paper presents NSA, a Natively Trainable Sparse Attention mechanism with a dynamic hierarchical strategy combining coarse-grained token compression, fine-grained token selection, and sliding-window attention, plus hardware-aligned Triton kernels. NSA enables end-to-end training and delivers speedups in decoding, forward, and backward passes; a 27B model pretrained with NSA maintains or exceeds Full Attention on general, long-context, and instruction-based reasoning evaluations.

### Dataset(s) Used
- **Pretraining:** 270B tokens of real-world 8k-length texts (corpus not named), then continued training/SFT on 32k-length texts with YaRN; CoT stage uses 10B tokens of 32k-length mathematical reasoning traces distilled from DeepSeek-R1.
- **Evaluation:** MMLU, MMLU-PRO, CMMLU, BBH, GSM8K, MATH, DROP, MBPP, HumanEval (general); LongBench subsets (MFQA-en/zh, Qasper, HPQ, 2Wiki, GovRpt, Dur, PassR-en/zh, LCC); Needle-in-a-Haystack (64k); AIME 24 (16 samples/question, temperature 0.7, top-p 0.95).

### Methodology
NSA replaces each query's keys/values with a compact, query-dependent set built from three branches, fused with learned gates g_c (MLP + sigmoid): (1) **Compression:** sequential blocks of keys/values (block l=32, stride d=16) are mapped by a learnable MLP with intra-block position encoding into block-level representations for coarse global scanning; (2) **Selection:** keys/values are divided into continuous selection blocks (l′=64); block importance scores are derived for free from the compression-branch attention scores, aggregated across heads within a GQA group for consistent selection, and the top-n=16 blocks (including 1 initial and 2 local blocks) are attended at token granularity; (3) **Sliding window** (w=512) isolates local patterns to prevent shortcut learning; branches use independent K/V. Kernels are hardware-aligned: group-centric loading of all query heads in a GQA group, shared contiguous KV-block fetching into SRAM, and grid-level outer loops, yielding balanced arithmetic intensity. The architecture is natively trainable end-to-end (no non-differentiable selection or auxiliary losses). Backbone: 27B total/3B active params, 30 layers, hidden 2560, GQA (4 groups, 64 heads, d_q=d_k=192, d_v=128), DeepSeekMoE (72 routed + 2 shared experts, top-6).

### Results
- General benchmarks (27B, pretrained): NSA avg 0.456 vs Full Attention 0.443, better on 7/9 metrics (e.g., DROP +0.042, GSM8K +0.034, CMMLU +0.011, HumanEval +0.013); pretraining loss lower than Full Attention throughout.
- LongBench: NSA avg 0.469 vs Full Attention 0.437 (+0.032), Exact-Top 0.423, Quest 0.392, InfLLM 0.383, H2O 0.303 (all baselines at equal 2560-token budget); gains on multi-hop QA (HPQ +0.087, 2Wiki +0.051), code (LCC +0.069), and passage retrieval (PassR-en +0.075). Needle-in-a-haystack: perfect retrieval at all positions up to 64k.
- Reasoning (AIME 24 after SFT): NSA-R 0.121 vs Full Attention-R 0.046 with 8k generation limit; 0.146 vs 0.092 at 16k.
- Efficiency vs Triton FlashAttention-2: forward up to 9.0× and backward up to 6.0× at 64k (2.1×/1.1× at 8k; 3.8×/2.0× at 16k; 6.3×/3.4× at 32k); decoding: memory access per step reduced from 65,536 to 5,632 equivalent tokens at 64k → 11.6× decode speedup (4×/6.4×/9.1× at 8k/16k/32k).
- Ablations (3B model): auxiliary-loss learnable selection and heuristic parameter-free selection (Quest-style) both show inferior training loss vs NSA; alternative strategies (key clustering, cold-start) discussed as problematic.

### Limitations
- No dedicated limitations section; comparisons with sparse baselines are inference-only because the baselines do not support training, and the reasoning evaluation is limited to Full Attention for the same reason.
- Efficiency gains only materialize at long contexts — NSA "may not fully leverage its efficiency advantages on shorter sequences."
- Some LongBench subsets were excluded due to low scores across all models; reasoning training used distillation SFT rather than RL (deemed ineffective at this scale).
- Design relies on empirical blockwise-attention-pattern observations; the nature of the blockwise clustering phenomenon is not fully explained.
- Pretraining is 8k-length texts extended via YaRN to 32k, rather than native long-sequence pretraining throughout.

### Future Work
Not explicitly stated as a dedicated section. Implied (Section 6.2): further investigation of the exact nature of blockwise attention-score clustering to inform sparse-pattern design; extending native sparse training to more training paradigms (e.g., RL) and larger scales.

## 17. MoBA: Mixture of Block Attention for Long-Context LLMs
**File:** `2502.13189v1.pdf`
**Authors:** Enzhe Lu, Zhejun Jiang, Jingyuan Liu, Yulun Du, Tao Jiang, Chao Hong, Shaowei Liu, Weiran He, Enming Yuan, Yuzhi Wang, Zhiqi Huang, Huan Yuan, Suting Xu, Xinran Xu, Guokun Lai, Yanru Chen, Huabin Zheng, Junjie Yan, Jianlin Su, Yuxin Wu, Neo Y. Zhang, Zhilin Yang, Xinyu Zhou, Mingxing Zhang, Jiezhong Qiu (Moonshot AI; Tsinghua University; Zhejiang Lab/Zhejiang University)
**Venue/Year:** arXiv:2502.13189v1 [cs.LG], February 2025 (technical report); deployed in production for Kimi's long-context requests

### Abstract
The paper argues that extending the effective context length of LLMs is essential but blocked by the quadratic cost of full attention, and that existing remedies are unsatisfactory: static structures (sliding window, attention sink) are task-specific, dynamic token-selection methods (Quest, MInference, RetrievalAttention) only help inference and not training cost, and linear attention (Mamba, RWKV, RetNet) requires training from scratch with unproven complex-reasoning ability. Following a "less structure" principle, the authors propose Mixture of Block Attention (MoBA), which applies Mixture-of-Experts (MoE) ideas to the attention mechanism itself: the context is split into KV blocks and a gating network routes each query token to only its top-k most relevant blocks. MoBA keeps the full Transformer parameterization, so it can transition seamlessly between full and sparse attention during training and inference. It has been deployed to serve Kimi's long-context requests.

### Dataset(s) Used
- Scaling-law runs: 5 models (568M–2.1B params) trained on in-house corpora with 10.8B–36.9B tokens; validation loss and trailing LM loss at 8K/32K sequence lengths.
- Continual pre-training: Llama 3.1 8B Base extended from 128K to 1M context (position interpolation; 100B tokens with MoBA active, block size 4096, top-12).
- Downstream benchmarks: AGIEval, BBH, CEval, GSM8K, HellaSWAG, Loogle, Competition Math, MBPP (incl. Sanitized), MMLU, MMLU Pro, OpenAI HumanEval, SimpleQA, TriviaQA, LongBench@32K, RULER@128K, and Needle-in-a-Haystack up to 1M tokens.

### Methodology
MoBA partitions the context into n blocks of size B = N/n. A gate computes an affinity score s_i = ⟨q, mean_pool(K[I_i])⟩ (inner product between the query and the mean-pooled keys of block i) and applies top-k selection. Causality is preserved by two rules: queries can never be routed to future blocks (s_i = −∞), and each query is always routed to its "current" block, where a causal mask is applied (analogous to a shared expert in MoE). This makes sliding-window attention and attention sink special cases of MoBA. An efficient implementation combines FlashAttention (varlen kernels) with MoE-style dispatch: split KV into blocks, compute gate scores with a causal mask, reorganize queries by assigned block, compute current-block attention (causal) and historical-block attention (non-causal) separately, and merge with online softmax. Two flexible recipes are introduced: (1) MoBA/full hybrid training — train ~90% of tokens with MoBA, then switch to full attention for the final 10%, with no observed loss spikes; (2) layer-wise hybrid — keep the last few layers as full attention (e.g., 3 of 32) because pure MoBA underperforms during SFT, where prompt-token loss masking creates a sparse-gradient problem.

### Results
- Scaling laws: at 8K (block 512, top-3, sparsity 81.25%), MoBA validation loss tracks full attention within 1e-3 (fitted C^-0.063 exponent for both: 2.625×C^-0.063 vs 2.622×C^-0.063). Trailing-loss scaling at 32K (sparsity 95.31%) shows MoBA slightly worse but with a narrowing gap (1.546×C^-0.108 vs 1.464×C^-0.097).
- Fine-grained segmentation ablation (1.5B, 32K, 75% sparsity): coarsest routing (2/8 blocks) is ~1e-2 worse than finer settings (up to 32/128).
- Hybrid training: MoBA/full two-stage recipe matches full attention's position-wise LM loss; layer-wise hybrid significantly reduces SFT loss.
- Llama-8B-1M-MoBA vs Llama-8B-1M-Full: near-parity on all 16 benchmarks — e.g., RULER@128K 0.7818 vs 0.7849 (MoBA at 62.5% sparsity there), GSM8K 0.7278 vs 0.7142, CEval 0.6273 vs 0.6165, MBPP Sanitized 0.6926 vs 0.6615, MMLU 0.4903 vs 0.4904; NIAH is satisfactory up to 1M tokens.
- Efficiency (attention layer only): up to 6.5× speedup vs FlashAttention at 1M-token prefill; 16× at 10M tokens under fixed 95.31% sparsity, demonstrating sub-quadratic scaling.

### Limitations
- Pure MoBA is suboptimal for SFT (sparse gradients from loss-masked prompts), requiring the layer-wise full-attention hybrid fix.
- MoBA-only training yields higher trailing-token loss than full attention at very long contexts (gap narrowing but nonzero).
- In the reported benchmark evaluations, MoBA is used for prefill only; generation still switches back to full attention.
- The gate is a non-learned mean-pool inner product; no learned/auxiliary-loss routing is explored.
- No explicit limitations section; long-context claims rely on loss metrics and needle-style retrieval rather than complex multi-hop reasoning suites.

### Future Work
Stated in the conclusion: further optimizations of the block-selection strategy, application to other modalities, and studying MoBA's potential for improving generalization in complex reasoning tasks. Implied: learned gating mechanisms and decode-stage (KV-cache-level) sparsity, since evaluation used full attention at generation time.

---

## 18. Training-free Context-adaptive Attention for Efficient Long Context Modeling
**File:** `2512.09238v2.pdf`
**Authors:** Zeng You, Yaofo Chen, Shuhai Zhang, Zhijie Qiu, Tingyu Wu, Yingjian Li, Yaowei Wang, Mingkui Tan (South China University of Technology; Pengcheng Laboratory; Harbin Institute of Technology, Shenzhen)
**Venue/Year:** arXiv:2512.09238v2 [cs.CL], January 2026 (IEEE journal-style manuscript)

### Abstract
The paper proposes TCA-Attention, a training-free sparse attention mechanism that selectively attends to only informative tokens for long-context LLM inference. It consists of two lightweight phases: (i) an offline calibration phase that determines head-specific sparsity budgets via a single forward pass, and (ii) an online token-selection phase that adaptively retains core context tokens using a lightweight redundancy metric. Unlike prior work that uses fixed patterns, covers only prefill or only decoding, or requires retraining (e.g., DuoAttention, Lserve), TCA-Attention unifies prefill acceleration, decoding acceleration, and KV-cache reduction with no parameter updates or architectural changes. Theoretical analysis proves the approximation error is bounded by the omitted attention mass. Experiments report a 2.8× speedup and 61% KV-cache reduction at 128K context while remaining comparable to full attention.

### Dataset(s) Used
- LongBench-E (14 long-context tasks: Single/Multi-Doc QA, Summarization, Few-shot, Synthetic, Code) at 64K context.
- RULER (synthetic Needle-in-a-Haystack-style) at 4K–128K.
- Short-context: MMLU, GSM8K, HumanEval.
- Reasoning: OlympiadBench (Math, Physics). Multi-turn dialogue: MT-Bench-101.
- Calibration datasets (ablated): SlimPajama (web text), GovReport (governmental docs), McEval (code).
- Models: LLaMA-3.1-8B-Instruct and Qwen2.5-7B-Instruct on 8×A800 GPUs (latency on one A800 vs a FlashAttention-2 baseline).

### Methodology
TCA-Attention operates per attention head with a fused global+local subset. Offline phase: the sequence is split into blocks of size b=128; log-Gaussian sampling generates M=14 candidate sparsity configurations p (proportions of blocks assigned per-block token budgets 1,2,4,…,128), sweeping µ from log2(1) to log2(128); each candidate is simulated on calibration data, its aggregated retained attention score a_i computed (Eq. 4), and the sparsest configuration with a_i ≥ τ=0.9 is kept — a one-time, model-specific, task-agnostic step. Online phase: token importance is scored by s = softmax(Q_last K^T/√d_h) using only the last token's query (O(L) vs O(kL) in MInference/FlexPrefill); per-block redundancy h_j combines total attention mass with a Herfindahl-Hirschman-type concentration term (Eq. 6, weight α); blocks are sorted by h_j and token budgets t_i are assigned by rank via the head's configuration mapping (Eq. 7), keeping the top-t_i tokens per block as the global subset; the most recent w=4096 tokens form a non-overlapping local subset; attention is computed on the concatenation (Eq. 2). During decoding, each new block of size b is scored by the last query and only the top-t tokens (t = average budget of the head's configuration) are retained. Theorem 1 bounds the error: |Att − Att'|_1 ≤ 2γ_i·|V|_∞, where γ_i is the softmax mass on omitted tokens, controlled by τ (γ_i ≤ 1−τ). Implemented in Triton for head-parallelism.

### Results
- LongBench-E @64K: LLaMA3.1-8B average 53.51 vs full attention 53.19, FlexPrefill 53.23, MInference 53.06, XAttention 50.91; latency 120.96 ms vs 316.14 ms (2.6×). Qwen2.5-7B: 51.51 vs 51.16 (full); latency 105.93 ms vs 268.55 ms (2.5×).
- RULER @128K: LLaMA3.1-8B average 88.72 — best among all methods (XAttention 88.44, FlexPrefill 87.72, full 87.52) — at 453.22 ms vs 1282.05 ms (2.8×). Qwen: 82.49 average, 396.72 ms vs 1101.01 ms.
- Short-context: MMLU 69.21/74.26, GSM8K 84.23/80.44, HumanEval 67.46/81.10 (LLaMA/Qwen) — competitive with or better than baselines, showing no capability loss.
- OlympiadBench: best average on both models (12.15 LLaMA, 31.27 Qwen; best Physics score 10.59 on LLaMA). MT-Bench-101 (Qwen): 8.97 vs 8.90 full attention.
- Unified prefill+decode comparison (LongBench-E): TCA 52.44 avg vs MInference+SnapKV 51.72, FlexPrefill+CAKE 52.23, DuoAttention 52.14.
- Efficiency: 2.8× prefill speedup, 2.1× faster decoding (ITL), and KV cache reduced 61% (3.12 GB vs 8.00 GB) at 128K on LLaMA3.1-8B.
- Ablations: block 128, window 4096, τ=0.9, α=0.5 all optimal; performance robust across α∈[0.1,0.9] (≤0.38 drop); calibration stable across datasets (51.54–51.56) and even with a single calibration sequence (variation ≤0.04); selection overhead is <40% of latency (attention itself 59.64%).

### Limitations
- Sparsity is input-adaptive but quality degrades for globally-dependent tasks (Multi-Doc QA, Code) under aggressive compression (τ=0.3, 84.69% compression), so τ must be raised per task type.
- Requires a one-time offline calibration forward pass per model.
- The Qwen full-attention baseline still scores higher at RULER-128K (52.92 vs 52.31), i.e., parity, not superiority, at extreme lengths on that model.
- Batched decoding uses a conservative dense-kernel policy rather than a fully compacted sparse decode kernel.
- No explicit limitations section in the paper.

### Future Work
Not explicitly stated. Implied: a specialized sparse decoding/serving kernel (compacting active rows as in prefill), tighter kernel optimization beyond the Triton implementation, and task-aware threshold selection, since the authors note the conservative decode policy and per-task τ guidance as open engineering points.

---

## 19. LoGo: Token-Level Dynamic Local-Global Attention
**File:** `2608.29539v1.pdf`
**Authors:** Yuqi Pan, Zheng Li, Bohao Tang, Zhen Qin, Guoqi Li (Institute of Automation, Chinese Academy of Sciences; ByteDance Seed)
**Venue/Year:** arXiv:2608.29539v1 [cs.CL], August 2026 (preprint, dated September 1, 2026)

### Abstract
The paper observes that standard Transformers allocate the same attention budget to every token and that existing local-global hybrids assign span statically across layers or heads, wasting global computation on locally predictable tokens. LoGo (Looking far, Glancing only) is a token-level dynamic local-global attention mechanism that treats attention span as a direct proxy for attention budget: every token receives cheap local attention over a window, while a learned gate activates full-context global attention only for tokens that need long-range information. An adaptive threshold maintains a target global activation ratio without auxiliary losses, and a progressive masking schedule stabilizes training before sparse routing takes effect. Query-sparse Triton kernels convert the reduced computation into real speedups. Experiments show LoGo preserves Transformer scaling behavior, beats full-attention and matched-budget static hybrids (with clear gains on long-range retrieval), and learns interpretable span-allocation patterns.

### Dataset(s) Used
- Pre-training: in-house corpus (similar to ByteDance Seed-OSS). Scaling runs from 200M to 3.3B parameters at 20 tokens-per-parameter (8192 max length); controlled 1.5B runs: 100B tokens at 8K context, then two context-extension stages to 32K and 128K (10B tokens each).
- Evaluation: training loss; perplexity on WikiText and Lambada; zero-shot commonsense reasoning average over Lambada, PIQA, HellaSwag, WinoGrande, ARC-Easy, ARC-Challenge; short-context recall on FDA, SWDE, SQuAD, TriviaQA, Natural Questions, DROP; long-range recall on needle-style RULER (3 single-needle + 5 multi-needle subtasks) at 8K–64K input lengths. All via lm-evaluation-harness.

### Methodology
Each LoGo layer couples a local branch (sliding window w=128) and a global branch (full causal context) sharing the main attention projections; the global branch is decoupled by a lightweight per-head transformation (linear projection by default, scale-and-offset as ablation), adding ~1% parameters at 1.5B and initialized as identity. A token-level gate p_t = sigmoid(x_t·w_g) predicts global-span preference; a layer-specific adaptive threshold b_th converts it to a binary decision z_t = 1[p_t > b_th] shared across heads. The threshold is updated each batch by b_th ← b_th + γ·sign(F − ρ), where F is the realized global ratio and ρ the target (ρ=0.5, γ=5e-4) — an auxiliary-loss-free budget controller in the spirit of DeepSeek's load-balancing. Selected tokens' outputs are ContextNorm-normalized (head-wise RMSNorm) and fused as (1−p)·local + p·global; unselected tokens reduce exactly to local output. Progressive masking (P-mask) initializes the threshold at −2.0 so all tokens start global, letting the gate learn densely for ~20% of training before sparse routing ramps in. Global attention is computed with a query-sparse Triton kernel (built on FLA): selected queries are compacted with their real positions, KV stays dense, causality uses original positions, and the backward pass mirrors the row-sparse structure. Decoding skips the global call when a token routes local (batched decoding conservatively uses dense kernels unless the microbatch is all-local). Total attention cost is O(T·w·H·d_h + ρT²·H·d_h); the KV cache remains dense O(T).

### Results
- Scaling (ρ=0.5): LoGo matches or beats full-attention Transformers at all sizes, e.g., 3.3B: train loss 1.996 vs 2.000, WikiText PPL 14.785 vs 14.911, Lambada PPL 8.009 vs 8.216, CSR-avg 58.26 vs 58.11; 200M: loss 2.795 vs 2.799, Lambada 89.683 vs 92.093.
- 1.5B matched-budget comparison (budget 0.5): LoGo loss 2.112 and Lambada PPL 7.50 vs Transformer 2.119/8.36, inter-layer-H 2.121/8.43, intra-layer-H 2.122/8.48; CSR-avg 56.30 (best). After 32K extension the ranking holds (loss 1.417, best).
- Short-context recall (32K checkpoints): LoGo avg 57.65 vs full 57.52, intra-layer 57.83, inter-layer 56.47 — competitive.
- Long-range recall (RULER): 32K-CT average 83.0 vs 78.9 (full), 80.2 (inter-layer), 75.8 (intra-layer); 128K-CT average 65.4 vs 58.1 / 58.5 / 47.6 — the largest gains at long lengths (e.g., 64k-input multi-needle MK-NIAH-2 68.2 vs 41.0 full attention).
- Efficiency: at budget 0.5, the query-sparse kernel reaches 1.99× forward+backward speedup at 64K vs dense Triton FlashAttention, scaling near-proportionally with sparsity; it is faster than dense CUDA FlashAttention only at high sparsity.
- Ablations: shared branch parameters hurt (recall 69.92 vs 73.74), full decoupling (+20% params) improves PPL but not recall; removing ContextNorm prevents convergence; additive fusion, auxiliary-loss budget control, and no P-mask all degrade recall; LoGo beats matched inter-layer hybrids across ratios 0.25/0.5/0.75 (RULER-32k +5.5 to +7.1). Replacing an inter-layer hybrid's global layers with LoGo improves avg recall to 65.6/66.9 vs 65.1 while cutting compute.
- Analysis: realized global ratio tracks the 0.5 target; allocation is domain- and token-dependent, with interpretable patterns (sequence beginnings local, sentence starts global, fixed phrases turn local, long-range repeats strongly global, context switches drop global usage).

### Limitations
- The KV cache stays dense and O(T), so LoGo alone gives no memory savings (only compute savings); memory benefits require combining with static memory-saving hybrids.
- Batched decoding still launches dense global kernels unless the microbatch is entirely local; the specialized compacting decode kernel is deferred.
- Routing is shared across all heads in a layer, limiting per-head specialization.
- The Triton kernel is slower than an optimized CUDA dense FlashAttention except at high sparsity.
- Evaluation caps at 3.3B parameters and pretraining-style tasks; no SFT/instruction-tuned evaluation is reported. No explicit limitations section.

### Future Work
Not explicitly stated as a dedicated section. Implied by the text: a specialized serving kernel that compacts active decode rows (as done for prefill), a CUDA implementation of the query-sparse global kernel, and further combination with memory-saving static hybrids.

---

## 20. A Survey on Transformer-Based Long-Range Dependency Modeling in Intelligent Document Understanding
**File:** `3844505.pdf`
**Authors:** Xumu Jiang (UNSW, Sydney), Yu Zhang (UNSW Canberra at ADFA), Alireza Abbasi (UNSW, Sydney)
**Venue/Year:** ACM Computing Surveys (ACM Comput. Surv.), Vol. 58, No. 16, Article 416, December 2026, 38 pages. DOI: 10.1145/3844505

### Abstract
This survey reviews Transformer-based models for handling long-range dependencies (LRD) in Intelligent Document Understanding (IDU) — tasks such as layout analysis, key information extraction, document VQA, and document classification, where relevant evidence is spread across sections, pages, and multimodal elements. Starting from over 200 candidate works (2018–early 2026), the authors select 67 representative models and organize them into a taxonomy of three families: memory-focused approaches (recurrent and explicit memory), attention-focused approaches (hybrid sparse, relevance-based sparse, and hierarchical attention), and augmentation-focused approaches (long-sequence handling, contextual window expansion, cross-modal integration). The survey also catalogs input modalities and benchmark datasets, maps the application landscape (generation, text classification, information extraction, multimodal document understanding, sequence modeling), and discusses practical deployment challenges. Its central thesis is that sequence-centric LRD mechanisms conflict with the spatial-structural nature of documents, and it outlines future directions toward structure-aware, multimodal, and cross-domain LRD modeling.

### Dataset(s) Used
As a survey, no experiments of its own were run; it catalogues benchmarks used by the reviewed models, including (with reported reference metrics): WikiText-103 (Transformer-XL PPL 18.3, Compressive Transformer 17.1, ERNIE-Doc 16.8), PG-19 (Routing Transformer PPL 33.2; CoCA 13.98; Megabyte BPB 36.4), ArXiv Documents (LongT5 R-1 48.35, LongMem PPL 10.05), HotpotQA (BigBird F1 67.8, Longformer F1 73.2), Natural Questions (ETC F1 78.2), Long Range Arena (Diffuser 57.31, FSA-Transformer 67.10, Luna 61.95), DocVQA (LayoutLMv2 ANLS 83.48, TILT 87.05, InternVL3 95.4, Qwen2.5-VL 96.4), plus GovReport, BookSum, PubMed, BigPatent, TriviaQA, SQuAD, NarrativeQA, FUNSD, MMLongBench-Doc, JDocQA, OmniMedVQA, and Chinese datasets (DuReader, CMRC, DRCD, C3, IFLYTEK, CAIL-Long).

### Methodology
The survey follows a systematic review process: searches across Google Scholar, arXiv, ACL Anthology, and Scopus yielded 200+ candidates (2018–early 2026), screened by venue quality (ACL, EMNLP, AAAI, NeurIPS, ICLR, ICML, KDD, CIKM), conceptual novelty, and IDU-LRD relevance, resulting in 67 models. The taxonomy distinguishes: (1) memory-focused — recurrent memory (Transformer-XL's segment recurrence, Compressive Transformer's secondary memory, ERNIE-Doc's retrospective reading, RMT/Beyond Attention/Cached Transformers) and explicit memory with module+attention+retriever (Product Key Memory, Memory/Global Memory Transformer, Memorizing Transformers with kNN attention, ReadTwice, LongMem); (2) attention-focused — hybrid sparse patterns (BigBird, Longformer, ETC, Star-Transformer, LongT5's TGA, LSG, Diffuser's multi-hop diffusion), relevance-based sparse selection (Explicit Sparse Transformer top-k, Routing Transformer clustering, Key Phrase Aware, FSA-Transformer FFT-predicted sparsity, CoLT5 light/heavy routing), and hierarchical attention (BP-Transformer, SMITH/Beyond 512 Tokens, Hi-Transformer, ERNIE-Sparse, multimodal HMP-Transformer); (3) augmentation-focused — long-sequence handling (Perceiver AR, Megabyte, Unlimiformer, FlashAttention, LTP, Transkimmer, Raptor-T, SimCAS), context-window expansion (Adaptive Attention Span, LAS, Luna, Random-Access Infinite Context, CoCA, HEGEL hypergraphs, EP-Transformer), and cross-modal integration subdivided by visual representation style (region-based LayoutLM/TILT, grid-based LayoutLMv2/DocFormer, patch-based LayoutLMv3/UDOP/Donut, token/prompt-based DocLLM/SAIL, query-based G2LFormer) plus multimodal LLMs (Qwen2.5-VL, InternVL3, mPLUG-DocOwl2, HEAR, DocAgent, MMedAgent-RL, PatentLMM, CLIP4Geo). Each family's synthesis identifies persistent issues, and comparison tables report each model's dataset, metric, parameters, complexity, and scalability bottleneck (e.g., BigBird O(N), Longformer O(N(K+M)), ETC O(N²g+N·Ng)).

### Results
Being a survey, the "results" are qualitative syntheses rather than new experiments. Key reported findings: memory-focused methods suffer recency-biased limited memory persistence, token-based representation bottlenecks, retrieval noise/staleness, and loss of 2D spatial fidelity when layout is abstracted into linear token streams. Attention-focused methods are limited by pre-defined sparsity patterns that miss cross-block/multi-hop dependencies, sensitivity of relevance estimation (choice of k, cluster quality), and information bottlenecks in hierarchical pooling; e.g., the comparison table notes BigBird HotpotQA F1 67.8 vs Longformer 73.2, and Long Range Arena averages from 57.31 (Diffuser) to 67.10 (FSA-Transformer). Augmentation-focused methods trade compression for information loss (Perceiver AR, Luna, Megabyte), fragment dependencies across chunks/retrieval (SimCAS, Unlimiformer, Random-Access), dilute long-distance signals via decay biases (LAS, Luna), and treat layout as auxiliary context rather than a structural constraint (LayoutLM family, multimodal LLMs); DocVQA ANLS climbs from LayoutLM's era (TILT 87.05) to giant multimodal LLMs (Qwen2.5-VL 96.4), yet geometric consistency and cross-page reasoning remain weak. Deployment challenges are systematized into six: memory overhead, inference throughput, document length coverage, pipeline integration overhead, modality coupling complexity, and training–deployment gap.

### Limitations
- Coverage is restricted to 67 manually selected representative models out of 200+ candidates; exhaustiveness is explicitly not claimed.
- Metrics in the comparison tables come from different original papers with different settings and "are not strictly comparable" (the authors state this twice).
- Scope is Transformer-based methods; purely linear/state-space architectures appear only tangentially (e.g., as hybrid components), so the linear-attention literature is not separately surveyed.
- Some table entries are incomplete ("-" for unreported params/complexity).
- The survey focuses on the IDU angle; general long-text NLP surveys (e.g., Dong et al.) are treated as complementary rather than integrated.

### Future Work
Explicitly stated as five research directions: (1) enhancing memory efficiency and structure — structure-aware memory organization, flexible allocation, and learned retrieval that respect document structure rather than recency-biased caches; (2) optimizing attention mechanisms — adaptive, structure-aware sparsity that adjusts to document organization instead of fixed token sequences; (3) advancing long-sequence processing — unified architectures preserving dependency fidelity without fragmenting context via chunking/retrieval; (4) addressing input diversity and multimodal integration — unified representations enforcing layout/spatial signals as explicit structural constraints across pages; (5) unlocking multimodal and domain-specific applications — generalizable structural priors for cross-domain, multi-page, dynamic document formats (e.g., legal, medical, geospatial, patents).

## 21. MOGA: Multi-Objective Genetic Algorithms
**File:** `MOGA_multi_objective_genetic_algorithms.pdf`
**Authors:** Tadahiko Murata, Hisao Ishibuchi (Department of Industrial Engineering, University of Osaka Prefecture, Japan)
**Venue/Year:** Proc. of 1995 IEEE International Conference on Evolutionary Computation (ICEC), Perth, Australia, pp. 289–294, November 1995

### Abstract
The paper proposes MOGA, a genetic-algorithm framework for searching for Pareto-optimal (non-dominated) solutions of multi-objective optimization problems. Unlike single-objective GAs, which combine objectives into a fixed scalar fitness and therefore search along one fixed direction, MOGA's selection procedure combines the objectives via a weighted sum whose weights are randomly re-specified at every selection event, so the search direction varies continuously. In addition, an elite-preserve strategy keeps a tentative set of Pareto-optimal solutions and transfers a number of individuals randomly chosen from that set into each new generation, preserving diversity. The authors show on several test problems that MOGA finds better-distributed, less-dominated solutions than Schaffer's VEGA and Horn et al.'s Niched Pareto GA.

### Dataset(s) Used
No real-world ML benchmarks; the evaluation uses small synthetic problems plus one classic dataset:
- **Unitation-vs-pairs test problem** (12-bit strings; two objectives to maximize: number of 1's and number of complementary adjacent bit pairs 01/10).
- **Flowshop scheduling problem** — synthetic, 20 jobs × 10 machines with processing times drawn as random integers in [1, 99].
- **Fuzzy rule selection problem** on the **iris data** (150 patterns, 3 classes, 4 attributes; 6 antecedent fuzzy sets ⇒ 6⁴ = 1,296 candidate rules).
- **Concave Pareto-front test problem** — synthetic, two objectives f₁(x)=2√x₁ and f₂(x)=x₁(1−x₂)+5 over 1≤x₁≤4, 1≤x₂≤2.

### Methodology
MOGA sparsifies nothing in a neural sense; it is an optimizer. Fitness is f(x)=Σᵢ wᵢfᵢ(x), with random weights wᵢ = randomᵢ()/Σⱼ randomⱼ() ∈ [0,1] drawn anew for each pair selected for crossover. Selection probability is proportional to (f(x) − f_min(Ψ)) within the population. The algorithm proceeds in 8 steps: (0) initialize a population of N_pop strings; (1) evaluate objectives and update the tentative Pareto set; (2) select N_pop/2 pairs; (3) crossover; (4) mutation; (5) elitist strategy — remove N_elite strings from the offspring and replace them with N_elite strings randomly drawn from the tentative Pareto set; (6) termination test; (7) present the final Pareto set to the decision maker, who picks a preferred solution.

### Results
- **Unitation/pairs** (pop 100, one-point crossover 0.9, 100 generations): MOGA found **all** Pareto-optimal solutions; VEGA missed two, (4,10) and (6,9), concentrating 38 and 21 individuals at the extremes (0,12) and (11,6); the Niched Pareto GA missed (11,6).
- **Flowshop scheduling** (N_pop=10, P_c=1.0, P_m=1.0, 50,000 evaluated solutions): many VEGA solutions in makespan–tardiness space were dominated by MOGA solutions.
- **Fuzzy rule selection on iris** (uniform crossover 1.0; biased mutation P_m(1→−1)=0.1, P_m(−1→1)=0.001): MOGA solutions dominated many VEGA solutions in accuracy-vs-rule-count space.
- **Concave Pareto front** (N_pop=100, two-point crossover 0.9, P_m=0.01, N_elite=5, 20 generations): MOGA found many solutions along the concave front, whereas a single-objective GA with 15 fixed weight ratios (w₁:w₂ from 100:1 to 1:100) found only two Pareto solutions, (2,4) and (4,1).

### Limitations
Not explicitly stated. Evident from the paper:
- Only small two-objective problems (≤20 jobs, ≤1,296 candidate rules); no scaling analysis to many objectives.
- Results are presented graphically, without statistical replication or variance reporting.
- Elitism is implemented by random sampling from the tentative Pareto set, with no analysis of its effect.
- No convergence or complexity analysis; performance depends on the choice of genetic operators per problem.

### Future Work
Not explicitly stated. Implied: applying MOGA to larger/real-world multi-objective problems, handling more than two objectives, and combining the GA with local search (the cited Ishibuchi et al. work on neighborhood search for fuzzy flowshop scheduling hints at this direction).

---

## 22. Big Bird: Transformers for Longer Sequences
**File:** `NeurIPS-2020-big-bird-transformers-for-longer-sequences-Paper.pdf`
**Authors:** Manzil Zaheer, Guru Guruganesh, Avinava Dubey, Joshua Ainslie, Chris Alberti, Santiago Ontanon, Philip Pham, Anirudh Ravula, Qifan Wang, Li Yang, Amr Ahmed (Google Research)
**Venue/Year:** NeurIPS 2020

### Abstract
BERT-style transformers are limited by the quadratic memory/computation cost of full self-attention, capping practical sequence length near 512 tokens. Big Bird is a sparse attention mechanism that reduces this quadratic dependency to linear while provably preserving the expressive power of full attention: it is a universal approximator of continuous sequence-to-sequence functions and, under an arbitrary-precision assumption, is Turing complete. The theory highlights the value of O(1) global tokens (such as CLS) that attend to the entire sequence. Big Bird handles sequences up to 8× longer than previously possible on similar hardware, substantially improves question answering and summarization, and introduces novel long-context applications to genomics (masked-LM pretraining on DNA, promoter-region and chromatin-profile prediction).

### Dataset(s) Used
- **Pretraining:** four standard datasets (listed in the paper's appendix), warm-started from the public RoBERTa checkpoint; sequence length 4096.
- **QA:** Natural Questions (long/short answer), HotpotQA-distractor (answer + supporting facts), TriviaQA-wiki (full and verified splits), WikiHop (MCQ).
- **Classification:** document classification (Arxiv, IMDb; patents/BIGPATENT-related) and GLUE tasks.
- **Summarization (encoder sparse, decoder full):** Arxiv, PubMed, BigPatent (long-document abstractive); shorter datasets in appendix.
- **Genomics:** human reference genome GRCh37 for DNA MLM pretraining (32K BPE vocab, ~8.78 bp/token); EPDnew-based promoter dataset (Oubounyt et al.); DeepSea chromatin-profile data (919 profiles — 690 TF, 125 DHS, 104 HM — from 2.4M non-coding variants).

### Methodology
Self-attention is viewed as a graph-sparsification problem over an adjacency matrix. Big Bird's attention graph combines three components: (1) r random keys per query (Erdős–Rényi-like expander property: short average path length, fast information mixing); (2) a w-width sliding window over neighbors (small-world locality/high clustering coefficient, motivated by linguistic locality); (3) g global tokens that attend to all tokens and are attended by all. Two variants: BIGBIRD-ITC promotes existing tokens to global status; BIGBIRD-ETC adds extra global tokens (e.g., CLS) as extra context storage. Theoretically, any sparse-attention graph containing a star graph centered on one global token is a universal approximator (Theorem 1, via a sparse shift operator and contextual mapping), and a sparse encoder–decoder can simulate any Turing machine. A complementary negative result (Sec. 3.4, Prop. 1) shows that finding the furthest vector in a sequence, solvable by full attention in O(1) layers, requires Ω̃(n^(1−o(1))) layers for any Õ(n)-edge sparse attention under the Orthogonal Vectors Conjecture.

### Results
- **Building-block ablation @512 (MLM / SQuAD / MNLI):** BERT-base 64.2 / 88.5 / 83.4; random-only 60.1 / 83.0 / 80.2; window-only 58.3 / 76.4 / 73.1; random+window 62.7 / 85.1 / 80.5 — global tokens are the missing ingredient.
- **QA (dev, base):** BIGBIRD-ETC HotpotQA Ans/Sup/Joint 75.5/87.1/67.8 (Longformer 74.3/84.4/64.4); NQ LA/SA 73.9/54.9; TriviaQA 78.7; WikiHop 75.9.
- **QA (test, large, leaderboard):** new SOTA for Natural Questions LA (77.8 vs 77.1), TriviaQA (84.5 full, 92.4 verified) and WikiHop (82.3 vs Longformer 81.9); HotpotQA 81.2/89.1/73.6 (3rd by F1, 2nd by EM).
- **Summarization (ROUGE):** BIGBIRD-Pegasus on Arxiv 46.63 R-1 / 19.02 R-2 / 41.77 R-L (vs Pegasus re-eval 43.85/16.83/39.17); PubMed 46.32/20.65/42.33; BigPatent 60.64/42.46/50.01 (vs 52.25/33.04/41.80). Base BIGBIRD-RoBERTa improves Arxiv SOTA by ~5 points (41.22 R-1 vs prior 34.81–42.70 range depending on method). Gains on Arxiv classification ~5 points; not significant for BigPatent classification or IMDb.
- **Genomics:** MLM bits-per-character 1.12 (BIGBIRD, 4096) vs 1.23 (BERT, 512) and 1.57 (SRILM); promoter-region F1 **99.9** vs DeePromoter 95.6 (~5-point jump); chromatin profiles AUC TF 96.1 / HM 88.7 / DHS 92.1 vs DeepSea 95.8 / 85.6 / 92.3 (biggest gain on long-range HM).
- **Efficiency:** linear attention with block-sparse implementation allows pretraining on 16 GB memory/chip with batch 32–64 and 8× longer sequences.

### Limitations
- Explicit negative result: some tasks (furthest-vector search) need polynomially more layers under any sparse attention with Õ(n) edges (OVC-based lower bound) — sparse attention is not a free lunch.
- Only the encoder is sparsified; the decoder retains full attention (justified by short median outputs, e.g., ~200 vs >3,000 input tokens).
- Extra regularization was needed to train Big Bird on the highly competitive QA datasets (fair-comparison setup).
- Random-attention edges are inefficient to delete on modern hardware, so they are retained rather than removed.
- Performance of sparse long-context models depends heavily on the global tokens.

### Future Work
Not explicitly stated. Implied: extending attention-based contextual models to other long-range structured domains (the genomics application is an explicit first step), and more energy-efficient sparse long-context systems (raised in the broader-impacts section).

---

## 23. Sparse is Enough in Scaling Transformers
**File:** `NeurIPS-2021-sparse-is-enough-in-scaling-transformers-Paper.pdf`
**Authors:** Sebastian Jaszczur (University of Warsaw), Aakanksha Chowdhery, Afroz Mohiuddin, Łukasz Kaiser (OpenAI), Wojciech Gajewski, Henryk Michalewski, Jonni Kanerva (Google Research)
**Venue/Year:** NeurIPS 2021

### Abstract
Large transformers are expensive to train and very slow at decoding. The authors study sparse variants of every layer of the Transformer — attention QKV layers, feedforward blocks, and the final loss layer — and propose Scaling Transformers, a family that scales efficiently and decodes unbatched far faster than dense models of equal size. Surprisingly, the sparse layers alone are enough to match the perplexity of the standard dense Transformer with the same parameter count. Combined with prior sparse attention (LSH attention from Reformer), reversible layers, and recurrence, they build Terraformer, which handles long sequences with limited memory and is competitive with the state of the art (BigBird-Pegasus) on long-text summarization without Pegasus-style pretraining.

### Dataset(s) Used
- **C4** — language-modeling pretraining and perplexity evaluation (T5-large-equivalent ~800M and scaled ~17B models).
- **GLUE** (validation) — RTE, MRPC, SST-2, QNLI, MNLI-m, QQP fine-tuning.
- **arXiv summarization** — scientific papers (input = full paper, output = abstract).
- **Synthetic algorithmic tasks** — long addition and decimal-digit copying (train ≤128 digits, evaluate on 256–300 digits for OOD generalization).

### Methodology
- **Sparse feedforward (dynamic sparsity):** the full weight matrix is trained, but during decoding only 1-in-N columns of W₁ and rows of W₂ are activated per token, selected per block by a learned controller. Controller = low-rank bottleneck (d_lowrank = d_model/N), trained with the Straight-Through Gumbel-Softmax estimator (temperature 0.1; 30% of forward passes use the softmax output instead of argmax for stability). ReLU is used (GeLU gave the same final loss per prior work).
- **Sparse QKV:** d_model is split into S modules of size M = d_model/S. A **multiplicative layer** (two weight matrices D, E; d_model²/S + d_model·S params) provably represents any permutation (Theorem 1), letting every attention head access any part of the embedding; it feeds a 2D convolution (F=3, S=16) over the (length, modules) axes for Q, K, V (shared multiplicative layer); the output dense layer is removed. Parameter count/computation scales as d^1.5 instead of d². To hold parameters constant, d_ff is raised from 4096 to 6144.
- **Sparse loss layer:** final vocab-projection dense layer replaced with a multiplicative layer (faster but may degrade perplexity).
- **Terraformer (long sequences):** Scaling Transformer + LSH attention (Reformer); the encoder–decoder attention is removed by concatenating encoder representations onto decoder tokens along the length axis, with two attention layers before the FFN; **reversible** encoder/decoder blocks (three swaps), storing the controller's discrete row-selection integers for correct backprop (recalculating them degrades results); **recurrence** via low-rank SRU (projection to 32 dims) inside the FFN.

### Results
- **Decoding speed (single token):** ~800M (T5-large-equivalent) dense 0.160s → +Sparse FF 0.093s → +Sparse FF+QKV **0.061s (2.62× total; 3.05× per block)**; 17B dense 3.690s → 0.183s (**20.0× total; 42.5× per block**). Terraformer 17B: dense 3.651s → Sparse FF 1.595s (2.29×) → FF+QKV 0.183s (19.98×) → FF+QKV+loss **0.097s (37.64×)**.
- **Perplexity (C4):** log-perplexity of the fully sparse model matches the dense baseline; Sparse FF N=64 ≈ baseline (0.093s), N=128 slightly degrades (0.089s). MoE-style sparsity: 0.11s but log-PPL 1.64, worse than both.
- **GLUE (validation):** dense baseline RTE 70.1, MRPC 83.6, SST-2 92.6, QNLI 88.6, MNLI-m 78.5, QQP 85.2; Scaling Transformer (Sparse FF+QKV) 68.4, 81.2, 91.6, 90.1, 82.9, 89.9; Terraformer 66.1, 84.6, 92.3, 88.3, 79.1, 85.5 — comparable within variance.
- **OOD synthetic:** Transformer copy 79.8% (0% full sequences), add 36.4% (0%); Terraformer copy 99.9% (93.9% full), add 86.9% (32.4%).
- **arXiv summarization (800M, C4-pretrained, greedy decoding, no Pegasus loss):** Terraformer R-1 **45.40**, R-2 **17.86**, R-LSum **41.21**, R-LSent 26.33 — beats DANCER-RUM (42.70/16.54/38.44), BIGBIRD-RoBERTa (41.22/16.43/36.96), Pegasus-Large-C4 (44.21/16.95/38.83) and DANCER-Pegasus (45.01/17.6/40.56); second only to BIGBIRD-Pegasus (46.63/19.02/41.77). Terraformer 800M decodes in 0.086s vs 0.061s for the Scaling Transformer.

### Limitations
Stated in the conclusion:
- Speedups apply to **inference only**, not training; the Gumbel-Softmax controller slows training.
- Experiments cover **unbatched decoding on CPUs**, not batched GPU inference.
- Sparse loss layer can degrade perplexity.
- Hyperparameters/layer sizes were borrowed from dense Transformers and are likely suboptimal for sparse models.

### Future Work
Stated: apply quantization to make Scaling Transformers faster; improve training speed using Switch-Transformer-style alternatives (Fedus et al.); a community challenge to tune a Scaling Transformer to match GPT-3 accuracy while running inference on a laptop, making large models more sustainable and accessible.

---

## 24. StreamingDialogue: Prolonged Dialogue Learning via Long Context Compression with Minimal Losses
**File:** `NeurIPS-2024-streamingdialogue-prolonged-dialogue-learning-via-long-context-compression-with-minimal-losses-Paper-Conference.pdf`
**Authors:** Jia-Nan Li, Quan Tu (equal contribution), Cunli Mao, Zhengtao Yu, Ji-Rong Wen, Rui Yan (Renmin University of China; Kunming University of Science and Technology)
**Venue/Year:** NeurIPS 2024

### Abstract
LLMs struggle with long-context dialogues because of quadratic attention cost and consistency loss as conversations grow. The authors observe that in dialogue text the End-of-Utterance (EoU) separator tokens ("</s>", "\n") aggregate disproportionate attention — even more than initial tokens — and call them "conversational attention sinks" (conv-attn sinks). StreamingDialogue compresses the whole dialogue history into these sinks with minimal losses: instead of caching all T utterances of average length L (dense attention caches TL tokens), it caches the first token, all conv-attn sinks, and the most recent two utterances (up to 1+T+2L tokens), reducing space complexity from O(TL) to O(T) and time from O(T²L²) to O(T²L). Two self-learning strategies — short-memory reconstruction (SMR) and long-memory reactivation (LMR) — teach the sinks to store and retrieve utterance content. The method outperforms sparse-attention and memory-augmented baselines on dialogue tasks, achieving a 4× speedup and 18× memory reduction versus dense attention with recomputation.

### Dataset(s) Used
- **PersonaChat** — single-session open-domain chit-chat; 122,499 train / 14,602 test utterances (avg. length ≈13.6/13.9 tokens).
- **Multi-Session Chat (MSC)** — long multi-session conversations; 165,443 train / 30,320 test utterances (train up to 4 sessions, test 5 sessions; avg. length ≈25.7/29.8 tokens); used for the main comparison, length studies (~25K-token concatenation), and human evaluation.
- **Topical-Chat** — knowledge-grounded conversations; 188,378 train / 11,760 test utterances.
- **MultiWOZ** — task-oriented dialogue; 113,552 train / 14,744 test utterances.
Only the dialogue portions are used in the main experiments; additional persona/grounding/bel-state knowledge is studied in appendix. SMR/LMR training sets: 6,857 SMR samples (s=28 utterances) and 8,000 LMR samples (l=24 query–response pairs).

### Methodology
Built on Llama-2-7B (fine-tuning only the attention layers). Three stages:
1. **SMR & LMR co-training.** SMR reorganizes data as <s>u₁u₁′…u_s u_s′: tokens of u_i may attend to <s> and earlier tokens of the utterance; the reconstruction u_i′ additionally attends only to the conv-attn sink of u_i, forcing the sink to absorb u_i's content (cross-entropy loss over the reconstruction). LMR organizes samples as <s>q₁r₁…q_l r_l q_x′ r_x′: given the query q_x′, the model must recall the response r_x′ while attending only to the first token, all conv-attn sinks, and itself; the response's sink attends only to its own utterance. Losses L_SMR and L_LMR jointly optimize sink aggregation and retrieval (1 epoch, lr 5e-5, ~2 h on 2×A100-40G).
2. **Supervised learning.** Fine-tuning on dialogue data under the StreamingDialogue attention mask A, where each token attends to (i) the first token (stability), (ii) all preceding conv-attn sinks (history), and (iii) tokens of the previous and current utterances (continuity) (2 epochs, ~1 h on 2×A100-40G).
3. **Inference.** Only the first token, conv-attn sinks, and the two most recent utterances are cached; baselines (dense, local/Longformer-style, BigBird, StreamingLLM, MemBART, HRED, VHRED) are fine-tuned under their own attention patterns.

### Results
- **Main results (Table 1):** On PersonaChat, PPL 8.71 (Dense 8.41, StreamingLLM 8.96, BigBird 9.00, MemBART 13.15); best BLEU-avg 13.63; ROUGE within 0.02% of dense; Distinct-2 37.23 vs StreamingLLM 32.64; USL-H 17.96 (best). On MSC, PPL 7.99 (Dense 7.58); BLEU-avg 19.33 vs StreamingLLM 16.76 and Dense 19.47; ROUGE-L 15.86 vs 14.21 (StreamingLLM) and 15.48 (Dense); R-1 17.18 exceeds Dense 16.93; Distinct-3 50.27; USL-H 90.48 (best). Dial-M: 2.10 (PC, second to Local 2.07) and 1.76 (MSC, StreamingLLM slightly better at 1.71).
- **Topical-Chat:** PPL 9.80, R-1 15.46, R-2 3.99, Dial-M 2.66 (best Dial-M; dense best PPL/R-1). **MultiWOZ:** best on all reported metrics (PPL 4.34, R-1 25.26, R-2 14.27, R-L 25.20, Dial-M 2.25). With HRED/VHRED on MSC (Table 6): Ours B-avg 19.33 vs VHRED 17.02, USL-H 90.48 vs 59.31. C-score consistency on PersonaChat: 2.70 (second to Dense 3.10; StreamingLLM −4.70).
- **Ablation (MSC):** full model PPL 7.99 / B-avg 19.33 / R-L 15.86 / D-3 50.27; without SMR: 8.21/17.32/10.25/46.15; without LMR: 8.40/18.25/15.24/48.57; base (neither): 8.21/17.32/10.25/46.15.
- **Human evaluation** (100 MSC episodes, 4 evaluators, Fleiss' κ 52.51%): wins vs StreamingLLM — Fluency 34%, Coherence 37%, Consistency 41%.
- **Non-training setting (MSC test):** consistently beats StreamingLLM, e.g., Llama-2-7B-Chat R-1 16.46 vs 15.90, R-L 15.00 vs 14.26; Llama-3-8B-Instruct R-1 17.11 vs 16.88; Mistral-7B B-avg 13.33 vs 12.75, R-L 12.58 vs 11.73.
- **Information preservation:** reconstruction from sinks only, on 6,000 MSC utterances: BLEU-avg 68.02, BLEU-1 89.19, ROUGE-1 76.79, ROUGE-L 72.94.
- **Efficiency (A100, 2,048-token input):** per-token latency 37 ms vs 121 ms for dense-with-recomputation (4×) and 0.9 GB vs 7.3 GB memory (18×; 6× vs plain dense); latency/memory comparable to StreamingLLM.
- **Length behavior:** perplexity stabilizes and BLEU improves with more utterances; stable over ~25K tokens / up to ~800 utterances; a case study shows recall of information 44 utterances back (StreamingLLM only 11).
- **Generality:** attention heads exhibiting the sink phenomenon (sink attention ≥3× normal tokens): Llama2 14.36%, GLM 16.32%, BERT 79.86%. An untrained Llama-2-7B-Chat attends only to EoU + last utterance and answers correctly 68% of the time across 10 prompt formats × 20 samples. Best hyperparameters: s ∈ {28, 32}, l ∈ {20, 24, 28}.

### Limitations
Stated (Appendix H and text):
- The SMR/LMR stages add training cost (~2 h on two A100-40G GPUs) to reduce inference cost.
- Selective caching of only the most informative conv-attn sinks remains unexplored and could further cut memory/latency.
- Use of dialogue structure is limited; more intricate dialogue features (e.g., roles, discourse) could be exploited via the sinks.
- Evaluation is restricted to dialogue; assessment on a wider range of structured texts is left open.
- Broader impact: efficient long-dialogue compression could enable long-term conversation monitoring, raising privacy/surveillance concerns.
- Complexity analysis assumes a fixed average utterance length l in the mask definition; performance depends on the EoU-sink phenomenon holding in the underlying model.

### Future Work
Stated: extend StreamingDialogue toward never-ending dialogue under a lifelong-learning setting; selective conv-attn-sink caching; richer exploitation of dialogue structure; evaluation across more structured-text types. Implied (Appendix E): investigating why BERT exhibits an even stronger conv-attn-sink tendency than causal LLMs.

## 25. PLG-ViT: Vision Transformer with Parallel Local and Global Self-Attention
**File:** `sensors-23-03447-v3.pdf`
**Authors:** Nikolas Ebert, Didier Stricker, Oliver Wasenmüller
**Venue/Year:** Sensors (MDPI), 2023; vol. 23, article 3447, doi 10.3390/s23073447

### Abstract
The paper proposes PLG-ViT (Parallel Local-Global Vision Transformer), a hierarchical general-purpose vision backbone that fuses local window self-attention with global self-attention computed **in parallel** inside every layer, claiming both short- and long-range spatial interactions can be represented efficiently without costly operations such as Swin's shifted windows. Channel splitting (each branch uses half the channels) keeps the attention linear in image resolution instead of quadratic like ViT/PVT. A lightweight patch-sampling module (max+average pooling) builds a fixed-size "global window," and a convolution-based feed-forward network (CCF-FFN) adds inductive bias. The authors claim state-of-the-art results versus similarly sized CNN and transformer backbones, reporting Top-1 accuracies of 83.4%, 84.0%, and 84.5% on ImageNet-1K with 27M, 52M, and 91M parameters, and validate generalization in autonomous-driving and medical domains.

### Dataset(s) Used
- **ImageNet-1K** — 1.28M train / 50K val images, 1000 classes (image classification).
- **COCO** — 118K train / 5K val, 80 classes (object detection with Faster R-CNN/RetinaNet; instance segmentation with Mask R-CNN).
- **ADE20K** — 20K train / 2K val, 150 classes (semantic segmentation with UPerNet).
- **BDD100K** — 70K train / 10K val, 10 classes (autonomous-driving detection).
- **AGAR** — ~5K train / 2K val, high-resolution images of 5 bacterial colony types (medical detection).

### Methodology
PLG-ViT is a 5-stage pyramid: a strided CNN stem (stride 4) produces overlapping patches, followed by 4 transformer stages with convolutional downsampling (modified Fused-MBConv with squeeze-and-excitation) between stages. The core **PLG-SA block** splits the input features along channels into two halves: the local half undergoes Swin-style non-overlapping window attention (window 7); the global half is reduced by adaptive max+average pooling (patch sampling) to a fixed global window (default 14×14), receives multihead self-attention there, and is restored by bilinear interpolation; the two branches are concatenated and fused by the **CCF-FFN** (1×1 pointwise conv expanding ×4 → 3×3 depthwise conv → FC), with pre-norm layer normalization and a trainable relative position bias. This design yields linear complexity in resolution (vs. quadratic for ViT/PVT) and removes the need for window shifting. Three variants (Tiny/Small/Base) use channel widths 64/96/128 and depths {3,4,16,4}, {3,3,16,3}, {3,3,16,3}.

### Results
- **ImageNet-1K Top-1:** Tiny 83.4% (27M, 4.3 GFLOPs), Small 84.0% (52M, 8.6), Base 84.5% (91M, 15.2) — +2.1/+0.7/+1.0 over Swin T/S/B, above ConvNeXt T/S/B (82.2/83.5/83.8), on par with GC ViT (83.4/84.0/84.4).
- **COCO, Mask R-CNN 3×:** APbox/APmask 48.2/42.9 (Tiny), 49.0/43.5 (Small), 49.5/43.8 (Base); beats Swin-T by +2.2/+1.3 APbox/APmask and GC ViT-T by +0.3 APbox; MPViT is higher on APmask but worse in FLOP-accuracy trade-off.
- **ADE20K (UPerNet, 160K iters):** mIoU 46.4/48.0/49.9 (T/S/B) vs. Swin 44.5/47.6/48.1 (+1.9/+0.4/+1.8); only MPViT-B slightly better (50.3).
- **Cross-domain detection (1×):** best or near-best AP on COCO (45.1 Faster R-CNN), BDD100K (33.7), AGAR (58.4) against ResNet50, ConvNeXt-T, Swin-T, PVTv2-b2.
- **Ablations:** removing PLG-SA costs −0.2 Top-1 with ~15% more compute; CCF-FFN adds +0.8 Top-1 and +2.5 APbox/+1.2 APmask; global window 14 is optimal (82.9/83.1/83.4/83.2 for sizes 7/10/14/18); max+avg pooling beats either alone; dropping relative position bias costs −0.6 APbox; channel splitting saves 34% params/56% FLOPs for only −0.3 Top-1.
- **Efficiency:** GFLOPs grow with image size at a rate similar to Swin/ResNet50 and far below ViT/PVT/Twins; throughput 352/213/160 FPS (T/S/B) on one RTX 3060.

### Limitations
- MPViT outperforms PLG-ViT on COCO instance-segmentation APmask and slightly on ADE20K single-scale mIoU (+0.4 for Base).
- Replacing global attention with a simple pyramid-pooling module (PPM) costs only −0.3 Top-1, so the global-attention module's benefit is modest for classification.
- Relative position bias contributes little to classification accuracy.
- Evaluations are limited to classification/detection/segmentation benchmarks; no comparison with more heavily pre-trained or larger-parameter models (explicitly excluded for fairness).
- Efficiency is discussed via FLOPs/throughput on consumer GPUs, but no latency measurements on high-resolution downstream tasks are reported.

### Future Work
Not explicitly stated. Implied: extending the backbone to more application domains (autonomous driving, medical imaging are already targeted as motivation), and further exploiting the low-complexity design for high-resolution inputs without high-end GPUs.

## 26. Local or global? A novel transformer for Chinese named entity recognition based on multi-view and Sliding attention
**File:** `ssrn-4255744.pdf`
**Authors:** Yuke Wang, Ling Lu, Wu Yang, Yinong Chen
**Venue/Year:** SSRN preprint (not peer reviewed), 2022; abstract 4255744

### Abstract
The paper argues that the traditional transformer's sinusoidal positional encoding captures only distance, whereas Chinese NER needs distance, direction, and both global and local character context. It proposes MVSA (Multi-View and Sliding Attention), which (1) uses relative positional encoding to inject direction information, (2) observes the sequence from three global perspectives — past (left-to-right), future (right-to-left), and whole (full-text) — fused by a novel weighted ternary multimodal fusion method, and (3) adds a sliding attention module, motivated by psycholinguistic findings that readers focus on ~7–9 characters at once, to strengthen local representation. Experiments on five Chinese NER datasets reportedly show state-of-the-art results among transformer-based models with excellent inference speed.

### Dataset(s) Used
- **Weibo NER** — 73.8K/14.5K/14.8K chars (train/dev/test), social media.
- **MSRA NER** — 2169.9K train / 172.6K test chars, newswire.
- **Resume NER** — 124.1K/13.9K/15.1K chars, resumes.
- **OntoNote4** — 491.9K/200.5K/208.1K chars, news (simplified Chinese).
- **E-commerce NER** — 119.1K/14.9K/14.7K chars, e-commerce text.

### Methodology
MVSA's encoder pipeline: BERT-wwm (768-d) produces character features; PGAT (the authors' polymorphic graph attention, 4 heads, 200-d word embeddings, same lexicon as DCSAN) extracts lexicon word features, fused with characters via a gate mechanism. The transformer encoder is then modified: (1) **relative positional encoding** (TENER-style P_{t,j} with sin/cos of (t−j)) so attention sees distance *and* direction; (2) three masked multi-head attention views (left2right, right2left, full-text masks) produce h_r2l, h_l2r, h_whole; (3) a **weighted ternary multimodal fusion** computes softmax weights over the three view features after projection (outperforming gated binary fusion, Add, and Concat in controls); (4) a **sliding attention module** multiplies attention by a slider matrix S restricting each central character to a 7-character window (radius 3: itself plus 3 neighbors each side), simulating human reading; finally a CRF layer with Viterbi decoding predicts labels. Hyperparameters: hidden size 400 (Weibo), 512 (Resume/E-commerce), 600 (OntoNote4/MSRA), dropout 0.4, Adamax, 100 epochs, single RTX 3090.

### Results
- **F1:** Weibo 70.49, MSRA 95.85, Resume 96.78, OntoNote4 82.35 — improvements over the transformer baseline TENER of 12.32, 3.11, 1.78, and 9.92 points; beats PGAT on MSRA (95.85 vs 95.41), Resume (96.78 vs 96.53), OntoNote4 (82.35 vs 81.87), though PGAT is marginally higher on Weibo (70.63 vs 70.49). FLAT/SoftLexicon remain higher on some sets (e.g., SoftLexicon Resume 96.11 vs 96.78 — actually MVSA higher; Weibo SoftLexicon 70.50 ≈ MVSA 70.49).
- **E-commerce:** P/R/F1 = 81.6/83.1/82.3 vs PGAT 80.7 F1 (paper states +1.5 improvement) and Bi-LSTM+CRF 73.6.
- **Encoder control (Resume):** MVSA 96.78 vs Bi-LSTM 96.53, plain Transformer 95.94 (+0.84 for MVSA over the transformer), CNN 94.97.
- **Ablations (Resume):** removing sliding attention hurts most (−0.67 → 96.11), then relative PE (−0.42), left2right (−0.19), right2left (−0.18), full-text (−0.09).
- **Fusion control (Weibo):** weighted ternary 70.49 vs binary gated 68.78, Add 68.14, Concat 67.00.
- **Slider radius (Weibo):** radius 3 (7-char block) is best; larger radii dilute local attention, empirically matching the 7–9-character human reading span.
- **Inference (Weibo, 477 sentences):** 1.1× faster than Lattice-LSTM; at batch size 8, ~10× and 8.9× faster than Lattice-LSTM and LR-CNN baselines respectively, attributed to GPU parallelism.

### Limitations
- On Weibo, PGAT (70.63) and SoftLexicon (70.50) match or slightly exceed MVSA (70.49); the SOTA claim holds mainly among transformer-based encoders.
- Performance depends on external lexicon resources (PGAT + gazetteer) and BERT-wwm, so gains are not purely architectural.
- Only one MVSA layer is used; the full-text view contributes marginally (−0.09 when removed).
- Evaluation is Chinese-NER-specific; inference-speed analysis is run only on Weibo.
- SSRN preprint — not peer reviewed; minor typos (e.g., duplicated equation numbering, "Fig. 4/5" reused).

### Future Work
Stated: the authors will explore applying MVSA to information extraction, machine summarization, text generation, and other NLP tasks. Implied: adaptive/learned slider radius and multi-layer MVSA stacks, since the radius study is empirical and a single layer is used.

## 27. Efficient Content-Based Sparse Attention with Routing Transformers
**File:** `tacl_a_00353.pdf`
**Authors:** Aurko Roy, Mohammad Saffar, Ashish Vaswani, David Grangier (Google Research)
**Venue/Year:** Transactions of the Association for Computational Linguistics (TACL), vol. 9, pp. 53–68, 2021

### Abstract
The paper targets the quadratic O(n²d) cost of self-attention for long sequences. Prior efficient approaches either fix sparsity patterns regardless of content (local/strided attention) or allow content-based sparsity but must instantiate the full attention matrix (sparsemax/entmax variants). The Routing Transformer combines the flexibility of content-based sparse attention with the efficiency of natively sparse patterns: queries and keys are clustered with online mini-batch spherical k-means, and each query attends only to keys in its cluster, reducing attention complexity to O(n^1.5·d). The model outperforms comparable sparse-attention models on Wikitext-103 (15.8 vs 18.3 perplexity) and ImageNet-64 (3.43 vs 3.44 bits/dim) with fewer self-attention layers, and sets a new state of the art on PG-19 (33.2 perplexity with a 22-layer model trained on length-8192 sequences). TensorFlow code is open-sourced.

### Dataset(s) Used
- **Wikitext-103** — word-level LM, >100M tokens, 28K Wikipedia articles (~3.6K tokens each).
- **enwik-8** — character-level LM/compression, first 100M bytes of Wikipedia (sequences of 8192).
- **PG-19** — ~28,000 pre-1919 Project Gutenberg books, 1.9B tokens, average context ~69K words.
- **ImageNet-64** — 64×64×3 images as 12,288-length sequences for autoregressive image generation.
- **CIFAR-10** — 60K images of 32×32 (sequence length 3072), used for ablations.

### Methodology
Routing attention clusters queries and keys with **mini-batch spherical k-means** over shared, learned centroid vectors μ ∈ R^{k×d} that are updated online via exponential moving average (decay 0.999); a query attends only to keys mapped to the same centroid. To link clustering to Maximum Inner Product Search (MIPS), queries and keys are projected to the unit ball using layer normalization with scale/bias disabled; the authors prove same-cluster assignment preserves large dot products (triangle-inequality argument). For balanced routing, each cluster takes the top n/k ≈ √n tokens nearest its centroid, adding an O(n log n) term dominated by the O(n^1.5·d) attention cost (k = √n is optimal). In practice, **half the heads do local attention and half do routing attention** (except PG-19: only 2 routing heads, only in the last 2 layers); relative position encoding (Shaw et al.) is used; in causal LM settings, queries and keys are shared to avoid extra masking. Training uses Adam (except Adafactor for PG-19) on 128 TPUv3 cores.

### Results
- **Wikitext-103:** test perplexity 15.8 (10 layers, 16 heads, k=16, window 256) vs Transformer-XL 18.3 (18 layers), Adaptive Input 18.7, local Transformer 19.8, Adaptive Transformer 20.6 — new SOTA without segment-level recurrence.
- **enwik-8:** 0.99 bits/byte (12 layers), matching Transformer-XL and Sparse Transformer; slightly behind Adaptive Transformer (0.98).
- **ImageNet-64:** 3.425 bits/dim (24 layers, 16 heads) vs Sparse Transformer 3.437 (48 layers), ImageTransformer 3.48, Reformer 3.65 — new SOTA with half the layers.
- **PG-19:** 33.2 perplexity (22 layers, 8 heads, seq len 8192) vs Compressive Transformer 33.6 (36 layers), Transformer-XL 36.3, local Transformer 39.3 — new SOTA.
- **CIFAR-10 ablations:** full attention 2.983 bits/dim; local 3.009; best routing config (4 routing layers, 4 heads, window 1024) 2.950; routing-only models degrade badly (3.400/3.291 with windows 512/1024), showing local attention is essential; a Random Transformer (random key selection) is worse (3.076 vs 2.971 routing), validating content-based routing. Jensen-Shannon divergence shows routing-head attention distributions are highly non-local (near the 0.6931 upper bound vs local heads).
- **Wall-clock:** Local Transformer is 1.22–1.76× faster than the best Routing Transformers on CIFAR-10 and ~1.7× on PG-19 (1.231 vs 0.7236 steps/sec on TPUv3); full attention is 0.76–1.09× vs Routing.

### Limitations
- Slower wall-clock than pure local attention because TPUs lack sparse-kernel support; the authors state wall-clock efficiency is a "secondary goal."
- Training directly on long sequences is more memory-expensive, capping layer depth versus Transformer-XL-style chunked training (36 vs 22 layers on PG-19).
- Top-k cluster assignment does not guarantee each token belongs to a single cluster.
- PG-19 requires a special configuration (routing only in the last 2 layers), so the recipe is not uniform across tasks.
- Best CIFAR-10 gains over full attention are small and "not by a large enough amount to rule out noise."

### Future Work
Stated: investigate balanced variants of k-means (e.g., Banerjee & Ghosh 2004; Malinen & Fränti 2014) in an online setting. Also stated in the conclusion: the approach could prove useful for naturally sparse domains such as 3D point clouds, social networks, and protein interactions. Implied: exploiting GPU sparse kernels (Gale et al. 2020) to close the wall-clock gap.

## 28. Long-Context Efficient Transformers: A Comprehensive Survey of Techniques, Applications, and Future Directions
**File:** `techrxiv.174431756.65547803_v1.pdf`
**Authors:** Mei Liu, Jianyu Zhang, Yawen Bao, Chen Wang, Qi Chen
**Venue/Year:** TechRxiv preprint, posted 10 April 2025 (not peer reviewed); doi 10.36227/techrxiv.174431756.65547803/v1

### Abstract
This survey addresses the O(n²) time/memory bottleneck of standard transformer self-attention for long documents, extended dialogues, and multimodal data. It organizes long-context efficient transformers into a taxonomy of sparse attention mechanisms, low-rank/linearized approximations, memory-augmented models, recurrent/segment-based models, and hybrid/adaptive architectures; reviews their theoretical underpinnings (approximation guarantees, expressivity, convergence); compiles empirical comparisons on long-context benchmarks; and surveys applications (summarization, multi-hop QA, retrieval, multimodal, streaming). The authors highlight open challenges — the efficiency–expressiveness trade-off, generalization to unseen lengths, benchmark standardization, limited theory, energy cost, and interpretability — and outline future research directions.

### Dataset(s) Used
As a survey, it conducts **no new experiments**; it reviews/compiles results reported in prior work on:
- **PG-19** (LM, up to 100K tokens, fiction books), **arXiv/PubMed** (summarization, 8K–20K), **NarrativeQA** (QA, 10K–30K), **BookSum** (summarization, 20K–100K), **GovReport** (summarization, ~15K), **Long Range Arena** (multi-task, 1K–16K). Figures on scaling and attention maps are explicitly labeled "illustrative."

### Methodology
The survey first formalizes standard self-attention and its O(n²d) cost, then presents a five-category taxonomy: (1) **Sparse attention** — Longformer (local + global tokens), BigBird (local + random + global), Sparse Transformer (block-sparse), with O(n√n)/O(n log n) complexity; (2) **Low-rank/linearized** — Linformer (learned projections E_K, E_V onto k ≪ n dims, O(nk)), Performer (FAVOR+ random-feature kernelization, O(n)), Nyströmformer (Nyström-method landmarks); (3) **Memory-augmented** — Transformer-XL (segment cache), Compressive Transformer (compressed old memories), Memformer, ETC; (4) **Recurrent/segment-based** — segment processing with O(n) or O(nm) cost; (5) **Hybrid/adaptive** — Reformer (LSH + reversible layers), Routing Transformer (online k-means routing), Sinkhorn Transformer (differentiable sorting). It reviews theoretical results (BigBird universality/Turing-completeness claim, Nyström error bound O(k^{1−α}) under spectral decay, FAVOR+ MSE bound O(1/r), memory retention ratio analysis, convergence/stability caveats) and then compiles published benchmark numbers and normalized efficiency metrics for 16K-token inference, plus qualitative attention-pattern observations.

### Results
- **Compiled benchmark table (from prior studies, not re-run):** PG-19 PPL — Transformer 34.5, Longformer 31.8, BigBird 30.2, Linformer 33.7, Performer 32.5, Reformer 35.0, Transformer-XL 28.1, Compressive Transformer 26.4, Nyströmformer 30.5. NarrativeQA F1 — Compressive 53.2, BigBird 52.4, Transformer-XL 51.9 best. arXiv ROUGE-L — BigBird 46.3 best. LRA average accuracy — Nyströmformer 59.5, Performer 58.0, BigBird 57.8, Longformer 56.1, Linformer 55.3, Reformer 54.4, baseline 53.2.
- **Relative efficiency at 16K tokens (normalized to vanilla transformer):** time/memory/speedup — Longformer 0.6/0.6/1.5×, BigBird 0.5/0.5/1.7×, Linformer 0.4/0.3/2.1×, Performer 0.3/0.3/2.5×, Reformer 0.4/0.4/2.3×, Nyströmformer 0.4/0.3/2.4×.
- **Trends reported:** memory-based models (Transformer-XL, Compressive) lead on LM/QA; sparse models (BigBird, Longformer) beat dense baselines on summarization/classification; low-rank/kernel methods give the best speed/memory but underperform on highly non-local dependencies and degrade beyond their projection capacity (Figure 1, illustrative: 4K-trained models evaluated up to 64K).

### Limitations
- Preprint, not peer reviewed; visible editorial defects (unresolved "Section ??" / "[?]" references, "Title Suppressed Due to Excessive Length" headers).
- No original experiments: Table 4/5 numbers are assembled from heterogeneous prior studies ("rather than re-running all experiments"); the scaling (Fig. 1) and attention-map (Fig. 2) analyses are explicitly "illustrative."
- Theoretical "results" are restatements of cited theorems (e.g., an informal BigBird universality "Theorem 1"), not new proofs.
- Benchmark coverage omits recent state-space/linear-RNN models (Mamba appears only in references), and efficiency numbers lack hardware detail.

### Future Work
Stated directions: (1) dynamic, data-dependent learning of sparsity patterns and low-rank bases, possibly combining approximations adaptively; (2) scale-invariant positional encodings (RoPE, coordinate-based) and architectural inductive biases for length extrapolation; (3) standardized benchmarks (extending Long Range Arena with summarization/QA/LM/retrieval under unified settings); (4) rigorous theory of approximate attention (bias–variance–cost trade-offs of feature maps); (5) hybrid/modular designs combining transformers with retrieval, memory banks, knowledge graphs, and plug-and-play routers (LongNet cited as hybrid); (6) energy efficiency via long-context-aware LoRA/adapters, dynamic truncation, importance-based token selection, and mandatory FLOPs/memory reporting; (7) interpretability and control (multi-scale attention visualization, focus-span control, reasoning-consistency evaluation) for high-stakes domains.

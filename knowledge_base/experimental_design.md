# Experimental Design — Datasets, Models, Training, Evaluation, and Hardware Plan

**Project:** Dynamic Local–Global Attention for Transformer Language Models
**Document status:** Planning only. No experiments have been run.
**Basis:** `conversation_archive.md`, `research_foundations.md`, `literature_review.md`, `methodology.md`.
**Supervisor instructions recorded:** **None.** No supervisor has approved the datasets, model size, training recipe, evaluation suite, or hardware plan.
**Purpose:** Give another AI coding assistant or the researcher an operational plan that is detailed enough to execute, while clearly separating proposed choices from verified facts.

**Document structure.** Part I reproduces the complete relevant source text verbatim from `conversation_archive.md`. Part II is the structured analysis. Part I is the historical record and is not rewritten; Part II may correct arithmetic, flag contradictions, and add structure, and every such intervention is labeled.

**Fidelity note.** Source headings were nested two Markdown levels deeper so that the document hierarchy stays readable. No wording, punctuation, ordering, or typo in the source text was changed. Code blocks and formulas are untouched.

---

## Part I — Complete source text

This part contains the full source of the experimental plan: the first data and evaluation proposal, the beginner-level training treatment, the complete project plan for datasets, training, and evaluation, the hardware reality and implementation plan, and the project-plan methodology section that defines the five model variants. Nothing is condensed.

### Source inventory

| # | Session | Message | Role | Timestamp (UTC) | Source section | Characters |
|---|---|---|---|---|---|---:|
| I.1 | main thesis | 87 | ASSISTANT | 2026-11-08 08:56:12 UTC | First data proposal | 828 |
| I.2 | main thesis | 87 | ASSISTANT | 2026-11-08 08:56:12 UTC | First evaluation plan | 1,091 |
| I.3 | main thesis | 99 | ASSISTANT | 2026-11-08 16:54:29 UTC | Training the model: full beginner-level treatment | 9,167 |
| I.4 | main thesis | 264 | ASSISTANT | 2026-11-23 05:31:47 UTC | Project plan Part 3: Datasets | 3,262 |
| I.5 | main thesis | 264 | ASSISTANT | 2026-11-23 05:31:47 UTC | Project plan Part 4: Model training process | 3,910 |
| I.6 | main thesis | 264 | ASSISTANT | 2026-11-23 05:31:47 UTC | Project plan Part 5: Evaluation and analysis plan | 2,433 |
| I.7 | main thesis | 334 | ASSISTANT | 2026-11-23 06:28:14 UTC | Hardware reality and implementation plan | 17,348 |
| I.8 | main thesis | 264 | ASSISTANT | 2026-11-23 05:31:47 UTC | Project plan Part 2: Methodology (model variants and training) | 5,369 |

---

### I.1 — First data proposal

*Source: main thesis session, message 87, assistant, 2026-11-08 08:56:12 UTC. Reproduced verbatim below.*

#### 5. Data

- **Pretraining:** subsets of **The Pile / C4 / OpenWebText / FineWeb**. For a thesis on long-range behavior, include genuinely long documents: Project Gutenberg (**PG19**), **arXiv**, Wikipedia. Concatenate but keep document boundaries — packed 4096-token chunks are fine; add a line of longer-context (8k–16k) data if GPU memory allows.
- **LM evaluation:** **WikiText-103** (classic), perplexity on held-out Pile/FineWeb, **PG19** specifically to test long-range ability (where the global branch should show value).
- **Long-context ability:** **Needle-in-a-Haystack** retrieval, RULER or LongBench subsets — here a routing model must beat pure-local decisively, or your mechanism isn't doing its job.
- Zero fine-tuning needed; this is a pretraining-scale study. Budget ~10–20GB of tokens on disk, no issue.

---

---

### I.2 — First evaluation plan

*Source: main thesis session, message 87, assistant, 2026-11-08 08:56:12 UTC. Reproduced verbatim below.*

#### 6. Evaluation plan (what makes this a *thesis* and not "I trained a model")

For every model, report **perplexity vs actual attention FLOPs** (compute-matched, not parameter-matched), on short and long contexts, plus NIAH retrieval. Then the two analysis chapters that give you intellectual weight:

1. **Router analysis:** histogram of gate values by token type/position/IDF; visualize routing maps over documents; correlate "goes global" decisions with linguistic phenomena (sentence boundaries, entity mentions). Even if results are messy, a well-executed analysis is publishable at workshop level.
2. **Adaptive inference:** fix the trained router, vary a global-budget knob at inference, plot quality vs FLOPs curve — the "one model, many budgets" story.

Also one budgetary framing note for your proposal: you are explicitly **not** trying to beat Llama at scale — you're testing a *hypothesis about attention allocation* at a scale where hypotheses are testable. Write that into the proposal verbatim; it pre-empts the "is this big enough to matter?" question in your defense.

---

---

### I.3 — Training the model: full beginner-level treatment

*Source: main thesis session, message 99, assistant, 2026-11-08 16:54:29 UTC. Reproduced verbatim below.*

#### 10. Training the model — full beginner-level treatment, sized for your RTX 3060 (12 GB VRAM, 32 GB RAM)

##### 10.1 What the parameters actually are

The parameter count comes from the size of every weight table in the model. For a GPT-2-small-type model (d = 768, 12 layers, vocab ≈ 50,000 tokens):

| Component | Table shapes | Numbers |
|---|---|---|
| Embedding table (token ID → vector) | 50,000 × 768 | ~38.4 M |
| Per-layer Q, K, V matrices | 3 × (768×768) | ~1.8 M |
| Per-layer attention output matrix | 768×768 | 0.6 M |
| Per-layer feed-forward network | 768→3072 and 3072→768 | ~4.7 M |
| Per-layer router (**yours**, optional) | 2×768 | 0.0015 M |
| × **12 layers** | — | ~85 M |
| Total | — | **~124 M parameters** |

So "a 124M-parameter model" = 124 million trainable numbers. Two consequences to keep in mind: (i) adding your router adds ~0.00004× more parameters per layer — negligible; (ii) **parameters are the main driver of GPU memory**, which is exactly your binding constraint (see 10.4).

##### 10.2 What the training objective and the loss are

Language-model training has one objective: **predict the next token**. A sequence "…the capital of France is" is fed in with all positions shifted by one, so at each position the model must output a probability (via softmax over the 50k vocabulary) for what the next token is. The **loss** measures error, token by token:

```
L_LM = − average over all positions of  log P( correct next token )
```

If the model assigns the true next token probability 0.9, the term is −log(0.9) = 0.105; if probability 0.001, it is 6.9. So lower loss = the model predicts better. The related metric you will report everywhere: **perplexity = e^(loss)** — the effective number of tokens the model "hesitates between"; pure comparability metric, used identically for all your models.

##### 10.3 How parameters get updated (gradient descent) — the whole loop

1. Take a **batch** of text sequences (see 10.4 for batch size).
2. **Forward pass**: run all tokens through the stack with matrices at their current values; arrive at `L_LM` (plus your `λ·L_bal`).
3. **Backward pass (backpropagation)**: run a standard algorithm that computes, for **every one of the 124 million parameters**, the derivative of the loss with respect to it: "would nudging this number up increase or decrease the loss, and how strongly?" Each such derivative is called a **gradient**.
4. **Optimizer step**: update every parameter a little *against* its gradient. The natural version is `parameter ← parameter − lr × gradient`, where **lr = learning rate**. In practice you use the standard optimizer **AdamW**, which augments that rule with per-parameter accumulated statistics (it keeps an estimate of the average gradient and its variability — this is strictly *better-conditioned stepping*, not magic); AdamW stores 2 extra numbers per parameter, which matters for memory below.
5. One round of steps 1–4 = one **training step** (also called an **iteration**). Repeat millions of times.

Terminology mapping: **step** = one batch processed; **tokens per step** = batch size × sequence length; **epochs** — mostly unused in language-model pretraining, where you count *tokens/iterations* instead of passes over a fixed dataset; **batch size** = number of sequences processed simultaneously in one step (more per batch = more stable gradient estimates but proportional VRAM consumption).

##### 10.4 The learning rate schedule

The learning rate (typical peak value: 3×10⁻⁴ for small models) controls update size — too large and the loss spikes upward in spikes, too small and training crawls. The standard schedule for this project is **cosine decay**: keep lr small for the first ~1–2k steps (the warmup), raise to the 3e-4 peak, then reduce smoothly along a cosine curve down to roughly 10% of peak by the final step. Report the schedule and peak value in your thesis — changes here silently change your results.

##### 10.5 Mixed precision, and what your 12 GB of VRAM buys

Hardware terms: **VRAM** is the memory physically on the graphics card — very fast, small; parameters and their gradients and activations must fit there during computation. **RAM** is the computer's main memory — much slower but larger (32 GB for you: plenty for preparing datasets). **A GPU** is a processor with thousands of small compute units arranged to do matrix arithmetic on many numbers in parallel, which is exactly the shape of neural-network computation.

Memory accounting for training. Per parameter you pay for:

| Item | Bytes per parameter |
|---|---|
| Model weights, stored in **bf16** (16-bit float — halves storage and multiplies GPU throughput; your card supports it) | 2 |
| fp32 master copy for the optimizer (stability) | 4 |
| AdamW statistics (2 values per parameter) | 8 |
| **Gradients** | 2 |
| **Subtotal** | **~16 bytes** |

124 M parameters × 16 bytes ≈ **2.0 GB** — that is the fixed cost of just *holding* the model, leaving ~10 GB for activations. Activations = every intermediate vector produced in the forward pass, kept because the backward pass recomputes gradients by reusing them; their memory grows with batch size × sequence length × layers × d. Practical upshot for **124M, sequence length 2048**: a micro-batch of 4–8 sequences fits comfortably; if you want more, enable **gradient checkpointing** (an option that recomputes some activations during the backward pass — uses measurably more compute but greatly less memory).

Concrete recommended configuration for your first semester runs:

```
model:            70–125 M parameters, d = 768 or 640, 12 layers
precision:        bf16 (via PyTorch automatic mixed precision)
context length:   2,048 tokens
micro-batch:      4–8 sequences; grad accumulation ×4–8
                  → effective 16–64 sequences/batch ≈ 33k–131k tokens per step
effective batch:  target ~0.25–0.5 M tokens per step (align all compared models to the same value)
lisher learning rate: peak 3e-4, cosine decay, warmup ~1,000 steps
attention:        torch.scaled_dot_product_attention (FlashAttention-class kernels work
                  on your RTX 3060 — no custom kernel work needed)
data budget:      first result at 1–2 B... see 10.6 for corrected numbers
```

##### 10.6 How many tokens (and one correction to my earlier numbers)

The research guideline (Chinchilla scaling rule): **a model of P parameters should see roughly 20 × P training tokens** as a compute-efficient minimum; more tokens still help, less undertrains. Correcting my earlier message here explicitly — I wrote "~20 B tokens for 125M", which was an arithmetic error on my part; the correct numbers are:

| Model size | 20×P minimum | Recommended for your project (with your comparisons needing stability) |
|---|---|---|
| 70 M | ~1.4 B | 2–4 B tokens |
| 124 M | ~2.5 B | ~5 B tokens |

Time estimate on the RTX 3060: expect on the order of 10–20k tokens/second for a 124M model with bf16 + SDPA (measure this yourself in the first hour — the training script prints throughput; do not trust my estimate over your own measurement). At 12k tok/s: 2 B tokens ≈ **2 days**, 5 B ≈ **5 days** of continuous training per run. You will run ~6–10 such trainings (baselines + your model + ablations), so the honest plan is: start at **70 M / 2 B tokens** (~1.5 days per run) and scale up only when the comparison pipeline is verified end to end.

Also note: the 32 GB RAM is not the bottleneck; datasets are stored on disk and streamed in chunks (this is what "no bottleneck for you" looks like concretely — dataset files of 10–50 GB are fine on any drive you have).

##### 10.7 Order of training runs (so you never waste a GPU-week)

1. **Vanilla full-attention baseline** (125M or 70M, 2 B tokens). Must reach a sensible loss (~3.0–3.4 territory on standard data at this scale — compare with publicly reported nanoGPT-style runs) — this validates your *entire pipeline*.
2. **Pure local (w = 512)** and **pure global**: the two extremes.
3. **Fixed hybrid 5:1**: the strong industrial-style baseline (section 2).
4. **Your routed model** (soft first, then hard + load balancing): equal total attention compute as #3, same data, same schedule, same seeds.
5. **Ablations** (router temperature, λ, window size, per-layer vs per-token gating).

Every run: fixed random seed, identical data order, log loss every ~100 steps to a tracking sheet (Weights & Biases or a CSV — pick one and never change it), and save a checkpoint (the full parameter file) every few hours. Comparisons are only valid when *everything except the attention design is identical* — write that sentence on your monitor.

---

Now a controlled comprehension check, and then you drive. Answer these three, in your own words, no jargon required:

1. In your model, what *exactly* does the router read, and what two things does it output?
2. Why must MoBA/NSA be described as key-side, and your design as query-side?
3. At inference time in novelty #3, which number do you turn up or down — and which number NEVER changes?

After your reply, list any sentence in this message that still produced no clear mental image, and I will re-explain exactly that sentence.

---

### I.4 — Project plan Part 3: Datasets

*Source: main thesis session, message 264, assistant, 2026-11-23 05:31:47 UTC. Reproduced verbatim below.*

#### Part 3: Datasets

##### 3.1 Pretraining data

You need 10–20 GB of text — enough for 2–5B tokens.

**Primary choice: FineWeb-Edu (sample) or C4 (sample).**
- FineWeb-Edu is a cleaned, educational-quality web corpus released by HuggingFace. It is well-documented, publicly available, and standard for small-scale language-model research.
- C4 (Colossal Clean Crawled Corpus) is the standard web-text corpus used by T5 and many small-scale studies.
- Either is acceptable. Choose one and document the exact version and sample.

**Why this size:** 2–5B tokens is enough for a 70–125M parameter model to learn meaningful language patterns. The Chinchilla guideline says a model should see roughly 20 tokens per parameter; for 124M parameters that is ~2.5B tokens minimum. More tokens (up to 5B) improve stability and give clearer comparison signals.

**Storage:** 10–20 GB on disk. Stream from disk during training; 32 GB RAM is sufficient for data loading.

##### 3.2 Evaluation data

**WikiText-103** — standard word-level language-modeling benchmark. 100M tokens of Wikipedia text. Used for validation perplexity comparisons. This is the most common benchmark in the efficient-attention literature (used by Routing Transformer, Longformer, etc.), so it makes your results directly comparable.

**PG-19** — 28,000 Project Gutenberg books, average length ~69K words. Used for long-document language modeling. This is where global attention should show its advantage, and where local-only models should degrade. Used by Routing Transformer, Compressive Transformer, and most long-context papers.

**RULER** — synthetic long-context benchmark with needle-in-a-haystack retrieval, multi-needle retrieval, and variable tracking tasks at 4K–128K lengths. Used by LoGo, NSA, MoBA, TCA, and CCA. This is the standard test for whether a model can actually use long-range information.

**Lambada** — word prediction requiring the model to use the last few sentences of a passage. Used by LoGo and many others. Tests whether the model can use context beyond the local window.

**Commonsense suite** — PIQA, HellaSwag, WinoGrande, ARC-Easy, ARC-Challenge. Standard zero-shot benchmarks for small models. Used by LoGo for scaling comparison.

##### 3.3 Dataset summary table

| Dataset | Purpose | Size | Used by |
|---------|---------|------|---------|
| FineWeb-Edu or C4 (sample) | Pretraining | 2–5B tokens | Your model and all baselines |
| WikiText-103 | Validation perplexity | 100M tokens | Routing Transformer, Longformer, etc. |
| PG-19 | Long-document perplexity | 1.9B tokens | Routing Transformer, Compressive Transformer |
| RULER | Long-context retrieval | Synthetic, 4K–128K | LoGo, NSA, MoBA, TCA, CCA |
| Lambada | Word prediction | ~5K passages | LoGo, GPT-2, etc. |
| PIQA, HellaSwag, WinoGrande, ARC | Zero-shot commonsense | Standard splits | LoGo, small-model literature |

##### 3.4 What not to use

- **Do not train on WikiText-103 or PG-19** — these are evaluation sets. Training on them would invalidate your results.
- **Do not use a private or unavailable corpus** — your results must be reproducible.
- **Do not attempt to train on trillions of tokens** — your hardware cannot support it, and the small-scale controlled study is your contribution.

---

---

### I.5 — Project plan Part 4: Model training process

*Source: main thesis session, message 264, assistant, 2026-11-23 05:31:47 UTC. Reproduced verbatim below.*

#### Part 4: Model training process

##### 4.1 Hardware constraints

Your university PC: RTX 3060 with 12 GB VRAM, 32 GB RAM.

This determines your scale:
- Model size: 70–125M parameters (larger models will not fit with training activations).
- Context length: 2,048 tokens (4,096 with gradient checkpointing, at reduced batch size).
- Effective batch size: 0.25–0.5M tokens per step (using gradient accumulation).
- Training throughput: approximately 10–20k tokens per second for a 124M model with bf16 and SDPA. Measure this yourself in the first hour of training; do not trust estimates over your own measurement.

##### 4.2 Training configuration

| Setting | Value | Reason |
|---------|-------|--------|
| Precision | bf16 (mixed precision) | Halves memory, doubles throughput; RTX 3060 supports it |
| Optimizer | AdamW | Standard for transformers |
| Learning rate | Peak 3×10⁻⁴, cosine decay to 10% of peak | Standard for small models |
| Warmup | 1,000–2,000 steps | Stabilizes early training |
| Weight decay | 0.1 | Standard |
| Gradient clipping | 1.0 | Prevents loss spikes |
| Micro-batch size | 4–8 sequences | Fits in 12 GB VRAM |
| Gradient accumulation | 4–8 steps | Reaches effective batch of 16–64 sequences |
| Effective tokens/step | 33k–131k tokens | Standard small-scale training |
| Context length | 2,048 tokens | Fits memory; extendable to 4,096 for eval |
| Training tokens | 2B (first runs), 5B (main runs) | Chinchilla minimum for 124M is ~2.5B |
| Checkpoint frequency | Every 2–4 hours | Recovery from interruptions |
| Logging | Every 100 steps (loss, LR, tokens/s, GPU memory) | Monitoring |

##### 4.3 Training time estimates

For a 124M model on RTX 3060 at ~12k tokens/second:

| Run | Tokens | Estimated time |
|-----|--------|----------------|
| 70M model, 2B tokens | 2B | ~1.5–2 days |
| 124M model, 2B tokens | 2B | ~2–3 days |
| 124M model, 5B tokens | 5B | ~5–7 days |

You will run approximately 6–10 trainings (baselines + routed model + ablations). Total compute time: 3–6 weeks of continuous training, spread over several months. Plan accordingly.

##### 4.4 Training order

**Stage 1: Pipeline validation (Week 1–2)**
1. Train pure global attention (standard transformer) on 500M tokens. Confirm the loss curve is sensible (matches published nanoGPT-style curves at this scale).
2. Train pure local attention on the same data. Confirm it is cheaper but slightly worse on long-context evaluation.
3. Fix any bugs before proceeding.

**Stage 2: Main comparison (Week 3–6)**
4. Train fixed hybrid (5:1) on 2B tokens.
5. Train routed model (soft) on 2B tokens.
6. Train routed model (hard) on 2B tokens.
7. Compare validation loss, perplexity, RULER, FLOPs, memory.

**Stage 3: Main runs at larger scale (Week 7–10)**
8. Repeat the best configurations at 5B tokens for the final comparison.
9. Run 2–3 seeds for the primary comparison to establish statistical significance.

**Stage 4: Ablations (Week 11–14)**
10. Router granularity, temperature, λ, window size, target global fraction, data scale.
11. Router interpretability analysis.
12. Length generalization evaluation.

**Stage 5: Writing and analysis (Week 15–20)**
13. Compile results, produce figures, write chapters.

##### 4.5 Training stability checks

Watch for these failure modes:

| Failure | Symptom | Fix |
|---------|---------|-----|
| Router collapse | All tokens choose global (or all local) | Increase λ; check load-balancing loss |
| Loss spikes | Sudden increase in training loss | Lower learning rate; increase warmup; gradient clipping |
| Dead router | Gates are constant across all tokens | Check initialization; increase router learning rate; use Gumbel noise |
| Out of memory | CUDA OOM error | Reduce micro-batch; enable gradient checkpointing; reduce context length |
| Slow training | Tokens/second much lower than expected | Check bf16 is enabled; use SDPA; reduce logging frequency |

---

---

### I.6 — Project plan Part 5: Evaluation and analysis plan

*Source: main thesis session, message 264, assistant, 2026-11-23 05:31:47 UTC. Reproduced verbatim below.*

#### Part 5: Evaluation and analysis plan

##### 5.1 Primary comparison (RQ1)

Train all five models on identical data and compute budget. Report:

- Validation loss and perplexity on WikiText-103 and PG-19 at 2K, 4K, 8K context.
- RULER score at 4K, 8K, 16K, 32K.
- Attention FLOPs per token.
- Forward/backward time per step.
- Peak memory.

**Success criterion:** The routed model achieves lower perplexity than the fixed hybrid at equal attention FLOPs, or equal perplexity at lower FLOPs. Even a small consistent advantage is a valid result.

##### 5.2 Router interpretability (RQ2)

After training, run the model on a held-out corpus and record:

- For every token: gate value, token identity, frequency rank, position in paragraph, part of speech (if available), whether it is a pronoun.
- Average gate value by category: rare vs frequent words, paragraph-initial vs mid-paragraph, pronouns vs non-pronouns.
- Visual maps: plot routing decisions over a document; color-code local vs global.

**Expected findings (to be tested, not assumed):**
- Rare words and pronouns may request global attention more often.
- Frequent function words may request local attention more often.
- Paragraph-initial tokens may show a spike toward global.

Even a null result (no clear linguistic pattern) is a valid finding if documented carefully.

##### 5.3 Compute-adaptive inference (RQ3)

After training the routed model:

1. Fix the router's parameters.
2. At inference, rank tokens by their global-gate score.
3. Allow only the top p% to use global attention; force the rest to local.
4. Vary p from 0% to 100%.
5. Plot quality (perplexity, RULER) vs attention FLOPs for each p.

**Expected result:** A smooth trade-off curve showing that one trained model can operate at multiple cost levels. This is something fixed hybrids cannot do.

##### 5.4 Length generalization (RQ4)

1. Train at 2,048 tokens.
2. Evaluate at 2,048, 4,096, 8,192.
3. Compare perplexity degradation: routed model vs fixed hybrid vs full attention.
4. Check whether routing decisions at longer lengths remain similar to those at training length (correlation of gate values).

**Expected result:** If the router learned content-based rules (not position-based), degradation should be smaller than for fixed patterns.

##### 5.5 Ablation studies

Run the ablations listed in Section 2.4. Each ablation answers one design question. Report all results, including negative ones.

---

---

### I.7 — Hardware reality and implementation plan

*Source: main thesis session, message 334, assistant, 2026-11-23 06:28:14 UTC. Reproduced verbatim below.*

### Part 2: Hardware reality and implementation plan

#### 2.1 Your two machines

##### Home PC: GTX 1660, 16 GB RAM

**What it is.** The GTX 1660 is a Turing-generation graphics card with 6 GB of VRAM and no tensor cores. It does not support bfloat16 precision. It supports float16 and float32. It has no FlashAttention support (that requires Ampere or newer), but PyTorch's memory-efficient attention backend works.

**What it can do.**
- Train tiny models: 5–20M parameters at 512–1,024 context length, with micro-batch 2–8.
- Run unit tests and correctness checks.
- Validate that the training loop, checkpointing, resume logic, data pipeline, and evaluation scripts work.
- Run small-scale experiments to check that trends appear (for example, routed model slightly better than pure local at 10M parameters). These results are noisy and indicative only, not publishable.
- Run inference and analysis on trained 50–70M models: perplexity evaluation, router gate collection, interpretability analysis, and RULER at moderate lengths. A 70M model in float16 occupies about 140 MB, and attention memory at 8K context is manageable within 6 GB.
- Tokenize the full dataset and prepare binary files for the lab.

**What it cannot do.**
- Train the main 50–70M models at 2,048 context in reasonable time. It might fit with gradient checkpointing at 512 context, but throughput would be a few thousand tokens per second, making a 0.5B-token run take weeks.
- Produce publishable main results.
- Match the lab GPU's speed or memory behavior.

**Use it for:** all code development, all debugging, all data preparation, all post-training evaluation and analysis.

##### Lab PC: RTX 3060, 12 GB VRAM (assumed from earlier discussion), 32 GB RAM

**What it is.** Ampere-generation card with tensor cores, bfloat16 support, and FlashAttention support through PyTorch's scaled dot-product attention. This is your production machine.

**Your access.** 6–7 hours per day, 5 days per week, for 3–4 weeks. Total: 90–140 GPU hours.

**What this means.** Every hour must be spent on training, not on debugging or setup. All preparation must happen at home. Training must checkpoint frequently and resume across days.

---

#### 2.2 The arithmetic of your lab time

Let us calculate what is actually possible.

**Total available time.** 6.5 hours per day × 5 days per week × 3.5 weeks average = approximately 114 hours. Range: 90 hours (worst case: 6 hours × 5 days × 3 weeks) to 140 hours (best case: 7 hours × 5 days × 4 weeks).

**Throughput estimate.** For a 50–70M parameter model at 2,048 context, bfloat16, with PyTorch scaled dot-product attention on an RTX 3060, expect roughly 10,000–20,000 tokens per second. This is an estimate; you will measure the actual value on day one. The calculation below uses 12,000 tokens per second as a conservative planning value.

**Total tokens possible.** 114 hours × 3,600 seconds × 12,000 tokens per second = approximately 4.9B tokens. At 15,000 tokens per second: approximately 6.2B tokens. At 8,000 tokens per second: approximately 3.3B tokens.

**What this rules out.** The original plan of five models × 5B tokens each = 25B tokens is impossible. Even five models × 2B tokens = 10B tokens is impossible. You must scale down.

**What this allows.** Five main models × 0.5B tokens = 2.5B tokens. Plus seeds and ablations at smaller budgets = approximately 3.5–4B tokens total. This fits within the conservative estimate, with a small buffer.

**Model size decision.** A 50–70M parameter model at 0.5B tokens sees 7–10 tokens per parameter. This is below the Chinchilla guideline of 20 tokens per parameter. This is acceptable for a controlled comparative study but must be stated as a limitation. A 124M model at 0.5B tokens would see only 4 tokens per parameter, which is too undertrained to produce meaningful comparisons. Choose 50–70M.

---

#### 2.3 Revised experiment plan that fits your lab time

##### Main comparison runs

All at 50–70M parameters, 2,048 context, 0.5B tokens, identical data and schedule.

| Run | Model | Estimated time | Purpose |
|-----|-------|----------------|---------|
| 1 | Full attention (global everywhere) | 14–16 h | Upper quality reference, highest cost |
| 2 | Pure local attention (window 512) | 8–10 h | Lower quality reference, lowest cost |
| 3 | Fixed hybrid (5 local : 1 global) | 9–11 h | Industrial baseline |
| 4 | Routed model, soft gates | 10–12 h | Tests routing without hard selection |
| 5 | Routed model, hard gates + load balancing | 11–13 h | Main proposed model |

**Subtotal: 52–62 hours.**

Note: full attention is slower per token because it computes all pairwise interactions. Local and routed models are faster. The times reflect this.

##### Seed runs for statistical significance

The primary comparison is routed hard versus fixed hybrid. Run two additional seeds of each at 0.25B tokens (half budget) to estimate variance.

| Run | Model | Estimated time |
|-----|-------|----------------|
| 6 | Fixed hybrid, seed 2 | 4–5 h |
| 7 | Fixed hybrid, seed 3 | 4–5 h |
| 8 | Routed hard, seed 2 | 5–6 h |
| 9 | Routed hard, seed 3 | 5–6 h |

**Subtotal: 18–22 hours.**

##### Ablations

All at 0.15B tokens, 1,024 context to save time. These test design choices, not final quality.

| Run | Ablation | Values | Estimated time |
|-----|----------|--------|----------------|
| 10 | Load-balancing weight λ | 0.01 vs 0.05 vs 0.1 (three short runs) | 3 × 2.5 h = 7.5 h |
| 11 | Router temperature τ | 1.0 vs 0.5 vs 0.1 (three short runs) | 3 × 2.5 h = 7.5 h |
| 12 | Local window size | 128 vs 256 vs 512 (three short runs) | 3 × 2.5 h = 7.5 h |
| 13 | Target global fraction | 5% vs 10% vs 20% (three short runs) | 3 × 2.5 h = 7.5 h |

**Subtotal: 30 hours.** This is too much for the available budget. Prioritize: run λ and window size (15 hours), and run temperature and target fraction only if time remains.

##### Setup and benchmarking

| Task | Estimated time |
|------|----------------|
| Environment setup, data copy, first benchmark | 3 h |
| Debugging unforeseen issues | 5–10 h |
| Final evaluation runs (if not done at home) | 3–5 h |

**Subtotal: 11–18 hours.**

##### Total budget

| Category | Hours |
|----------|-------|
| Main comparison | 52–62 |
| Seeds | 18–22 |
| Ablations (prioritized) | 15–30 |
| Setup and buffer | 11–18 |
| **Total** | **96–132** |

This fits within the 90–140 hour range, but only if everything is prepared at home and no major bugs appear. The plan has almost no slack. You must treat the lab time as pure compute time.

##### Prioritization if time runs short

If you have only 3 weeks (90 hours), cut in this order:

1. Drop two of the four ablation groups. Keep λ and window size. (Saves 15 hours.)
2. Drop two seed runs. Keep one extra seed for the primary comparison. (Saves 10 hours.)
3. Reduce main runs from 0.5B to 0.4B tokens. (Saves approximately 10 hours.)

Do not cut the main comparison. RQ1 is the thesis. Everything else is secondary.

---

#### 2.4 Division of labor: home versus lab

##### At home, before lab access

**Week 0 (approximately 1–2 weeks of part-time work):**

1. **Set up the codebase.** Clone nanoGPT or a similar small GPT implementation. Verify it trains on a tiny sample. Modify it to add the router, the local branch, the global branch, and the load-balancing loss.

2. **Implement all five models.** Full attention, pure local, fixed hybrid, routed soft, routed hard. They must share the same training loop and differ only in the attention module. This ensures fair comparison.

3. **Implement checkpointing and resume.** Save the model, optimizer state, learning-rate scheduler state, data position, and random seed every 30 minutes. Test resume by killing a run and restarting it. This is critical because lab runs will span multiple days.

4. **Implement evaluation scripts.** Perplexity on WikiText-103 and PG-19, RULER, Lambada, commonsense suite, router gate collection, and length-generalization evaluation. Test them on tiny models.

5. **Tokenize the full dataset.** Download FineWeb-Edu or C4 sample (10–20 GB), tokenize with the GPT-2 tokenizer, and save as binary files. This can take several hours on a CPU but must be done at home. Copy the tokenized files to an external drive for the lab.

6. **Run tiny-scale experiments on the GTX 1660.** Train 5–10M parameter models for 20–50M tokens. Verify:
   - Loss decreases smoothly.
   - Router gates change during training (not stuck at 0.5).
   - Load-balancing loss keeps the global fraction near the target.
   - Hard routing with straight-through estimation trains without crashing.
   - Checkpoint and resume work.
   - Evaluation scripts produce sensible numbers.

7. **Write the lab run scripts.** A single script that takes a config file and runs one training job with logging, checkpointing, and automatic resume. Test it at home.

8. **Prepare a lab setup checklist.** Python version, PyTorch version, CUDA version, required packages, data paths, environment variables. If the lab PC has no internet, download all packages at home.

##### At the lab

**Only training.** Do not debug code, do not write analysis scripts, do not explore. Run the prepared jobs, monitor them, save checkpoints, and leave.

**Daily routine:**

- 0:00–0:10: Check the previous checkpoint. Resume or start the next run.
- 0:10–5:30: Training runs in the background. Monitor loss every 30 minutes. If a run finishes early, start the next one.
- 5:30–6:00: Save the final checkpoint, copy logs to external drive, shut down.

**Checkpoint discipline:** Save every 30 minutes. Keep the latest checkpoint and the best checkpoint by validation loss. If the lab PC shuts down unexpectedly, you lose at most 30 minutes of training.

##### After lab access

**All analysis at home on the GTX 1660.** Copy the final checkpoints (each approximately 140–280 MB in float16) to your home PC. Run:

- Perplexity evaluation on WikiText-103 and PG-19.
- RULER at 4K, 8K, 16K (32K if memory allows).
- Lambada and commonsense evaluation.
- Router gate collection and interpretability analysis.
- Length-generalization evaluation.
- Compute-adaptive inference experiments (RQ3).
- Figures and tables.

A 70M model fits comfortably in 6 GB for inference. RULER at 32K context may require batch size 1, but it will run. This moves 10–15 hours of evaluation off the lab GPU and onto your home PC.

---

#### 2.5 Week-by-week lab schedule

##### Week 1: Baselines and pipeline validation

**Day 1 (6–7 h):**
- Set up environment, copy data, run a 100-step benchmark.
- Measure actual tokens per second. Adjust token budgets if throughput is lower than expected.
- Start the full-attention baseline.

**Day 2 (6–7 h):**
- Continue full-attention baseline. It may take 2 days.
- If it finishes early, start the local-attention baseline.

**Day 3 (6–7 h):**
- Finish full-attention baseline if needed.
- Run local-attention baseline.

**Day 4 (6–7 h):**
- Run fixed hybrid baseline.

**Day 5 (6–7 h):**
- Finish fixed hybrid if needed.
- Run routed soft model.

**Week 1 target:** Full, local, and fixed hybrid baselines complete. Routed soft started.

##### Week 2: Main routed models and seeds

**Day 6–7 (12–14 h):**
- Finish routed soft.
- Run routed hard model.

**Day 8–9 (12–14 h):**
- Finish routed hard.
- Run seed 2 of fixed hybrid and routed hard.

**Day 10 (6–7 h):**
- Run seed 3 of fixed hybrid and routed hard if time allows.
- Otherwise start ablations.

**Week 2 target:** All five main models complete. At least one extra seed for the primary comparison.

##### Week 3: Ablations and remaining seeds

**Day 11–12 (12–14 h):**
- Run λ ablation (three short runs).
- Run window-size ablation (three short runs).

**Day 13–14 (12–14 h):**
- Run temperature ablation if time allows.
- Run target-fraction ablation if time allows.
- Finish any remaining seed runs.

**Day 15 (6–7 h):**
- Buffer for failed runs, reruns, or unfinished jobs.
- Copy all checkpoints and logs to external drive.

**Week 3 target:** Main comparison, seeds, and at least two ablation groups complete.

##### Week 4 (if available): Buffer and final runs

- Complete remaining ablations.
- Rerun any failed jobs.
- Run final evaluation if not done at home.

---

#### 2.6 Checkpoint and resume protocol

This is the most important engineering detail for your lab time.

**What to save every 30 minutes:**
- Model parameters.
- Optimizer state (AdamW first and second moments).
- Learning-rate scheduler state.
- Current position in the data stream (which token index the next batch starts from).
- Random number generator state for reproducibility.
- Current step number and best validation loss.

**How to resume:**
- The training script checks for the latest checkpoint at startup.
- If found, it loads all states and continues from the exact data position and step.
- The loss curve must continue smoothly, not restart.

**Test at home:** Start a tiny run, kill it after 100 steps, restart it, and verify the loss continues from where it stopped. Do this before the lab.

**Why this matters:** A 14-hour run cannot finish in one 6-hour lab session. It will span 2–3 days. Without reliable resume, you lose the entire run.

---

#### 2.7 Contingency plans

##### If throughput is lower than expected

Measure on day 1. If you get 8,000 tokens per second instead of 12,000, reduce main runs from 0.5B to 0.35B tokens. The comparison remains valid; only the absolute quality numbers change. State the reduced budget in the thesis.

##### If the router collapses

Symptom: all tokens choose global, or all choose local. Fix: increase λ, check the load-balancing loss implementation, verify that gates are not saturated at initialization. If collapse persists, use soft routing for the main results and report hard routing as exploratory.

##### If hard routing does not train

Symptom: loss diverges or gates become constant. Fix: use Gumbel-softmax annealing instead of straight-through estimation, or increase the router learning rate. If neither works, use soft routing for the main comparison and note the limitation.

##### If a run fails

Symptom: loss spike, NaN, or crash. Fix: resume from the last checkpoint with a lower learning rate or more gradient clipping. If the run is unrecoverable, restart it. Keep one day of buffer in week 3 for this.

##### If lab time is cut to 3 weeks

Follow the prioritization in Section 2.3. Drop ablations first, then seeds, then reduce token budgets. Never drop the main comparison.

##### If lab time is cut to 2 weeks

Run only the main comparison: full, local, fixed hybrid, routed soft, routed hard at 0.4B tokens each. Skip seeds and ablations. This still answers RQ1 and provides material for RQ2, RQ3, and RQ4 (all inference-only). The thesis becomes a smaller but still valid study.

---

#### 2.8 Limitations to write into the thesis

State these openly. They protect you in the defense.

1. **Scale.** Models are 50–70M parameters, trained on 0.5B tokens. This is below Chinchilla-optimal and far below the scale of LoGo, NSA, and MoBA. Results are indicative, not definitive.
2. **Training budget.** 7–10 tokens per parameter instead of the recommended 20. Models are undertrained relative to published work.
3. **Context length.** Training at 2,048 tokens, not 8K–128K. Long-context claims are limited to evaluation-time extrapolation.
4. **No custom kernels.** Wall-clock speedups are smaller than LoGo's because standard PyTorch is used instead of query-sparse Triton kernels.
5. **Single GPU.** No multi-GPU scaling, no large-batch training.
6. **No instruction tuning or downstream fine-tuning.** Evaluation is pretraining-style: perplexity, RULER, Lambada, commonsense.
7. **LoGo is not replicated.** If LoGo's code is unavailable or does not fit the time budget, the comparison is conceptual and citation-based, not empirical.

These limitations do not invalidate the thesis. They define its scope. A controlled small-scale study with clear limitations is a legitimate contribution. An overclaimed large-scale study that cannot be reproduced is not.

---

### Summary of the two answers

**On LoGo:** LoGo proved that token-level learned local-global routing works at scale, using a gate, an adaptive threshold, ContextNorm, progressive masking, and custom kernels. Your thesis does not reinvent that mechanism. It isolates the minimal version, analyzes the router systematically, studies inference-time budget control, studies length generalization, and provides a reproducible small-scale comparison. Your novelty is in the controlled study and the analysis, not in the core mechanism.

**On hardware:** Your lab time (90–140 hours) cannot support the original 5B-token plan. The revised plan uses 50–70M parameter models, 0.5B tokens per main run, five main models, two extra seeds, and two to four ablation groups. All code, data preparation, and evaluation happen at home. Lab time is reserved for training only, with checkpointing every 30 minutes and resume across days. The plan fits the available time with a small buffer, and the contingency plans define what to cut if time runs short.

When you are ready, the next step is to begin Week 0: set up the codebase at home, implement the five models, and run the tiny-scale validation experiments on the GTX 1660. I can help you with the code structure and the first implementation when you want to start.

---

### I.8 — Project plan Part 2: Methodology (model variants and training)

*Source: main thesis session, message 264, assistant, 2026-11-23 05:31:47 UTC. Reproduced verbatim below.*

#### Part 2: Methodology

##### 2.1 Model architecture

Your model is a standard decoder-only transformer (GPT-style) with one modification: each layer's attention step includes a router that chooses between local and global attention for each token.

**Base architecture:**
- Decoder-only transformer, 12 layers, hidden size 768, 12 attention heads, feed-forward size 3072.
- Context length: 2,048 tokens for training (extendable to 4,096 for evaluation).
- Tokenizer: GPT-2 BPE vocabulary (50,257 tokens).
- Positional encoding: rotary position embeddings (RoPE) — better for length generalization than learned absolute positions.
- Parameter count: approximately 124M (comparable to GPT-2 small).

**The router:**
- A small trainable matrix with 2 rows and 768 columns (1,536 parameters per layer — negligible compared with the rest of the model).
- Input: the token's hidden state h_t (768 numbers).
- Output: 2 scores → softmax → 2 gates (local weight, global weight).
- Soft routing (initial experiments): output = gate_local × local_output + gate_global × global_output. Both branches computed; fully differentiable.
- Hard routing (main experiments): output = the selected branch only. Training uses straight-through estimation or Gumbel-softmax annealing.

**Load-balancing loss:**
- Without a countermeasure, the router collapses: every token chooses global attention because global computes everything local computes plus more, so the language-model loss decreases most easily by choosing global everywhere.
- Countermeasure: add a small auxiliary loss term that penalizes deviation from a target global-usage fraction (e.g., 10–20%). Final loss = language-model loss + λ × load-balancing loss, with λ ∈ {0.01, 0.05, 0.1} swept in experiments.

**Implementation tool:**
- Plain PyTorch first (for understanding and correctness).
- FlexAttention later (for speed) — it compiles custom attention patterns to near-FlashAttention speed without writing custom GPU kernels.

##### 2.2 Experimental conditions

All models are trained under identical conditions so comparisons are fair:

| Condition | Setting |
|-----------|---------|
| Data | Same corpus, same token order, same train/validation split |
| Training duration | Same number of tokens seen |
| Batch size | Same effective batch size (tokens per step) |
| Learning rate | Same peak (3×10⁻⁴), same cosine schedule, same warmup |
| Seeds | Same random seed for all runs (and 2–3 seeds for the main comparison) |
| Evaluation | Same evaluation datasets, same metrics |

The only thing that changes between runs is the attention design.

##### 2.3 Baseline models

You will train five models:

1. **Pure local attention everywhere** — window size 512. Cheapest.
2. **Pure global attention everywhere** — standard transformer. Most expensive.
3. **Fixed hybrid** — 5 local layers : 1 global layer, repeated (Gemma-style). The strong industrial baseline.
4. **Your routed model (soft)** — learned gates, both branches computed.
5. **Your routed model (hard)** — learned gates, one branch computed. The efficiency story.

If time and compute allow, add:

6. **LoGo-style replication** — if you can implement a simplified version, this strengthens your comparison. If not, cite LoGo's reported numbers and explain why exact replication is out of scope.

##### 2.4 Ablation studies

After the main comparison, run ablations that isolate the router's design choices:

| Ablation | Values tested | What it answers |
|----------|--------------|-----------------|
| Router granularity | Per-token vs per-layer vs per-head | Does finer granularity help? |
| Router temperature | τ = 1.0, 0.5, 0.1 | How sharp should the routing decision be? |
| Load-balancing weight | λ = 0.01, 0.05, 0.1 | How strongly should balance be enforced? |
| Local window size | w = 128, 256, 512, 1024 | How much local context is enough? |
| Target global fraction | 5%, 10%, 20%, 50% | What is the quality-cost trade-off curve? |
| Training data scale | 0.5B, 1B, 2B, 5B tokens | How much data does the router need to learn? |

##### 2.5 Evaluation metrics

**Prediction quality:**
- Validation loss (cross-entropy) on held-out text.
- Perplexity = e^(loss) — the standard language-modeling metric. Lower is better.
- Zero-shot accuracy on Lambada (word prediction), PIQA, HellaSwag, WinoGrande, ARC-Easy (commonsense reasoning suite).

**Long-context ability:**
- RULER benchmark (needle-in-a-haystack retrieval at 4K, 8K, 16K, 32K) — tests whether the model can retrieve information from far back in the text.
- PG-19 perplexity at 2K, 4K, 8K — tests language modeling on long documents.

**Efficiency:**
- Attention FLOPs per token (theoretical computation).
- Actual forward/backward wall-clock time per step.
- Peak GPU memory during training and inference.
- Tokens per second during generation.

**Router analysis (RQ2):**
- Distribution of gate values across token categories: rare vs frequent words, paragraph-initial vs mid-paragraph tokens, pronouns vs non-pronouns.
- Visual maps of routing decisions over documents.
- Correlation between "goes global" decisions and linguistic features.

**Length generalization (RQ4):**
- Train at 2,048; evaluate at 2,048, 4,096, 8,192.
- Compare perplexity degradation curves of routed model vs fixed hybrid vs full attention.
- Check whether routing decisions remain sensible at longer lengths.

---

---

## Part II — Structured analysis

## 1. Scope and source basis

**Scope.** This document turns the methodology into an executable experimental plan: datasets, model configurations, training procedure, run matrix, evaluation protocols, hardware, checkpointing, and contingencies. It reports no results because no experiment has been run.

**Source basis.** Part I reproduces the complete relevant source text: the early data and evaluation plan (message 87), the beginner-level training explanation (message 99), the complete project plan (message 264, Parts 3–5), and the hardware reality and implementation plan (message 334, Part 2). Part II is the structured operational plan derived from that text.

**Status.** No supervisor has approved the datasets, model size, training recipe, evaluation suite, or hardware plan. Every concrete number is either `[USER-PROVIDED]`, `[AI-SUGGESTION]`, or `[ESTABLISHED]`, and each is labeled at the point of use.

**Fidelity rule.** Part I is verbatim. Part II may recompute budgets, flag infeasible combinations, and add protocol detail, but it may not silently change a source statement. Where Part II and Part I differ, the difference is labeled.

## 2. Design overview

### 2.1 Factors and levels

| Factor | Levels | Status |
|---|---|---|
| Attention allocation | Full, local, fixed 5:1 hybrid, routed soft, routed hard | `[AI-SUGGESTION]` |
| Seed | 1–4 seeds, prioritized | `[AI-SUGGESTION]`; final count unresolved |
| Training tokens | 0.5B main; 0.25B ablations if needed | `[AI-SUGGESTION]` |
| Context length | 2,048 training; 2K/4K/8K evaluation | `[AI-SUGGESTION]` |
| Model size | ~63.6M parameters | `[AI-SUGGESTION]` inside the 50–70M range |
| Local window | 512 | `[AI-SUGGESTION]` |
| Target global fraction | 10% main; sweep for RQ3 | `[AI-SUGGESTION]`; not finalized |
| Positional encoding | RoPE | `[AI-SUGGESTION]`; not finalized |

### 2.2 What is held constant

`[AI-SUGGESTION]` Across the five main models:

- the same tokenizer and vocabulary;
- the same training corpus and token budget;
- the same sequence length and batch size in tokens;
- the same optimizer and learning-rate schedule;
- the same positional encoding;
- the same number of layers, heads, and hidden size;
- the same data order for a given seed;
- the same evaluation data and evaluation code;
- the same checkpoint-selection rule.

### 2.3 What differs

Only the attention pattern and, for routed models, the router and its auxiliary loss. The router adds a negligible number of parameters, but the models are not exactly parameter-identical. Report exact counts.

### 2.4 What the design cannot establish

`[AI-SUGGESTION]`

- It cannot establish scaling behavior beyond 63M parameters or 0.5B tokens.
- It cannot establish state-of-the-art quality.
- It cannot establish production efficiency on modern GPUs.
- It cannot establish that the router learns a universal linguistic rule.
- It cannot establish that the results transfer to other tokenizers, languages, or domains.
- It cannot establish novelty relative to LoGo or newer work without a fresh literature check.

---

## 3. Datasets

### 3.1 Pretraining corpus

`[AI-SUGGESTION]` Proposed primary corpus: a 0.5B-token sample of **FineWeb-Edu**. Proposed fallback: **C4**. Neither is finalized.

| Property | FineWeb-Edu (proposed) | C4 (fallback) | Why it matters |
|---|---|---|---|
| Source | Web pages filtered for educational quality | Cleaned Common Crawl | Domain and quality affect loss and routing |
| Size used | 0.5B tokens | 0.5B tokens | Matches the lab budget |
| License | Check HuggingFace dataset card | Check HuggingFace dataset card | Redistribution and research use |
| Tokenizer | GPT-2 BPE | GPT-2 BPE | All models must share one tokenizer |
| Language | Mostly English | Mostly English | Scope is English-only |
| Known issue | Quality filter may bias toward textbook-like text | Noisy web text; boilerplate | Routing may learn corpus artifacts |
| Availability | HuggingFace `datasets` | HuggingFace `datasets` | Download and preprocessing feasibility |

`[UNRESOLVED]` The corpus choice depends on:

- whether the lab has internet access and enough disk space;
- whether the license permits the intended use;
- whether the sample is reproducible (a fixed snapshot, not a moving dataset);
- whether the evaluation data overlaps the training sample.

`[AI-SUGGESTION]` Recommended practical choice: use a **fixed, versioned sample** of one corpus, save the list of document IDs, and do not mix corpora between models. Mixing would confound the comparison.

### 3.2 Corpus size and storage

| Item | Calculation | Approximate size |
|---|---|---|
| Training tokens | 0.5B | 500,000,000 |
| Token storage | uint16, 2 bytes/token | 1.0 GB |
| Validation tokens | 10M | 20 MB |
| Test tokens | 10M | 20 MB |
| Raw text download | Depends on corpus; often 2–10× token storage | 2–10 GB |
| Tokenizer files | GPT-2 BPE | ~1 MB |
| Checkpoints | ~1 GB each; keep 2–3 | 2–3 GB |
| Logs and analysis outputs | Small | <1 GB |

`[ESTABLISHED]` Storing tokens as 16-bit integers is standard for small language-model training. The vocabulary size (50,257) fits in 16 bits. The data loader reads fixed-length windows and converts them to the model's input format.

### 3.3 Preprocessing pipeline

`[AI-SUGGESTION]` The pipeline should be deterministic and documented:

1. **Download** the corpus snapshot. Record the dataset name, version, commit hash, and download date.
2. **Filter** obvious boilerplate if the corpus provides a filter; otherwise use the corpus as published and document the choice.
3. **Deduplicate** at the document level and, if feasible, at the paragraph level. Record the deduplication method and the fraction removed.
4. **Split** documents into train, validation, and test before tokenization. Never split within a document if it can be avoided.
5. **Tokenize** with the GPT-2 BPE tokenizer. Use the same tokenizer version for all models.
6. **Append an end-of-text token** between documents. Do not let a sequence cross document boundaries without an explicit separator.
7. **Pack** tokenized documents into fixed 2,048-token sequences for training. Decide whether to use a packing buffer that mixes documents or to pad each document separately. Packing is more efficient but changes the distribution of document boundaries.
8. **Shuffle** the training sequences with a fixed seed. Save the shuffled index or the sampler state.
9. **Hash** the final token arrays and record the hash in every run config.
10. **Sanity-check** a random sample: decode tokens back to text, verify no obvious corruption, verify the validation split is disjoint from training.

`[AI-SUGGESTION]` Recommended packing policy: concatenate documents with an end-of-text separator and cut into 2,048-token windows. This is standard and efficient. Record how many windows contain multiple documents. If the thesis analyzes paragraph-initial tokens, preserve paragraph boundary metadata separately; the packed token stream alone loses it.

### 3.4 Data order across models

`[AI-SUGGESTION]` For a given seed, all five models should see the same sequence order. This reduces variance in the comparison and makes paired seed differences meaningful. Different seeds should use different orders. The sampler state must be saved in checkpoints so a resumed run continues the same order.

`[CONTRADICTION]` If each model uses a different data order, seed-to-seed variance includes both initialization and data-order variance, making the comparison noisier. If all models use the same order for all seeds, the “seeds” only vary initialization, not data order, which understates run-to-run variance. The plan should state which convention is used. The proposed convention is: same order within a seed, different orders across seeds.

### 3.5 Validation and test splits

`[AI-SUGGESTION]`

- **Validation:** 10M tokens from held-out documents of the same corpus. Used for checkpoint selection and pilot decisions. Not used for final claims.
- **Test:** 10M tokens from a disjoint held-out set. Used once, after the protocol is frozen, for the primary language-modeling result.
- **WikiText-103 test:** external benchmark; use the standard test split.
- **PG-19 test:** external long-form benchmark; use the standard test split.
- **Downstream benchmarks:** use their official validation/test splits; do not train on them.

`[UNRESOLVED]` Whether WikiText-103 or PG-19 overlaps the pretraining corpus is unknown. Run an n-gram overlap check and report the overlap rate. If overlap is high, treat those results as contaminated and rely on the held-out split and synthetic tasks.

### 3.6 Evaluation datasets and their role

| Dataset / benchmark | Task | Size used | Metric | Role | Limitation at 63M |
|---|---|---|---|---|---|
| Held-out corpus split | Next-token prediction | 10M tokens | Loss, perplexity, bits-per-byte | Primary RQ1 metric | Same domain as training |
| WikiText-103 test | Next-token prediction | ~1M tokens | Perplexity | External reference | Possible overlap; domain shift |
| PG-19 test | Long-form next-token prediction | ~100M tokens; subset if needed | Perplexity | Long-form evaluation | Books differ from web text |
| Lambada (OpenAI) | Predict final word | ~5k examples | Accuracy | Zero-shot language modeling | Near chance at 63M? |
| PIQA | Physical commonsense | ~1.8k validation | Accuracy | Zero-shot commonsense | Weak signal at small scale |
| HellaSwag | Sentence completion | ~10k validation | Accuracy | Zero-shot commonsense | Weak signal at small scale |
| WinoGrande | Coreference / commonsense | ~1.3k validation | Accuracy | Zero-shot reasoning | Weak signal at small scale |
| ARC-Easy | Science QA | ~2.4k test | Accuracy | Zero-shot QA | Weak signal at small scale |
| ARC-Challenge | Science QA | ~1.2k test | Accuracy | Zero-shot QA | Likely near chance |
| NIAH (synthetic) | Retrieve a needle from a haystack | 100–500 per length | Exact match | Long-context retrieval | Synthetic; sensitive to prompt format |
| RULER subset | Multi-task long-context suite | 100–500 per task | Task-specific accuracy | Long-context generalization | Implementation effort; may be too hard |
| BLiMP (optional) | Grammaticality judgments | ~67k pairs | Accuracy | Linguistic competence | Not a long-context test |
| Synthetic diagnostics | Induction, copying, subject–verb agreement | Generated | Accuracy | Mechanistic signal | Not natural language |

`[AI-SUGGESTION]` At 63M parameters, most zero-shot benchmarks will be noisy or near chance. They should be reported for completeness but should not be the primary evidence. The primary evidence should be:

1. held-out loss/perplexity;
2. learning curves;
3. NIAH at controlled lengths;
4. routing statistics and interventions;
5. budget-control curves.

`[LITERATURE]` LoGo used Lambada, PIQA, HellaSwag, WinoGrande, ARC-Easy, ARC-Challenge, short-context recall tasks, and RULER. The thesis can use a subset, but it cannot compare absolute numbers directly because the model scale and token budget differ. See `literature_review.md`, Section 6.

### 3.7 Synthetic long-context tasks

`[AI-SUGGESTION]` NIAH is the most feasible long-context test at this scale:

- Generate a long context of \(L\) tokens from held-out text.
- Insert a unique fact (a “needle”) at a controlled depth and position.
- Ask the model to retrieve the fact with a fixed prompt format.
- Score exact match or substring match.
- Vary \(L \in \{2K, 4K, 8K\}\), needle depth, and needle position.
- Use at least 100 examples per condition; report confidence intervals.

`[ESTABLISHED]` NIAH is synthetic and can be gamed by surface cues. A model that succeeds on NIAH is not necessarily good at general long-context reasoning. Pair it with at least one other task if possible.

`[AI-SUGGESTION]` A second synthetic task: **multi-key retrieval**. Insert several key–value pairs and ask for one value. This tests whether global attention can select the right distant key, not just detect a repeated pattern.

`[AI-SUGGESTION]` A third synthetic task: **induction-head test**. Present a repeated random sequence and ask the model to continue the repeat. This tests a known mechanistic circuit that depends on attention. It is not a long-context test, but it is sensitive at small scale.

### 3.8 Contamination and leakage

`[AI-SUGGESTION]` Before evaluation:

- compute 13-gram overlap between each evaluation set and the training corpus;
- remove or flag evaluation examples with high overlap;
- record the overlap rate in the thesis;
- never train on validation or test data;
- never use test results to tune hyperparameters;
- keep the test set untouched until the protocol is frozen.

`[UNRESOLVED]` A full deduplication against Common Crawl is expensive. A practical compromise is 13-gram overlap on the evaluation sets, which catches many but not all leaks.

---

## 4. Model configurations

### 4.1 Shared backbone

`[AI-SUGGESTION]` The configuration below is the proposed concrete instantiation of the 50–70M parameter range. It is not final.

`[CONTRADICTION → resolved]` The project-plan source reproduced in Part I (message 264, Part 2) specifies hidden size 768, 12 attention heads, and feed-forward size 3072. That is the earlier ~125M-parameter plan. The later scale reduction to fit the lab budget produced the ~63.6M configuration below. The earlier values remain in Part I as the historical record; the table below is the current proposal. See `decision_log.md` S2, S3, C1, and C15.

| Hyperparameter | Value | Rationale |
|---|---|---|
| Architecture | Decoder-only transformer | Standard causal LM |
| Layers | 12 | Same depth as GPT-2 small |
| Hidden size | 512 | Fits 50–70M with tied embeddings |
| Heads | 8 | 64 dimensions per head |
| Feed-forward size | 2,048 | 4× hidden size |
| Activation | GELU | Standard for GPT-2-style models |
| Normalization | Pre-layer-norm | Stable training |
| Positional encoding | RoPE, base 10,000 | Proposed for length generalization; unresolved |
| Vocabulary | 50,257 | GPT-2 BPE |
| Tied embeddings | Yes | Saves ~25.7M parameters |
| Context length | 2,048 | Training length |
| Dropout | 0.0 | Standard at this scale |
| Bias | Yes | Simpler implementation |
| Parameters | ~63.6M | See `methodology.md`, Section 4.1 |

### 4.2 The five model variants

| Model ID | Name | Attention | Router | Approx. params | Training compute at 2K | Inference compute at 8K |
|---|---|---|---:|---:|---:|---:|
| B1 | Full | Causal global in all layers | No | 63.6M | Highest | Highest |
| B2 | Local | Causal window 512 in all layers | No | 63.6M | Lowest | Lowest |
| B3 | Fixed hybrid | Local except layers 6 and 12 global | No | 63.6M | Between | Between |
| B4 | Routed soft | Both branches, gate blend | Yes, ~12k params | 63.57M | Higher than full | Higher than full |
| B5 | Routed hard | One branch per token | Yes, ~12k params | 63.57M | Between, depends on global fraction | Between |

`[AI-SUGGESTION]` The router parameter count assumes one 2×512 linear layer per layer, shared across heads, with bias: \(12 \times (2 \times 512 + 2) = 12{,}312\) parameters. A per-head router would add \(12 \times 8 \times (2 \times 512 + 2) = 98{,}496\) parameters. Both are negligible relative to 63.6M.

`[AI-SUGGESTION]` In the main design, the local and global branches share the same QKV and output projections and differ only in the attention mask. This keeps the comparison minimal and makes the branches identical for \(t < w\). A separate-projection variant is an optional ablation; it adds parameters and changes the identifiability argument in `methodology.md`, Section 4.5.

### 4.3 Fixed hybrid placement

`[AI-SUGGESTION]` Proposed: global attention in layers 6 and 12 (1-indexed), local attention in layers 1–5 and 7–11. This gives 10 local layers and 2 global layers, a 5:1 ratio.

`[UNRESOLVED]` Alternative placements:

- global at layers 1 and 7 (early global access);
- global at layers 3 and 9 (spread out);
- global at the last two layers (common in some hybrid recipes);
- interleaved local/global within a layer rather than across layers.

The placement can affect quality and should be justified or ablated. The conversation did not settle it.

### 4.4 Router configuration

`[AI-SUGGESTION]`

| Setting | Proposed value | Notes |
|---|---|---|
| Input | Pre-attention hidden state \(h_t\) | Query-side decision |
| Parameters | \(W_r \in \mathbb{R}^{2 \times 512}\), \(b_r \in \mathbb{R}^2\) | Shared across heads |
| Initialization | Zero | Initial gates 0.5/0.5 |
| Temperature | 1.0 | Anneal for Gumbel if used |
| Soft routing | Gate-weighted blend of both branches | Differentiable |
| Hard routing | Argmax branch; STE or Gumbel | Not finalized |
| Load-balancing loss | \((\hat{f} - 0.10)^2\) | Not finalized |
| Loss weight \(\lambda\) | 0.01–0.1 | Pilot sweep |
| Global fraction count | Tokens with \(t \ge 512\) only | Early tokens are unidentifiable |

### 4.5 Positional encoding

`[AI-SUGGESTION]` RoPE is proposed because learned absolute position embeddings cannot represent positions beyond the training length. However, RoPE does not guarantee length generalization either. The choice affects RQ4 and must be fixed before the main runs.

`[UNRESOLVED]` Alternatives:

- **Learned absolute positions (GPT-2 style):** simple, but cannot extrapolate beyond 2,048. RQ4 would be uninterpretable.
- **RoPE:** relative, widely used, some extrapolation ability, but quality often degrades beyond the trained range.
- **ALiBi:** linear distance bias, designed for extrapolation, but less standard in GPT-style codebases.
- **No positional encoding:** not viable for this comparison.

`[AI-SUGGESTION]` If the codebase already supports RoPE, use it. If not, implementing RoPE correctly is a small but non-trivial task; a bug here can invalidate RQ4. Add a unit test that checks the relative-position property.

### 4.6 Tokenizer

`[AI-SUGGESTION]` GPT-2 BPE with 50,257 tokens is proposed because it is standard, available, and matches many small-model baselines.

`[UNRESOLVED]` Alternatives:

- Llama-style BPE (larger vocabulary, different token boundaries);
- a custom BPE trained on the corpus (changes vocabulary size and comparability);
- WordPiece (less common for decoder-only LMs).

The tokenizer must be fixed before tokenizing the corpus. Changing it later invalidates the data pipeline and all perplexity comparisons.

---

## 5. Training procedure

### 5.1 Training objective

`[AI-SUGGESTION]`

\[
L = L_{\text{LM}} + \lambda L_{\text{balance}}
\]

- \(L_{\text{LM}}\): next-token cross-entropy.
- \(L_{\text{balance}}\): squared deviation of the realized global fraction from the target, or a Switch-style alternative.
- \(\lambda\): 0.01–0.1, tuned in the pilot.

For full, local, and fixed hybrid models, \(\lambda = 0\) and there is no router.

### 5.2 Optimizer and schedule

`[AI-SUGGESTION]` Proposed shared recipe:

| Hyperparameter | Value |
|---|---|
| Optimizer | AdamW |
| \(\beta_1\) | 0.9 |
| \(\beta_2\) | 0.95 |
| \(\epsilon\) | \(1\times10^{-8}\) |
| Weight decay | 0.1 |
| Peak learning rate | \(3\times10^{-4}\) |
| Warmup | 100–200 steps |
| Decay | Cosine to 10% of peak |
| Gradient clipping | 1.0 |
| Batch size | 131,072 tokens/step |
| Micro-batch | 8 sequences |
| Gradient accumulation | 8 |
| Sequence length | 2,048 |
| Training tokens | 500,000,000 |
| Optimizer steps | ~3,815 |
| Precision | bf16 on lab GPU; fp16/fp32 at home |
| Gradient checkpointing | Off if memory allows |

`[ESTABLISHED]` The number of steps is \(500{,}000{,}000 / 131{,}072 \approx 3{,}815\). If the batch size changes, the step count and warmup must be recalculated.

### 5.3 Learning-rate schedule

`[AI-SUGGESTION]`

- Linear warmup from 0 to peak over 100–200 steps.
- Cosine decay from peak to 10% of peak over the remaining steps.
- No restarts.
- The same schedule in step units for all models. Because all models see the same tokens per step, the schedules are comparable.

`[UNRESOLVED]` Whether the peak learning rate should be tuned on the full-attention model first is not decided. A short pilot at 50M tokens can compare 1e-4, 3e-4, and 6e-4. If the budget is too tight, use 3e-4 for all and document the limitation.

### 5.4 Batch size and memory

`[AI-SUGGESTION]` At 63.6M parameters and 2,048 tokens:

- Model and optimizer state: roughly 1.0–1.5 GB in mixed precision with AdamW.
- Activations: depend on micro-batch and gradient checkpointing; likely 2–6 GB at micro-batch 8.
- Total: likely under 10 GB, so micro-batch 8–16 should fit on a 12 GB RTX 3060.
- If memory is tight, reduce micro-batch and increase accumulation; keep the global batch at 131k tokens.
- If memory is still tight, enable gradient checkpointing; measure the throughput cost.

`[ESTABLISHED]` The global batch in tokens is what matters for optimization; the micro-batch is a memory knob. Changing micro-batch while keeping the global batch constant should not change the optimization trajectory much, but floating-point details can differ.

### 5.5 Precision and hardware differences

`[AI-SUGGESTION]`

- Lab RTX 3060: bf16 mixed precision, SDPA, TF32 enabled if available.
- Home GTX 1660: fp32 or fp16 with loss scaling; no bf16; SDPA falls back to a memory-efficient backend; no FlashAttention.
- The home GPU is for correctness and small pilots, not for the main runs.
- A run trained on the lab GPU must not be mixed with a run trained at home in the same comparison.

`[UNRESOLVED]` The exact GTX 1660 model (6 GB vs 3 GB, Ti/Super variants) is not verified. The lab RTX 3060 specification was stated earlier but not re-verified.

### 5.6 Checkpointing and resume

`[AI-SUGGESTION]` Save every 30 minutes and at the end of training. Keep:

- the last two checkpoints;
- the best-validation checkpoint;
- a small metadata JSON for each.

Checkpoint contents:

- model state dict;
- optimizer state dict;
- scheduler state;
- step and tokens seen;
- RNG states;
- data sampler position;
- config and git hash;
- validation history;
- routing statistics.

`[AI-SUGGESTION]` Test resume before the lab sprint:

1. start a 100-step run;
2. kill it at step 50;
3. resume from the checkpoint;
4. verify the loss curve continues smoothly and the data order matches a non-interrupted run.

`[ESTABLISHED]` A checkpoint that does not restore the optimizer and RNG states is not a true resume; it is a warm start. The thesis should not confuse the two.

### 5.7 Logging

`[AI-SUGGESTION]` Log every 10 steps:

- training loss;
- learning rate;
- gradient norm;
- tokens per second;
- GPU memory;
- global fraction per layer (routed models);
- gate mean/std/entropy (routed models);
- balancing loss (routed models).

Log validation loss every 250–500 steps or every 0.05B tokens. Save logs as JSONL/CSV so they can be analyzed without a running server. If using Weights & Biases, enable offline mode; the lab may not have internet.

### 5.8 Run selection and stopping

`[AI-SUGGESTION]`

- Train every model for the full token budget; do not early-stop on validation loss, because that would give different models different amounts of data.
- Report both the final checkpoint and the best-validation checkpoint. The final checkpoint is the primary result; the best-validation checkpoint is secondary.
- Stop a run early only if it diverges or collapses, and record the reason.
- Do not discard a run because its result is inconvenient.

---

## 6. Run matrix and GPU-hour budget

### 6.1 Throughput assumptions

`[AI-SUGGESTION]` The RTX 3060 has a theoretical fp16 tensor throughput of about 25.6 TFLOPS, but real training throughput is much lower. The plan uses three scenarios:

| Scenario | Effective throughput | 0.5B-token run time |
|---|---:|---:|
| Slow | 3 TFLOPS | ~19 hours |
| Base | 5 TFLOPS | ~11 hours |
| Fast | 8 TFLOPS | ~7 hours |

`[ESTABLISHED]` These are planning estimates, not measurements. The pilot must measure tokens per second on the actual lab GPU with the actual model and batch size. A 2× error in throughput changes the entire schedule.

### 6.2 Main runs

`[AI-SUGGESTION]` One seed for each of the five models is the minimum viable comparison.

| Run ID | Model | Seed | Tokens | Purpose | Priority | Slow (h) | Base (h) | Fast (h) |
|---|---|---|---:|---|---:|---:|---:|---:|
| M1 | Full | 1 | 0.5B | Quality upper bound | Must | 19 | 11 | 7 |
| M2 | Local | 1 | 0.5B | Cheap lower bound | Must | 19 | 11 | 7 |
| M3 | Fixed hybrid | 1 | 0.5B | Layer-level baseline | Must | 19 | 11 | 7 |
| M4 | Routed hard | 1 | 0.5B | Primary proposed model | Must | 19 | 11 | 7 |
| M5 | Routed soft | 1 | 0.5B | Differentiable reference | Should | 19 | 11 | 7 |
| **Total** | | | **2.5B token-passes** | | | **95** | **55** | **35** |

`[AI-SUGGESTION]` “2.5B token-passes” means five runs each process 0.5B tokens; the same unique 0.5B-token corpus is reused across models. It is not 2.5B unique training tokens.

### 6.3 Extra seeds

`[AI-SUGGESTION]` If the base scenario holds, add seeds in this order:

| Run ID | Model | Seed | Why | Priority | Base hours |
|---|---|---|---:|---|---:|
| M1-s2 | Full | 2 | Estimate seed variance for the upper bound | High | 11 |
| M4-s2 | Routed hard | 2 | Estimate seed variance for the primary model | High | 11 |
| M3-s2 | Fixed hybrid | 2 | Compare the main baseline across seeds | Medium | 11 |
| M4-s3 | Routed hard | 3 | Third seed for the primary model | Medium | 11 |
| M2-s2 | Local | 2 | Lower-bound variance | Low | 11 |
| M5-s2 | Routed soft | 2 | Soft-routing variance | Low | 11 |

`[CONTRADICTION]` The conversation proposed “2–4 seeds” for the main comparison **and** “2–4 ablation groups” within 90–140 GPU hours. The arithmetic does not fit if each run is 11–19 hours:

- 5 models × 2 seeds = 10 runs = 110–190 hours at 0.5B tokens per run.
- Add 2 full-length ablations = 132–228 hours; if the ablations are shortened to 0.25B, add 11–19 hours instead, for 121–209 hours.
- Add 4 full-length ablations = 154–266 hours; if shortened to 0.25B, add 22–38 hours, for 132–228 hours.

At fast throughput, the Base run matrix fits comfortably (56 hours). At base throughput it also fits (88 hours). At slow throughput it does not (152 hours), and even the Lean matrix is near the limit (105 hours). The plan must be prioritized, not treated as a fixed matrix.

### 6.4 Ablation runs

`[AI-SUGGESTION]` Ablations at 0.25B tokens cost roughly half a main run. They are not directly comparable to main runs at 0.5B tokens unless the main models are also evaluated at 0.25B tokens (which they can be, from their learning curves).

| Run ID | Factor | Level | Tokens | Base hours | Priority |
|---|---|---|---:|---:|---:|
| A1 | Balancing | No auxiliary loss | 0.25B | 5.5 | High |
| A2 | Target global fraction | 25% | 0.25B | 5.5 | High |
| A3 | Local window | 128 | 0.25B | 5.5 | Medium |
| A4 | Router granularity | Per-head | 0.25B | 5.5 | Medium |
| A5 | Gradient estimator | Gumbel vs STE | 0.25B | 5.5 | Medium |
| A6 | Positional encoding | ALiBi or learned absolute | 0.25B | 5.5 | High for RQ4 |

### 6.5 Three budget scenarios

`[AI-SUGGESTION]`

| Scenario | Runs | Slow hours | Base hours | Fast hours | What is lost |
|---|---|---:|---:|---:|---|
| **Lean** | 5 main × 1 seed + 1 ablation (0.25B) | 105 | 61 | 39 | No seed variance, minimal ablations |
| **Base** | 5 main × 1 seed + 2 extra seeds + 2 ablations (0.25B) | 152 | 88 | 56 | Limited seed variance; 2 ablations |
| **Full** | 5 main × 2 seeds + 4 ablations (0.25B) | 228 | 132 | 84 | Near the top of the base budget; over budget in the slow scenario |
| **Over budget** | 5 main × 3 seeds + 4 ablations (0.25B) | 323 | 187 | 119 | Only the fast scenario fits |

`[CONTRADICTION]` The “Full” scenario at 2 seeds and 4 ablations is 228 hours in the slow scenario and 132 hours in the base scenario. It is over budget at slow throughput and near the top of the 90–140 hour budget at base throughput. The plan is feasible only if throughput is at least ~5 TFLOPS and the run count is kept near the “Base” scenario. The pilot must decide which scenario is real.

### 6.6 Run order and gating

`[AI-SUGGESTION]` Run in this order:

1. **M1 Full** — establishes the quality upper bound and validates the training recipe.
2. **M2 Local** — establishes the cheap lower bound.
3. **M3 Fixed hybrid** — establishes the layer-level baseline.
4. **M4 Routed hard** — the primary proposed model.
5. **M5 Routed soft** — the differentiable reference, if time allows.
6. **M1-s2, M4-s2** — seed variance for the primary contrast.
7. **A1, A2** — the highest-priority ablations.
8. **M3-s2, M4-s3** — additional seeds.
9. **A3–A6** — only if time remains.

Gates:

- **Gate 1:** M1 completes without divergence and its loss is plausible for the data and scale.
- **Gate 2:** M4 shows non-degenerate routing (not all-global or all-local) by the end of training.
- **Gate 3:** measured throughput is within 30% of the planning estimate; otherwise revise the run count.
- **Gate 4:** at least the 5 main runs are complete before starting ablations.
- **Gate 5:** if only 2 weeks of lab time remain, stop after M1–M4 and use the home GPU for evaluation.

### 6.7 What to cut first

`[AI-SUGGESTION]` In order:

1. Routed soft (M5) — it is expensive and not an efficiency model.
2. Extra seeds beyond M1-s2 and M4-s2.
3. Ablations A3–A6.
4. Ablation A2.
5. Reduce the token budget from 0.5B to 0.3B for all remaining runs — but only if all models are reduced together.

Do **not** cut the full-attention, local, fixed-hybrid, and routed-hard main runs. Without them, RQ1 cannot be answered.

### 6.8 What to do if a run fails

`[AI-SUGGESTION]`

- **Divergence:** restore the last stable checkpoint, lower the learning rate or increase warmup, document the change, and rerun. If it fails again, report the failure.
- **Router collapse:** increase \(\lambda\), change initialization, or use progressive masking. Document the intervention; it is part of the method.
- **OOM:** reduce micro-batch, enable gradient checkpointing, or reduce sequence length for the pilot only. Do not change the main-run sequence length without changing all models.
- **NaN loss:** check precision, gradient clipping, and the attention mask. On the GTX 1660, fp16 overflow is a common cause.
- **Slow throughput:** reduce the token budget for all models equally, or cut runs. Do not let one model train on more tokens than another.

---

## 7. Evaluation matrix

### 7.1 RQ-to-evaluation mapping

| RQ | Evaluation | Data | Metric | When | Where |
|---|---|---|---|---|---|
| RQ1 | Validation loss/perplexity | Held-out corpus, WikiText-103, PG-19 | Loss, perplexity, bits-per-byte | After each run | Home GPU |
| RQ1 | Learning curves | Training logs | Loss vs tokens, loss vs FLOPs | During/after training | Home |
| RQ1 | Zero-shot suite | Lambada, PIQA, HellaSwag, WinoGrande, ARC | Accuracy | After main runs | Home |
| RQ1 | Efficiency | Synthetic sequences at 2K/4K/8K/16K | FLOPs, latency, memory | After main runs | Lab and home |
| RQ2 | Routing statistics | Held-out analysis corpus | Global fraction by category, layer, position | After main runs | Home |
| RQ2 | Attention distance | Held-out analysis corpus | Attention mass beyond window | After main runs | Home |
| RQ2 | Causal intervention | Sample of tokens | Loss change under forced routing | After main runs | Home |
| RQ3 | Budget sweep | Held-out corpus, NIAH | Loss/perplexity vs \(p\), accuracy vs \(p\) | After main runs | Home |
| RQ3 | Random/layer-level comparison | Same | Quality–compute curves | After main runs | Home |
| RQ4 | Length generalization | Held-out corpus, NIAH | Perplexity and accuracy at 2K/4K/8K | After main runs | Home |
| RQ4 | Routing vs position | Held-out corpus | Global fraction and entropy vs position | After main runs | Home |

### 7.2 Language-modeling evaluation protocol

`[AI-SUGGESTION]` Use a fixed protocol for every model:

1. Concatenate the evaluation text with an end-of-text separator.
2. Tokenize with the same tokenizer used for training.
3. Compute loss over all predicted tokens, excluding the first token of each window if the implementation requires a prompt.
4. For sequences longer than 2,048, use a sliding window with a fixed stride (for example 1,024) and average the loss over tokens that have enough context.
5. Report loss, perplexity, and bits-per-byte.
6. Report the number of tokens and the number of windows.
7. Use the same protocol for every model; do not tune the stride per model.

`[ESTABLISHED]` Perplexity is \(\exp(\text{mean cross-entropy})\). Bits-per-byte is \(\text{loss} / (\ln 2 \times \text{bytes per token})\). Bits-per-byte is comparable across tokenizers; perplexity is not.

### 7.3 Zero-shot evaluation protocol

`[AI-SUGGESTION]`

- Use a pinned version of EleutherAI's `lm-evaluation-harness` or an equivalent fixed harness.
- Use the same prompt format, number of shots (0), and scoring method for every model.
- Report accuracy with a binomial confidence interval.
- Report the number of examples and any skipped examples.
- Do not compare absolute numbers with LoGo or other papers unless the harness, prompt, and model scale match.
- Treat near-chance results as uninformative, not as evidence for or against routing.

`[UNRESOLVED]` Whether the harness supports the chosen model architecture and tokenizer out of the box is unknown. A small adapter may be needed.

### 7.4 Long-context evaluation protocol

`[AI-SUGGESTION]`

**NIAH:**

- Context lengths: 2,048, 4,096, 8,192.
- Needle depth: 10%, 25%, 50%, 75%, 90% of the context.
- Needle position: random, with a fixed seed set.
- Number of examples: at least 100 per length/depth cell if time allows; 50 minimum.
- Prompt: a fixed template with the question after the context.
- Metric: exact match or substring match, reported separately.
- Also report the model's answer length and whether it refused or repeated the prompt.

**RULER subset (optional):**

- Use the official repository and a fixed subset of tasks (for example single-needle, multi-needle, variable tracking).
- Follow the official prompt format and metric.
- Report which tasks were omitted and why.
- Do not claim full RULER coverage if only a subset is run.

`[LITERATURE]` RULER is used by LoGo, NSA, MoBA, TCA, and CCA according to the compiled file. It is the standard long-context benchmark in this literature, but it is computationally expensive and may be too hard at 63M. See `literature_review.md`.

### 7.5 Routing analysis protocol

`[AI-SUGGESTION]`

1. Select a held-out analysis corpus of 1–5M tokens, disjoint from training and validation.
2. Run the model with routing logging enabled; do not compute gradients.
3. For each token and layer, save the gate values and the chosen branch.
4. Join with token metadata: position, frequency rank, POS, NER, paragraph boundary, pronoun list.
5. Compute category means and confidence intervals, clustered by document.
6. Fit a logistic regression or mixed-effects model with controls for position and log frequency.
7. Repeat for each seed; report whether the category effects are consistent.
8. Run the forced-routing intervention on a sample of at least 10,000 tokens.
9. Measure attention mass beyond the window for global tokens.
10. Save the analysis tables and scripts; every figure must be reproducible.

`[UNRESOLVED]` The exact metadata tools (spaCy model version, frequency list, paragraph detection) are not chosen. Pin versions and record them.

### 7.6 Budget-control protocol

`[AI-SUGGESTION]`

1. Choose a trained routed checkpoint.
2. For each evaluation sequence, compute the global gate for every token and layer.
3. For each budget \(p \in \{0, 1, 5, 10, 16.7, 25, 50, 100\}\), select the top \(p\)% of eligible tokens per layer and force the rest to local.
4. Compute loss/perplexity and NIAH accuracy.
5. Measure FLOPs analytically and wall-clock with the actual mask.
6. Compare with random selection at the same \(p\), fixed hybrid at the same average global fraction, and the unconstrained model.
7. Plot quality vs \(p\), quality vs FLOPs, and quality vs latency.
8. Repeat for at least two seeds if available.

`[AI-SUGGESTION]` Eligible tokens are those with \(t \ge 512\). For \(t < 512\), the branches are identical, so including them in the budget dilutes the intervention.

`[CONTRADICTION]` A budget expressed as “10% of tokens” is not the same as “10% of attention FLOPs” or “10% of wall-clock time.” Global tokens at late positions cost more than global tokens at early positions. The thesis must define the budget precisely and report the realized compute.

### 7.7 Length-generalization protocol

`[AI-SUGGESTION]`

1. Use the same checkpoint trained at 2,048 tokens.
2. Evaluate at 2,048, 4,096, and 8,192 tokens with the sliding-window protocol.
3. Do not apply position interpolation, YaRN, fine-tuning, or any extension method.
4. Report loss/perplexity at each length and the ratio to the 2K result.
5. Run NIAH at each length.
6. Log routing statistics versus position at each length.
7. Compare all five models on the same protocol.
8. If the positional encoding cannot represent longer positions, report that as the explanation and do not attribute the degradation to routing.

`[UNRESOLVED]` Whether 8,192 is a fair test for a 2,048-trained RoPE model is unknown. The result may be a null result for all models. That is still informative if reported clearly.

### 7.8 Efficiency measurement protocol

`[AI-SUGGESTION]`

**Training efficiency:**

- Measure tokens per second over at least 100 steps after a 20-step warm-up.
- Report the median and interquartile range.
- Record batch size, sequence length, precision, gradient checkpointing, and GPU model.
- Compute analytical FLOPs from the model config and compare with measured throughput.

**Inference efficiency:**

- Measure prefill latency at 2K, 4K, 8K, 16K.
- Measure decode latency per token for at least 32 generated tokens.
- Measure with batch size 1 and, if possible, batch size 8.
- Report peak memory.
- Use CUDA events or `torch.cuda.synchronize` around the timed region.
- Warm up the GPU before timing.
- Report whether the implementation computes both branches and masks, or truly skips the unselected branch.

`[ESTABLISHED]` A dense mask that zeros out attention weights does not save wall-clock time if the full matrix is still computed. Many “sparse” implementations only save FLOPs on paper. The thesis must measure the actual kernel behavior.

### 7.9 Statistical analysis plan

`[AI-SUGGESTION]`

| Comparison | Unit | Method | Report |
|---|---|---|---|
| Final validation loss, routed vs full | Run (seed) | Paired difference if same seeds; otherwise mean ± range | Seed-level points, difference, CI |
| Final validation loss, routed vs fixed hybrid | Run | Same | Same |
| Perplexity on WikiText/PG-19 | Evaluation window | Bootstrap CI clustered by document | Mean, CI |
| Zero-shot accuracy | Example | Binomial CI | Accuracy, CI, n |
| Routing category means | Token/document | Cluster bootstrap by document | Mean, CI |
| Budget curve | Sequence | Bootstrap over sequences | Curve with CI band |
| Length degradation | Sequence | Bootstrap over sequences | Ratio and CI |

`[AI-SUGGESTION]` With 2–4 seeds, do not use a t-test as the primary evidence. Report the individual points and the range. A paired difference is more informative than a pooled standard deviation.

### 7.10 Evaluation order and time

`[AI-SUGGESTION]`

1. Validation loss on the held-out corpus (fast).
2. WikiText-103 and PG-19 perplexity (moderate).
3. Routing statistics (moderate; requires logging).
4. NIAH at 2K/4K/8K (slow; generation).
5. Zero-shot suite (slow; many examples).
6. Budget sweep (slow; many forward passes).
7. Length generalization (slow; long sequences).
8. Efficiency measurements (moderate; depends on hardware).

`[AI-SUGGESTION]` Run the fast evaluations first. If time runs out, the thesis still has the primary quality result. Do not start with the slowest benchmark.

---

## 8. Hardware and environment plan

### 8.1 Home PC

`[USER-PROVIDED]` The researcher has a home PC with a GTX 1660 and 16 GB RAM. The exact VRAM is assumed to be 6 GB but has not been verified.

`[AI-SUGGESTION]` Use the home PC for:

- code development and unit tests;
- data download, preprocessing, and tokenization;
- tiny-scale pilot runs (for example 5–20M parameters, 512–1,024 context);
- correctness checks and overfit-a-tiny-batch tests;
- post-training evaluation, analysis, and plotting;
- writing and figure generation.

Do not use the home PC for the main 63M/0.5B runs. It would take too long and may not fit the model at 2,048 tokens with the desired batch size.

`[ESTABLISHED]` The GTX 1660 is Turing-generation: no bf16, no FlashAttention kernel, and no tensor cores. fp16 may work but can be unstable; fp32 is safer. SDPA will use a memory-efficient backend, not the FlashAttention kernel.

### 8.2 Lab PC

`[USER-PROVIDED]` The researcher stated earlier that the lab PC has an RTX 3060 with 12 GB VRAM and 32 GB RAM. This was not re-verified in the latest hardware message.

`[AI-SUGGESTION]` Use the lab PC only for main training runs. Do all code, data, and evaluation work at home so lab time is not spent debugging.

`[ESTABLISHED]` The RTX 3060 is Ampere-generation: bf16, tensor cores, and SDPA/FlashAttention-style kernels are available. 12 GB VRAM is enough for a 63M model at 2,048 tokens with a micro-batch of 8–16, depending on activation memory.

### 8.3 Lab time budget

`[USER-PROVIDED]` Approximately 6–7 hours per day, 5 days per week, for 3–4 weeks. That is roughly 90–140 GPU hours.

`[AI-SUGGESTION]` Reserve:

- 10% for setup, sanity checks, and resume tests;
- 70% for main runs;
- 15% for extra seeds and ablations;
- 5% buffer.

If the lab PC is shared or unavailable on some days, the buffer is not enough. The plan should identify a remote-access or checkpoint-transfer strategy.

### 8.4 Storage and transfer

`[AI-SUGGESTION]`

- Keep the tokenized dataset and checkpoints on an external SSD or cloud drive.
- Checkpoints are ~1 GB each; a 64 GB drive is enough for the dataset and several checkpoints.
- Transfer checkpoints home for evaluation; do not rely on the lab PC persisting between sessions.
- Verify the checksum after every transfer.

### 8.5 Software environment

`[AI-SUGGESTION]` Proposed stack:

| Component | Proposed version | Notes |
|---|---|---|
| Python | 3.10 or 3.11 | Match PyTorch support |
| PyTorch | 2.x with CUDA | Pin the exact version |
| CUDA | 12.x | Match the PyTorch build and driver |
| NumPy | 1.26+ | Pin |
| `datasets` | Latest compatible | For corpus download |
| `transformers` | Latest compatible | For GPT-2 tokenizer only |
| `tokenizers` | Latest compatible | BPE |
| `lm-evaluation-harness` | Pinned commit | Zero-shot evaluation |
| spaCy | 3.x with `en_core_web_sm` | POS/NER for routing analysis |
| pandas, matplotlib | Latest compatible | Analysis and figures |
| Weights & Biases | Optional, offline | Logging |
| Git | Any | Version control |

`[UNRESOLVED]` Whether the lab PC has internet access, admin rights, and permission to install packages is unknown. If not, the environment must be prepared in advance and transferred.

### 8.6 Environment reproducibility

`[AI-SUGGESTION]`

- Create a virtual environment or conda environment.
- Freeze `pip freeze` into `requirements.txt`.
- Record the CUDA and driver versions.
- Record the GPU model and memory.
- Record the git commit hash.
- Use a config file for every run; do not rely on command-line defaults.
- Store the config alongside the checkpoint.

---

## 9. Checkpointing, resume, and failure recovery

### 9.1 Checkpoint schedule

`[AI-SUGGESTION]`

- Every 30 minutes of wall-clock training.
- At the end of every epoch-equivalent or every 0.1B tokens, whichever comes first.
- At the end of training.
- Before any planned intervention (learning-rate change, code change, restart).

### 9.2 Checkpoint contents

`[AI-SUGGESTION]`

```
checkpoint_step_00001234/
  model.pt
  optimizer.pt
  scheduler.pt
  rng_state.pkl
  sampler_state.json
  config.yaml
  metadata.json
  routing_stats.json
```

`metadata.json` should include:

- step, tokens seen, wall-clock time;
- git commit;
- dataset hash;
- tokenizer hash;
- GPU model;
- PyTorch and CUDA versions;
- validation loss history;
- any intervention notes.

### 9.3 Resume test

`[AI-SUGGESTION]` Before the lab sprint:

1. Run 100 steps.
2. Kill the process at step 50.
3. Resume from the checkpoint.
4. Compare the loss at steps 51–100 with a non-interrupted run.
5. Compare the data order.
6. Compare the optimizer state.

If the loss curves diverge, the resume is not correct. Fix it before training anything important.

### 9.4 Failure recovery

`[AI-SUGGESTION]`

- If the lab PC crashes, restore the last checkpoint from the external drive.
- If a checkpoint is corrupted, fall back to the previous one.
- If the data loader is out of sync, restart from the last checkpoint and verify the sampler state.
- If the GPU overheats or throttles, reduce the micro-batch or improve cooling; record the throughput change.
- If the lab is closed unexpectedly, the checkpoint is the only protection. Save often.

---

## 10. Contingency plans

| Trigger | Response | Impact on the thesis |
|---|---|---|
| Lab access reduced to 2 weeks | Run full, local, fixed hybrid, routed hard only; skip soft and ablations | RQ1 still answerable; RQ2–RQ4 reduced |
| Lab access reduced to 1 week | Run full and routed hard; use home GPU for smaller local/hybrid runs | Weak comparison; document as limitation |
| Throughput < 3 TFLOPS | Reduce token budget to 0.3B for all models, or reduce model to 50M | Less undertrained? No, fewer tokens; weaker results |
| OOM at 2,048 | Reduce micro-batch, enable gradient checkpointing, keep global batch | Throughput may drop |
| Router collapses to global | Increase \(\lambda\), change init, use progressive masking | Adds a design change; document |
| Router collapses to local | Decrease \(\lambda\), increase target, check gradient flow | Quality may drop |
| Hard routing unstable | Use soft routing + STE, or Gumbel; compare | Changes the primary model |
| Hard routing shows no wall-clock speedup | Report FLOPs only; frame as quality/analysis study | Weakens efficiency claim |
| No bf16 on lab GPU | Use fp16 + loss scaling; watch overflow | Stability risk |
| Data download fails | Use C4 fallback or a smaller local corpus | Domain shift; document |
| Evaluation too slow at home | Subset the zero-shot suite; prioritize NIAH and perplexity | Less downstream evidence |
| Results are null | Report honestly; analyze why; emphasize the controlled design | Thesis still valid if well-executed |
| A newer paper subsumes the work | Add it to related work; reposition; do not ignore it | Novelty risk |

---

## 11. Reproducibility checklist

`[AI-SUGGESTION]`

- [ ] Code in git with a clean commit for every run.
- [ ] Config file for every run.
- [ ] Dataset version, hash, and preprocessing script saved.
- [ ] Tokenizer version saved.
- [ ] Python, PyTorch, CUDA, and driver versions saved.
- [ ] GPU model and memory saved.
- [ ] Seeds saved.
- [ ] Data order and sampler state saved.
- [ ] Checkpoints saved with optimizer and scheduler state.
- [ ] Training logs saved in a machine-readable format.
- [ ] Evaluation commands and harness version saved.
- [ ] Analysis scripts generate every figure and table.
- [ ] Failed runs recorded.
- [ ] README with reproduction instructions.
- [ ] License and AI-assistance disclosure checked.

---

## 12. What is still unspecified

`[UNRESOLVED]` Before the main runs, the following must be decided:

1. Pretraining corpus (FineWeb-Edu vs C4 vs other).
2. Tokenizer (GPT-2 vs other).
3. Positional encoding (RoPE vs learned absolute vs ALiBi).
4. Training length (2,048 vs 4,096).
5. Primary routing mode (soft vs hard).
6. Hard-routing gradient estimator (STE vs Gumbel).
7. Balancing mechanism and target global fraction.
8. Local window size.
9. Seed count and run matrix.
10. Ablation set.
11. Compute-matching procedure.
12. Non-inferiority margin.
13. Evaluation suite and harness version.
14. Lab PC exact specifications and software permissions.
15. Data license and code-release policy.
16. Whether the thesis program accepts an empirical study without a novel mechanism.

These are tracked in `open_questions.md`; the decision history is in `decision_log.md`.

---

## 13. One-page execution checklist

`[AI-SUGGESTION]` This is the operational summary, not an approval to start.

**Before any code:**

- [ ] Supervisor approves the topic and the empirical-study framing.
- [ ] Thesis level, deadline, format, and AI policy confirmed.
- [ ] Lab PC specs and access confirmed.
- [ ] Data license confirmed.
- [ ] Literature verification started.

**Before training:**

- [ ] Tokenizer and corpus fixed.
- [ ] Data tokenized, hashed, and split.
- [ ] Full, local, and fixed-hybrid models implemented and tested.
- [ ] Router implemented and tested.
- [ ] Causal mask tests pass (no future leakage).
- [ ] Local attention equals full attention for \(t < 512\).
- [ ] Router gates sum to 1; hard routing matches argmax.
- [ ] Router gradients are nonzero.
- [ ] Tiny overfit test passes.
- [ ] Checkpoint resume test passes.
- [ ] Throughput and memory measured on the lab GPU.
- [ ] Run matrix and budget frozen.

**During training:**

- [ ] Log every 10 steps.
- [ ] Validate every 250–500 steps.
- [ ] Checkpoint every 30 minutes.
- [ ] Monitor routing collapse.
- [ ] Record interventions.
- [ ] Transfer checkpoints home.

**After training:**

- [ ] Evaluate all models on the same protocol.
- [ ] Run routing analysis and interventions.
- [ ] Run budget sweep and length generalization.
- [ ] Measure efficiency.
- [ ] Report all runs, including failures.
- [ ] Freeze the analysis before writing conclusions.

**Before submission:**

- [ ] Verify every citation and number.
- [ ] Reproduce every figure from scripts.
- [ ] Check the data and code licenses.
- [ ] Disclose AI assistance.
- [ ] Archive code, configs, and logs.

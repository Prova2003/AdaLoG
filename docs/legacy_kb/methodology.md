# Methodology — Proposed Research Methodology

**Project:** Dynamic Local–Global Attention for Transformer Language Models
**Document status:** Planning only. No code has been written and no training has started.
**Basis:** The discussions archived in `conversation_archive.md`, the concepts in `research_foundations.md`, and the papers in `literature_review.md`.
**Supervisor instructions recorded in the conversation:** **None.** No supervisor has approved the topic, the research questions, the scale, the datasets, the evaluation plan, or the novelty framing. Every design choice below is therefore either a researcher constraint, an established technical fact, a literature claim, or an AI proposal.
**Labeling:** `[ESTABLISHED]`, `[USER-PROVIDED]`, `[LITERATURE]`, `[AI-SUGGESTION]`, `[UNRESOLVED]`, `[SUPERSEDED]`, `[CONTRADICTION]`. Definitions are in `conversation_archive.md`.

**Document structure.** Part I reproduces the complete relevant source text verbatim from `conversation_archive.md`. Part II is the structured analysis. Part I is the historical record and is not rewritten; Part II may correct arithmetic, flag contradictions, and add structure, and every such intervention is labeled.

**Fidelity note.** Source headings were nested two Markdown levels deeper so that the document hierarchy stays readable. No wording, punctuation, ordering, or typo in the source text was changed. Code blocks and formulas are untouched.

---

## Part I — Complete source text

This part contains the full source of the proposed methodology: the researcher's original topic statement, the first architecture and training proposal, the router and switching explanations, the beginner-level training treatment, both proposal drafts, and the complete LoGo comparison, and the project-plan methodology section. Nothing is condensed.

### Source inventory

| # | Session | Message | Role | Timestamp (UTC) | Source section | Characters |
|---|---|---|---|---|---|---:|
| I.1 | main thesis | 71 | USER | 2026-11-08 08:55:27 UTC | Researcher's original topic statement | 674 |
| I.2 | main thesis | 87 | ASSISTANT | 2026-11-08 08:56:12 UTC | First concrete architecture for the switching mechanism | 2,284 |
| I.3 | main thesis | 87 | ASSISTANT | 2026-11-08 08:56:12 UTC | First training proposal | 2,000 |
| I.4 | main thesis | 99 | ASSISTANT | 2026-11-08 16:54:29 UTC | What a small learned router means | 1,690 |
| I.5 | main thesis | 99 | ASSISTANT | 2026-11-08 16:54:29 UTC | Dynamic sparse attention, MoE, and token routing | 2,513 |
| I.6 | main thesis | 99 | ASSISTANT | 2026-11-08 16:54:29 UTC | The switching mechanism, rebuilt from zero | 6,586 |
| I.7 | main thesis | 99 | ASSISTANT | 2026-11-08 16:54:29 UTC | Training the model: full beginner-level treatment | 9,167 |
| I.8 | main thesis | 151 | ASSISTANT | 2026-11-13 15:45:59 UTC | Proposal draft: problem statement and proposal | 4,033 |
| I.9 | main thesis | 190 | ASSISTANT | 2026-11-22 08:21:16 UTC | Proposed work: complete description | 8,449 |
| I.10 | main thesis | 334 | ASSISTANT | 2026-11-23 06:28:14 UTC | LoGo versus this thesis | 16,632 |
| I.11 | main thesis | 264 | ASSISTANT | 2026-11-23 05:31:47 UTC | Project plan Part 2: Methodology | 5,369 |
| I.12 | main thesis | 99 | ASSISTANT | 2026-11-08 16:54:29 UTC | Novelty 3: compute-adaptive inference | 2,437 |
| I.13 | main thesis | 99 | ASSISTANT | 2026-11-08 16:54:29 UTC | Novelty 4: length generalization and the data-scale question | 1,694 |

---

### I.1 — Researcher's original topic statement

*Source: main thesis session, message 71, user, 2026-11-08 08:55:27 UTC. Reproduced verbatim below.*

I am working in NLP domain. My understanding of my thesis is that current llms use an attention mechanism to form a relation among tokens. I will be creating a model, where the model will be dynamic and can chose when to use local attention and when to use global attention. This is all i understand about the project. I currently have no idea if my basic understanding is correct or not. How can i proceed to building this switching mechanism. how to train the model. what kind of dataset to use. in short, i just know what i want to do. i do not have any idea on how to proceed to working on my topic. please analyze this and give me a comprehensive breakdown of my topic.

---

### I.2 — First concrete architecture for the switching mechanism

*Source: main thesis session, message 87, assistant, 2026-11-08 08:56:12 UTC. Reproduced verbatim below.*

#### 3. Concrete architecture for the switching mechanism

Here is the actual design, in enough detail to start coding. Suppose a layer has hidden state `h_t` for token *t* coming out of the MLP/attention stack.

**The router (per layer, per token — recommended granularity):**

```python
gates = softmax( W_r @ h_t / τ ),   W_r ∈ R^(2 × d)      # τ = temperature
```

Two options for using `gates = (g_local, g_global)`:

##### Option A — Soft mixing (easiest to train, do this first)
Compute *both* attentions and average with the gate weights:

```
out_t = g_local · Attention_local(q_t) + g_global · Attention_global(q_t)
```

- ✅ Fully differentiable, no gradient tricks. Trains exactly like a normal LM.
- ❌ At inference you still compute both branches unless you threshold the gate — but the honest story: *train soft, evaluate hard*, or just report soft-mixing quality first.
- Note: mathematically this **is** a learned sparse pattern where support depends on content.

##### Option B — Hard routing (the "real" efficiency story)
Take `argmax(gates)` → token uses only one branch. Gradient can't flow through `argmax`, so either:
- **Straight-through estimator (STE):** forward pass hard, backward pass pretends it was soft. Used by MoE and CoLT5-style routers.
- **Gumbel-Softmax annealing:** start soft with high temperature, anneal τ → 0 during training so it becomes hard.

**The one thing you must add in both cases — the load-balancing loss.** Without it the router collapses: *every* token picks global (quality = vanilla, zero speedup) or *every* token picks local (fast but bad). Add an auxiliary term (from the MoE literature, Switch Transformer) that penalizes imbalance:

```
L = L_LM + λ · L_balance        # λ ≈ 0.01–0.05, L_balance = KL(encourages both branches used)
```

**Engineering notes:**
- Router input must be **position-independent** (only `h_t`), so the router generalizes to longer sequences than it trained on — one of your possible thesis claims.
- PyTorch **FlexAttention** is practically ideal for you: it supports sliding-window masks and "global" score modifications with FlashAttention-level kernels, and you can implement per-token branch masks with it. Write your own attention first for understanding, then swap to FlexAttention for speed.

---

---

### I.3 — First training proposal

*Source: main thesis session, message 87, assistant, 2026-11-08 08:56:12 UTC. Reproduced verbatim below.*

#### 4. How to train the model

**Decision 1 — pretrain from scratch vs adapt a pretrained model.** Strong recommendation: **from scratch at small scale** (125M params, GPT-2/nanoGPT-style with RoPE). Reasons: (a) a pretrained model's representations were formed under full attention — grafting a router onto it conflates "surgery" errors with routing questions; (b) from-scratch is cleaner science; (c) 125M is trainable on one decent GPU. If compute is really tight, fall back to continued pretraining of GPT-2-medium with the router added, and say so honestly in the limitations.

**Decision 2 — budget.** For 125M params, the ideal is ~20B tokens (Chinchilla-style 20:1 rule). On a thesis budget:

| Setup | Params | Tokens | Cost (A100/H100-days, rough) |
|---|---|---|---|
| Minimum viable | 50–70M | 2–5B | ~2–4 GPU-days |
| Recommended | 125M | 10–20B | ~1–2 GPU-weeks |
| Stretch | 350M | 30B+ | ~1 GPU-month |

You mainly need *comparisons under identical settings*, and even the minimum setup shows real differences between fixed and dynamic patterns.

**Recipe:**
1. Train **vanilla full-attention baseline** → loss curve must match nanoGPT's published curve (sanity check).
2. Train **pure local** (w = 512) and **pure global** — your two extremes.
3. Train **fixed 5:1 hybrid** (Gemma-style) — your strongest baseline (this is what industry does).
4. Train **your routed model** (Option A first, then B) with `λ`-sweep; keep total attention compute *equal to the fixed hybrid's* (routing itself has overhead — a near-zero linear layer — account for it).
5. Use identical seeds, tokenizer, data order, LR schedule (cosine, ~3e-4 peak, batch ~0.5M tokens).

**Training pitfalls to expect:** router collapse (fixed by load-balancing loss); temperature too low at start (router is dead, never endogenously recovers); forgetting that with per-token global routing the KV cache stays O(n) for the global branch (fine — it *is* full attention for those tokens; just report memory honestly).

---

---

### I.4 — What a small learned router means

*Source: main thesis session, message 99, assistant, 2026-11-08 16:54:29 UTC. Reproduced verbatim below.*

#### 3. What "a small learned router" means

Look back at section 2's weakness: the 5:1 pattern treats every token identically. Maybe 90% of tokens genuinely only need their local window, and the remaining 10% — specific tokens in specific situations — are the ones that truly need global attention. **If you could identify those 10% and give only them global attention, you would keep nearly all the quality while cutting the cost far below the fixed 5:1 design.**

The **router** is the component that makes those 10% decisions. In your architecture it is:

- A tiny extra trainable matrix (in each layer) of shape 2 × d. With d = 768 that is 2×768 = **1,536 numbers** — compare that to the ~125 million parameters of the rest of the model. That is why I called it "small".
- Its computation: it reads the token's hidden state `h_t` (768 numbers), multiplies by its 2×768 matrix, and produces **2 numbers**: one score for "local", one score for "global".
- Those 2 scores go through softmax, producing 2 proportions, e.g. [0.23, 0.77]: 23% weight to local attention, 77% to global. These proportions are called the **gates**.
- The gates then decide how the token's attention output is computed (details in section 7).

"Learned" means no human writes rules like "if rare word, use global". The 1,536 numbers of the router are trained **together with all other parameters** of the network, purely from the training signal described in section 8. Two more terms from that sentence: a **branch** is one of the two attention computations (the local branch or the global branch); **query-side** means the decision is made by the token that is *doing the looking* (see section 4 for query).

---

---

### I.5 — Dynamic sparse attention, MoE, and token routing

*Source: main thesis session, message 99, assistant, 2026-11-08 16:54:29 UTC. Reproduced verbatim below.*

#### 4. "Dynamic sparse attention", MoE, and "token routing"

**Your own definition was correct — you have this one right.** Sparse attention = each token computes attention against only a *subset* of the other tokens (the subset is called its attention *pattern* or *support*). Dynamic (= learned, content-based) = the subset is **chosen at run time based on the content**, by the network itself, instead of being fixed in advance (Longformer's window is sparse but *static*; that is the difference). So your statement — each token attends to a small number of tokens, and *which* tokens is selected dynamically — is exactly right.

**Where MoE comes in.** MoE = Mixture-of-Experts, an older architecture idea from 1991 and revived around 2017 for transformers. Background: in a normal transformer, after attention, every token passes through the same feed-forward network (a set of weight matrices). MoE replaces that single network with **several parallel networks, called experts** (for example 8 of them), plus a **router**: a tiny matrix that, for each token, reads the token's vector and outputs a score for each expert, then picks the best 1 or 2 experts to process that token. Different tokens therefore get sent to different experts. The gain: the model's total capacity (total parameters) grows with the number of experts, but the computation spent *per token* stays small (each token only passes through its 1–2 chosen experts).

**The transfer to your thesis**: MoE routes a token to different *experts* (different weight matrices). Your idea instead routes a token to different **attention patterns** (the local branch or the global branch). Both cases share the identical three ingredients — which is what "the concept is borrowed from MoE" means:

1. A **router**: tiny trainable matrix, reads the token's hidden state.
2. **Token routing**: a decision made separately for every token (rather than one decision for the whole input).
3. **A learning problem made out of choices**: the router's parameters are adjusted by training, so the network *discovers* the decision rule.

One more distinction you will need from section 5: attention vocabulary calls the token **doing the looking** the *query*, and the tokens **being looked at** the *keys*. MoBA and NSA make routing decisions on the **key side** (they decide *which past tokens should be read*). Your proposal is **query-side** (each token decides *how far it needs to look*). Keep that distinction; your entire第一部 novelty depends on it.

---

---

### I.6 — The switching mechanism, rebuilt from zero

*Source: main thesis session, message 99, assistant, 2026-11-08 16:54:29 UTC. Reproduced verbatim below.*

#### 9. The switching mechanism, rebuilt from zero

**Setting**: we are inside one layer. Token `t` has hidden state `h_t` — a vector of d = 768 numbers. Attention needs to update this vector using other tokens. We prepare **two** attention computations for token t, producing two candidate output vectors:

- `o_local` (768 numbers): the output of **sliding-window attention** — computed exactly like standard attention, except that q_t is only allowed to score keys from the last w tokens (w = 512). All other keys are excluded, which is what makes it O(n·w) instead of O(n²).
- `o_global` (768 numbers): the output of **standard full attention** — q_t scores every preceding key.

Both computations use the same q/k/v produced from `h_t` by the layer's normal attention matrices; they differ **only in which keys are allowed**.

##### 9.1 The router, line by line

**Step 1 — scores.** The router is a trainable matrix `W_r` with **2 rows and 768 columns** (1,536 numbers, all learned). Compute the matrix–vector product (weighted sums, exactly as in section 0):

```
s = W_r · h_t        s is a vector of 2 numbers, e.g. s = [-1.2, +0.8]
```

Interpretation: s₁ = "evidence that local attention fits this token", s₂ = "evidence that global attention fits this token". Nothing more mysterious than that: two weighted sums over the 768 input numbers.

**Step 2 — softmax into gates.** 

```
gates = softmax(s / τ)      τ = temperature (start with τ = 1)
```

Continuing the example: e^(−1.2) = 0.30, e^(0.8) = 2.23, sum = 2.53 → gates = [0.119, 0.881]. So token t's output is planned to be an 12%/88% mixture of the two branch outputs. The gate vector always consists of two proportions adding to 1.

**Step 3 — combine.**

```
out_t = gates[local]  · o_local   +   gates[global] · o_global
      = 0.119 · o_local           +   0.881        · o_global
```

Multiplying a vector by 0.119 means scaling every one of its 768 numbers by 0.119; the `+` adds the two scaled vectors element by element. The result `out_t` is a 768-number vector, which is what the layer outputs for token t, feeding the next layer as usual. **Everything above is entirely differentiable** — softmax and weighted sums are smooth — so gradients flow normally during training. This design is called **soft routing**. First build this version: it is simple, always trainable, and its gates already carry the interpretability signal for novelty #2.

##### 9.2 Hard routing — making the model actually fast

In soft routing, both attentions are computed for every token, so no computation is saved. Real efficiency (novelty #3, section 7) uses a **hard choice**: token t computes **only one** branch — say `argmax(gates)`, the branch with the larger gate, and its output *is* `out_t` directly.

The training problem: parameter updates are made by **gradient descent** (section 10) — the update of every parameter requires the *derivative* of the loss with respect to it. `argmax` is a comparison operation, not a smooth formula, so it transmits **no gradient**: used naively, the router's 1,536 numbers would never receive any update signal and would stay random. Two standard remedies:

- **Straight-through estimator (STE)**: in the forward pass use the hard choice (one branch, fast); in the backward pass, replace the hard gate vector by the soft one (e.g. [0.119, 0.881]) and let gradients flow through as if the choice had been soft. The forward computation is exact; the *gradient* is an approximation (small bias, accepted practice — Switch Transformer, CoLT5 and the MoE literature all rely on it).
- **Gumbel-softmax**: before softmax, add a small amount of random noise (drawn from the Gumbel distribution — purpose: occasional random exploration so all branches get tried early in training) to the scores, and let τ shrink during training (τ = 1 → 0.1 → …). As τ → 0, softmax(s/τ) approaches a one-hot vector (all weight on one branch; illustrated numerically in section 0), so training begins as smooth differentiation-with-exploration and ends hard — while remaining approximately differentiable throughout.

**My earlier practical advice stands because of this**: preliminary experiments with soft routing first (safe, simple), then hard routing (STE or Gumbel) for the efficiency story.

##### 9.3 The load-balancing loss — why it exists and what it is

There is a **failure mode you must design against**, and it is near-certain without a countermeasure: global attention computes everything the local branch computes plus more, so *the cheapest way for the language-model loss to decrease is for every token to set its global gate to 1*. That is called **routing collapse** specifically when the router concentrates all traffic on one branch: the router effectively becomes unused (equivalent to plain full attention at plain full cost — your contribution disappears).

The countermeasure: a second, tiny loss term added to the main training loss, measuring *how unevenly the two branches are used over a batch of tokens*:

```
frac_global  =  average over the batch of gates[global]      (a number in [0,1])
L_bal        =  ( frac_global − target )²                    (target e.g. 0.10)
```

Plain reading: if on average 10% of tokens should go global, deviations from 10% are penalized. The final training objective becomes

```
L = L_LM  +  λ · L_bal          λ = how strongly this term is enforced (typical 0.01–0.05)
```

λ (a Greek letter commonly used for "a training-strength constant, chosen by the experimenter") is an **ordinary hyperparameter** — set it, sweep it in experiments {0.01, 0.05, 0.1}. (The literature's canonical version uses both hard counts and gate probabilities — Switch Transformer's formula; the squared-deviation version above is simpler and acceptable for your thesis if you cite the concept.) Note a subtlety: the target fraction should be *measured, then regularized*, in pilot runs — do not declare 10% from intuition; run a soft-routing model without balancing, observe what natural fraction emerges, and use that.

**One remaining implementation note** (a tool name, not new math): computing attention with manually-built masks in plain PyTorch is very slow, and writing custom GPU programs (Triton/CUDA kernels) is specialist work. **FlexAttention** in PyTorch lets you *declare* an attention pattern (sliding window for some tokens, full for others) and compiles it to a near-FlashAttention-speed kernel automatically. Your roadmap: implement everything with plain matrices/slices first for understanding; adopt FlexAttention later purely as a speed engine.

---

---

### I.7 — Training the model: full beginner-level treatment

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

### I.8 — Proposal draft: problem statement and proposal

*Source: main thesis session, message 151, assistant, 2026-11-13 15:45:59 UTC. Reproduced verbatim below.*

Here is your proposal, written to be pasted into your thesis document (with a suggested working title). It states the problem and what you propose to do — not how you will do it.

---

**Working title:**
*Dynamic Local–Global Attention: Learning Per-Token Selection Between Sliding-Window and Full Attention in Transformer Language Models*

**Proposal.**

Transformer-based language models process text through stacked layers, and within every layer each token gathers information from other tokens through a mechanism called attention. In the standard design, every token is allowed to attend to all earlier tokens in the sequence. This gives the model strong long-range ability, but it carries a severe cost: the computation of attention grows with the square of the sequence length, which makes long documents disproportionately expensive to process. At the same time, analyses of trained models indicate that the large majority of these token-to-token comparisons contribute almost nothing to the final prediction — most tokens require only their nearby context, while a small fraction genuinely needs information from far across the document. Existing practical solutions address the cost with attention patterns that are **fixed in advance**: for example, most layers are made to use a sliding window over recent tokens while a small, human-chosen number of layers use full attention, and this arrangement is applied identically to every input and every token. Such fixed hybrids are efficient, but they are rigid: tokens that would benefit from long-range information receive it only when the fixed schedule happens to provide it, and tokens that need nothing beyond their local window are still processed by expensive global layers. The open question this thesis addresses is whether a model that **decides for itself, separately for each token, how far it needs to look**, can outperform these fixed patterns at the same computational cost.

This thesis proposes a transformer language model in which each layer is equipped with a small, learned routing component. The router reads a token's current internal representation and selects, for that individual token, between two attention options: a restricted local window and full global attention. These selection decisions are not programmed by any rule; they are learned together with all other model parameters through standard next-token prediction training, so the model discovers on its own which situations require long-range information. The proposed model will be trained at a small, controllable scale (approximately 70–125 million parameters) on standard text corpora and will be evaluated against three reference designs under identical conditions and equal computational budget: full attention, pure local attention, and the fixed interleaved local/global pattern used in current production models. Beyond measuring prediction quality, the study will examine the routing decisions themselves — identifying which tokens request long-range information and whether these decisions correspond to recognizable linguistic situations, such as pronouns referring to earlier entities or the start of a new topic — and will test whether the learned decisions remain reliable on inputs longer than those seen during training. The expected contribution is a controlled experimental study of whether content-dependent allocation of attention improves the quality-versus-cost trade-off over fixed attention patterns, together with an analysis of what the learned allocation corresponds to in linguistic terms.

---

Two notes on using this: (1) when you show it to your supervisor, the phrases "sliding window", "full attention", and "routing component" are the standard terms reviewers expect to see; (2) if your department requires a formal structure (Background / Objectives / Methodology sections), I can expand this same text into that format later — the content above maps directly onto it.

When you're ready, say "proceed" and I will begin Pillar 3: the cost problem.

---

### I.9 — Proposed work: complete description

*Source: main thesis session, message 190, assistant, 2026-11-22 08:21:16 UTC. Reproduced verbatim below.*

Here is a complete, simple description of your proposed thesis work. It builds on everything you learned in Pillars 1–4, and it contains no math and no analogies.

---

#### What your thesis is about

Your thesis studies how a language model chooses between two ways of processing text inside its layers: looking only at nearby tokens (local attention), or looking at every earlier token in the text (global attention). Currently, language models make this choice in advance and keep it the same for every input. Your proposed model makes this choice for itself, separately for each token, through a small learned component. You will train this model and compare it against standard designs to see whether the learned choice improves prediction quality at a similar cost.

---

#### The problem your thesis addresses

Language models process text through stacked layers. In every layer, each token gathers information from other tokens through attention. There are two basic settings:

- **Global attention:** each token may gather from all earlier tokens. This allows long-distance connections, but the work required grows very quickly as the text gets longer. Much of this work produces comparisons that contribute almost nothing to the prediction.
- **Local attention:** each token may gather from only a limited stretch of nearby tokens. This is much cheaper, but it cannot capture information from far away.

Current practical models use fixed hybrids: humans decide before training which layers use local attention and which use global attention, and that decision never changes during training or use. This is cheaper than global attention everywhere, but it is rigid. Tokens that genuinely need long-range information do not necessarily get it, and tokens that need only local information still pass through expensive global layers where distant comparisons add almost nothing.

Your thesis asks whether a model can decide for itself, for each individual token and layer, whether local reach is enough or global reach is needed — without a human setting the pattern in advance.

---

#### Your proposed model

Your model is a standard transformer language model with one modification added to its layers. Inside each layer, after the token gathers information through attention, a small extra component — called a **router** — looks at that token’s current internal representation and selects between two options:

1. **Local branch:** the token gathers information only from nearby tokens inside a fixed window.
2. **Global branch:** the token gathers information from all earlier tokens.

The router is not a hand-written rule such as “if the token is a pronoun, use global.” It is a small set of trainable numbers that learns from the same training process that trains the rest of the model. As training progresses, the router discovers which kinds of tokens tend to benefit from local attention and which tend to benefit from global attention. The final output for each token is determined by the router’s choice between the two branches.

The model keeps everything else standard: the job is still to predict the next token, training still adjusts all parameters to reduce prediction mistakes, and the per-token transformation inside each layer is unchanged.

---

#### How this differs from existing models

| Aspect | Pure local | Pure global | Fixed hybrid | Your proposed model |
|--------|-----------|------------|--------------|---------------------|
| Who decides local vs global | Humans, fixed | Humans, fixed | Humans, fixed pattern across layers | The model itself, learned per token and per layer |
| Same pattern for every input | Yes | Yes | Yes | No — depends on content |
| Can change its mind per token | No | No | No | Yes |
| Computation on long text | Cheap | Expensive | Cheaper than global | Aim: closer to local while keeping global where needed |

Your project does not claim to invent a new kind of attention. It claims that a simple, learned, per-token switch between the two existing attention types can be worth studying as an alternative to human-fixed patterns.

---

#### What you will build and compare

You will train several models under identical conditions — same data, same training duration, same total amount of computation spent on attention — so the comparison is fair:

1. **Pure local attention everywhere** — the cheapest option.
2. **Pure global attention everywhere** — the most expensive option with the best long-range reach.
3. **Fixed hybrid attention** — for example, several local layers followed by one global layer, repeated through the model.
4. **Your proposed routed model** — the small learned router choosing local or global per token per layer.

All models will be small — roughly 70 to 125 million parameters — so they can be trained on your university PC (RTX 3060 with 12 GB VRAM). The goal is not to beat the largest commercial models; it is to test a hypothesis at a scale where the comparison is controllable.

---

#### How you will know if it works

You will measure two things:

**Prediction quality:** how well each model predicts the next token on unseen text. Lower error and lower perplexity mean better predictions. You will measure this on normal-length text and on longer text.

**Efficiency:** how much computation and memory each model uses. You will report attention computation and memory use so you can compare quality against cost on equal terms.

A strong result for your thesis would look like: your routed model reaches prediction quality close to pure global attention or the fixed hybrid, while using computation closer to pure local attention. Even if the quality gain is small, demonstrating that the router learns to make different choices for different tokens is itself a valid thesis finding.

---

#### What you will analyze about the router

Beyond quality and cost, your thesis will examine what the router actually learned:

- **Which tokens request global attention:** you will record, for tokens in new texts, how often each token chooses the global branch. You will then check whether certain kinds of tokens — for example pronouns referring back to earlier nouns, or the first tokens after a paragraph break — choose global attention more often than others.
- **Whether the choices make sense linguistically:** if pronouns and paragraph-start tokens consistently request global attention while common filler words request local attention, this suggests the router discovered a meaningful pattern rather than random noise.
- **Behavior on longer text:** you will test whether the routing decisions remain sensible when the model is given inputs longer than those it saw during training.

This analysis turns your project from “I trained a model” into “I studied what the model learned,” which is the intellectual core of a thesis.

---

#### Practical scope and boundaries

- **Scale:** small model (70–125 million parameters), trained on standard public text corpora. You will not train on billions of tokens on a large cluster.
- **Hardware:** your university PC with an RTX 3060 (12 GB VRAM) and 32 GB RAM. This is sufficient for small-scale experiments and ablations.
- **What is not included:** you are not trying to create a new state-of-the-art commercial model, you are not writing custom GPU kernels, and you are not deploying the model to users. The work is a controlled experimental study.

---

#### Expected contribution

Your thesis will provide:

1. A clear experimental answer to whether a simple learned per-token switch between local and global attention can improve the trade-off between prediction quality and computation compared with fixed human-designed patterns.
2. An analysis of which tokens request long-range information and whether those choices correspond to recognizable linguistic situations.
3. Evidence on whether routing decisions generalize to longer inputs than those seen during training.

---

**Quick check.** Answer these in your own words:

1. What is the one modification your model adds to a standard transformer layer?
2. What does the router do, and is it a hand-written rule or something learned?
3. Name the three reference models you will compare against.
4. Besides prediction quality, what else will you measure to compare the models?

When these answers are clear to you, say “proceed” and I will explain Pillar 5: your idea — the dynamic switch, going deeper into how the router works inside the layer.

---

### I.10 — LoGo versus this thesis

*Source: main thesis session, message 334, assistant, 2026-11-23 06:28:14 UTC. Reproduced verbatim below.*

### Part 1: LoGo versus your thesis

#### 1.1 What LoGo actually did

LoGo (Pan et al., 2026) is the paper closest to your idea. You must understand it in detail because your thesis will be judged against it.

**The problem LoGo addressed.** Standard transformers give every token the same attention span. Fixed local-global hybrids (such as Gemma-style five-local-one-global layer patterns) assign the pattern in advance, so tokens that only need nearby context still pay for global computation. LoGo's observation: attention span should be treated as a per-token budget, and the model should learn which tokens need the expensive global span.

**The LoGo architecture, component by component.**

1. **Two attention branches per layer.** Every token gets a local branch with a sliding window of 128 tokens, and a global branch that can attend to the full preceding context. Both branches share the main attention projections (the standard query, key, value weight matrices).

2. **A decoupling transformation for the global branch.** The global branch is not identical to the local branch. LoGo adds a lightweight per-head linear transformation (about 1% extra parameters at 1.5B scale), initialized as the identity, so the global branch starts equal to the local branch and can specialize during training.

3. **A learned token-level gate.** A small trainable vector reads the token's hidden state and produces a score: p_t = sigmoid(x_t · w_g). This score represents the token's preference for global attention. The gate is shared across all heads in a layer, so all heads of a token make the same local-versus-global decision.

4. **An adaptive threshold that enforces a target global ratio.** A layer-specific threshold b_th converts the score into a binary decision: if p_t > b_th, the token uses global attention; otherwise it uses local attention. The threshold is not fixed. After every batch, it is updated by b_th ← b_th + γ · sign(F − ρ), where F is the realized fraction of tokens that chose global, ρ is the target fraction (0.5 in their experiments), and γ is a small step size (5×10⁻⁴). This keeps the global ratio near the target without adding an auxiliary loss term.

5. **ContextNorm.** Selected tokens' global outputs are normalized with a head-wise normalization (root-mean-square normalization) before fusion, to keep the scale of global outputs comparable to local outputs.

6. **Fusion.** The final output is (1 − p) · local_output + p · global_output for selected tokens. Unselected tokens use only the local output. This is a soft blend weighted by the gate score.

7. **Progressive masking (P-mask).** At the start of training, the threshold is initialized at −2.0, so every token begins by using global attention. The gate learns in this dense regime for roughly the first 20% of training. Then the threshold rises and sparse routing gradually takes over. Without this schedule, the gate receives too little signal early and does not learn useful decisions.

8. **Query-sparse Triton kernels.** The global branch is computed only for selected queries. Selected queries are compacted with their original positions, keys and values remain dense, and the kernel handles causality using the original positions. The backward pass mirrors the same row-sparse structure. The total attention cost is O(T·w·H·d_h + ρT²·H·d_h), where T is sequence length, w is window size, H is heads, d_h is head dimension, and ρ is the global fraction. The key-value cache remains dense and O(T), so LoGo saves computation but not memory.

**How LoGo was trained and evaluated.**

- Scaling runs from 200M to 3.3B parameters, trained on 20 tokens per parameter at 8,192 maximum sequence length.
- A controlled 1.5B-parameter run: 100B tokens at 8K context, then two context-extension stages to 32K and 128K (10B tokens each).
- Evaluation: training loss, WikiText and Lambada perplexity, zero-shot commonsense reasoning (Lambada, PIQA, HellaSwag, WinoGrande, ARC-Easy, ARC-Challenge), short-context recall (FDA, SWDE, SQuAD, TriviaQA, Natural Questions, DROP), and long-range recall (RULER needle-style tasks at 8K–64K).

**LoGo's main results.**

- At 3.3B parameters, LoGo matched or slightly beat full attention: training loss 1.996 versus 2.000, WikiText perplexity 14.785 versus 14.911, Lambada perplexity 8.009 versus 8.216, commonsense average 58.26 versus 58.11.
- At 1.5B parameters with a 0.5 global budget, LoGo achieved loss 2.112 and Lambada perplexity 7.50, versus full attention 2.119 and 8.36, and versus matched inter-layer and intra-layer hybrids (2.121–2.122 loss, 8.43–8.48 Lambada).
- RULER at 32K context: LoGo average 83.0 versus full attention 78.9, inter-layer hybrid 80.2, intra-layer hybrid 75.8. At 128K: LoGo 65.4 versus full 58.1, inter-layer 58.5, intra-layer 47.6.
- Efficiency: 1.99× forward-and-backward speedup at 64K tokens versus a dense Triton FlashAttention baseline at 0.5 global budget.

**LoGo's ablations and findings.**

- Sharing branch parameters hurts recall (69.92 versus 73.74). Full decoupling improves perplexity but not recall.
- Removing ContextNorm prevents convergence.
- Additive fusion, auxiliary-loss budget control, and removing P-mask all degrade recall.
- LoGo beats matched inter-layer hybrids at global ratios 0.25, 0.5, and 0.75 by 5.5–7.1 RULER points at 32K.
- Replacing an inter-layer hybrid's global layers with LoGo improves average recall from 65.1 to 65.6–66.9 while reducing computation.
- The realized global ratio tracks the 0.5 target.
- Allocation patterns are domain- and token-dependent: sequence beginnings tend local, sentence starts tend global, fixed phrases turn local, long-range repeats are strongly global, and context switches reduce global usage.

**LoGo's stated limitations.**

- The key-value cache remains dense and O(T), so LoGo provides no memory savings, only compute savings.
- Batched decoding still launches dense global kernels unless the entire microbatch is local.
- Routing is shared across all heads in a layer, preventing per-head specialization.
- The Triton kernel is slower than an optimized dense CUDA FlashAttention kernel except at high sparsity.
- Evaluation stops at 3.3B parameters and pretraining-style tasks; no instruction-tuned or supervised fine-tuning evaluation is reported.

---

#### 1.2 What your thesis will do differently

Your project shares the core idea with LoGo: a learned per-token choice between local and global attention. That is a fact you must state openly. The differences are in formulation, analysis, and deployment. Here they are, one by one.

##### Difference 1: Minimal two-branch formulation

**LoGo** includes a per-head decoupling transformation, ContextNorm, progressive masking, and an adaptive threshold. These components are engineering solutions that make LoGo work at scale, but they make it difficult to tell which part of the improvement comes from the core routing idea and which comes from the auxiliary machinery.

**Your thesis** strips the design to the minimum: two branches (local window of 512 tokens and full causal global attention), one small router per layer, and one load-balancing loss. No per-head decoupling, no ContextNorm, no progressive masking, no custom kernels. The purpose is to isolate the core mechanism and measure what it alone contributes.

**Why this is a contribution.** A minimal formulation makes systematic ablations possible. You can change one component at a time and observe its effect. LoGo cannot easily do this because its components interact. Your thesis answers the question: how much of LoGo's benefit comes from routing itself, and how much comes from the extra machinery? That question has not been answered in the literature.

##### Difference 2: Budget control by load-balancing loss instead of adaptive threshold

**LoGo** controls the global ratio by adjusting a threshold after every batch. The threshold is a non-trainable quantity updated by a hand-designed rule.

**Your thesis** controls the ratio by adding an auxiliary loss term to the training objective: L = L_language + λ · L_balance, where L_balance penalizes deviation from a target global fraction (for example, 10%). This is the standard approach from the Mixture-of-Experts literature (Switch Transformer). It is simpler to implement and easier to analyze because the trade-off between language-model quality and routing balance is controlled by one explicit hyperparameter, λ.

**Why this matters.** The two methods may produce different routing behavior. The adaptive threshold enforces a hard quota; the auxiliary loss applies soft pressure. Comparing them (if time allows) is a small but genuine contribution to understanding how to control routing budgets.

##### Difference 3: Compute-adaptive inference (RQ3)

**LoGo** fixes its threshold after training. The paper does not study what happens when the global budget is changed at inference time. Technically one could change the threshold manually, but LoGo does not investigate this as a deployment feature.

**Your thesis** turns this into a systematic study. After training, you fix the router's parameters and rank tokens by their global-gate score. You then allow only the top p% of tokens to use global attention, forcing the rest to local, and vary p from 0% to 100%. This produces a quality-versus-computation curve for a single trained model. A fixed hybrid cannot do this at all: its pattern is locked at training time. LoGo could in principle do it, but the paper does not.

**Why this is a contribution.** Deployment environments have different compute budgets. A model that can be reconfigured after training without retraining is practically valuable. The systematic curve — quality versus attention FLOPs for one fixed set of weights — is a new empirical result.

##### Difference 4: Systematic interpretability analysis (RQ2)

**LoGo** reports qualitative allocation patterns: sequence beginnings local, sentence starts global, fixed phrases local, long-range repeats global, context switches drop global usage. These are observations, not a systematic quantitative analysis.

**Your thesis** performs a structured analysis. You will record gate values for every token in a held-out corpus and compute statistics by category: rare versus frequent words, paragraph-initial versus mid-paragraph tokens, pronouns versus non-pronouns, named entities versus common nouns, and tokens at different positions in the document. You will report average gate values, distributions, and correlations, not just examples. You will also test whether the patterns hold across multiple corpora and whether they change with the target global fraction.

**Why this is a contribution.** Interpretability is listed as an open challenge in the survey papers in your literature review. A systematic, quantitative account of what a local-global router learns — beyond a few illustrative examples — does not exist in this literature. Even a null result (no clear linguistic pattern) is a valid finding if documented rigorously.

##### Difference 5: Length generalization study (RQ4)

**LoGo** trains at 8K and extends to 32K and 128K through additional training stages. It does not test what happens when a model trained at one length is evaluated at a longer length without extension training.

**Your thesis** trains at 2,048 tokens and evaluates at 2,048, 4,096, and 8,192 tokens without any extension training. You will measure perplexity degradation and, more importantly, whether routing decisions remain sensible at longer lengths. Does the router still send pronouns to global attention at 8K? Does the global fraction stay stable, or does it collapse?

**Why this is a contribution.** Length generalization is an open problem named in the surveys. A content-based router has a plausible advantage over fixed patterns here, because its decisions depend on token content rather than absolute position. Testing this claim is a genuine empirical contribution.

##### Difference 6: Scale and controlled comparison

**LoGo** trains at 200M–3.3B parameters on 100B tokens using large GPU clusters. Its results are not reproducible by a single student.

**Your thesis** trains at 50–70M parameters on 0.5B tokens per run, using one RTX 3060. Every model in the comparison sees identical data, identical token order, identical batch size, identical learning-rate schedule, and identical seeds. The comparison is controlled in a way that large-scale papers cannot afford to be.

**Why this is a contribution.** Small-scale controlled studies serve a different purpose from large-scale demonstrations. They isolate variables, test hypotheses cheaply, and provide reproducible evidence that other researchers can verify. The literature review explicitly notes that no such study exists for dynamic local-global routing.

##### Difference 7: No custom GPU kernels

**LoGo** relies on query-sparse Triton kernels to convert reduced computation into wall-clock speedup.

**Your thesis** uses standard PyTorch and FlexAttention. This means your wall-clock speedup will be smaller than LoGo's, and you must report this honestly. The trade-off is reproducibility: your code runs on any GPU without custom kernel development. Your efficiency claims will be based on attention FLOPs and measured time, with the limitation stated clearly.

---

#### 1.3 Your novel contributions, stated precisely

A master's thesis does not need to invent a new mechanism. It needs an original, rigorous, defensible contribution. Yours has five components:

**Contribution 1: The first minimal two-branch ablation study of per-token local-global routing.** LoGo bundles routing with decoupling, normalization, progressive masking, and custom kernels. Your thesis isolates the routing mechanism and measures its effect alone. This answers a question the literature has not answered: how much of the benefit comes from the routing decision itself?

**Contribution 2: A systematic quantitative interpretability analysis.** LoGo reports qualitative patterns. Your thesis provides category-level statistics, distribution analysis, cross-corpus validation, and correlation with linguistic features. This turns an anecdotal observation into a measurable finding.

**Contribution 3: Compute-adaptive inference with a fixed trained router.** One model, many budgets. You produce the quality-versus-FLOPs curve that fixed hybrids cannot produce and that LoGo does not study.

**Contribution 4: A length-generalization study of routing decisions.** You test whether content-based routing remains sensible at lengths never seen during training. This is an open question in the literature.

**Contribution 5: A reproducible, low-resource controlled comparison.** All models trained identically on one consumer GPU. This provides independent verification of the core idea at a scale other researchers can reproduce.

**How to defend against the "LoGo already did this" objection.** Your defense has four parts:

1. LoGo demonstrated the idea at large scale with substantial engineering machinery. Your thesis asks what the minimal version does, which is a different scientific question.
2. LoGo's interpretability evidence is qualitative. Yours is systematic and quantitative.
3. LoGo does not study inference-time budget control or length generalization. These are new empirical questions.
4. Independent small-scale verification is a legitimate contribution in a field where most results come from large industrial labs and are not reproducible by academic groups.

**What you must not claim.** Do not claim that you invented per-token dynamic local-global attention. Do not claim state-of-the-art results. Do not claim that your model is better than LoGo. Claim a controlled study, a systematic analysis, and two new empirical questions (RQ3 and RQ4). That is honest and defensible.

---

#### 1.4 One-paragraph positioning statement for your thesis

> Recent work has shown that token-level dynamic selection between local and global attention can match full-attention quality at reduced computation (LoGo, 2026). However, existing systems bundle this routing mechanism with additional engineering components, report routing behavior only qualitatively, and do not study inference-time budget control or length generalization. This thesis isolates the minimal two-branch routing mechanism, provides a systematic quantitative analysis of what the router learns, and studies two open questions: whether one trained model can operate at multiple compute budgets at inference, and whether routing decisions remain sensible on sequences longer than those seen during training.

---

---

### I.11 — Project plan Part 2: Methodology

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

### I.12 — Novelty 3: compute-adaptive inference

*Source: main thesis session, message 99, assistant, 2026-11-08 16:54:29 UTC. Reproduced verbatim below.*

#### 7. Novelty #3 ("compute-adaptive inference") — your understanding is NOT correct; here is the fix

You wrote: *"training a model with a fixed threshold for example 512 tokens. This threshold can be turned up or down. Within this threshold if the value can be found then the model will use local attention and if not then it will switch to global."* Three separate misunderstandings, in order:

**(a) It is not the window size.** 512 (the local window) stays constant forever — during training and at every inference. Nothing about the window changes. (Side note on vocabulary: I wrote "budget knob" earlier — the standard engineering word is *knob*; plainly it means **an adjustable setting**. But the adjustable setting here is not the window; it is the item below.)

**(b) It is not a search "within the window".** Your version assumes the model can first check whether the needed information lies within the last 512 tokens and go global only if it does not. That is circular and impossible *by definition of the window*: if you have not looked outside the window, you cannot know whether something useful exists outside it. Checking would already require global attention. So this can never be the mechanism. The model also does not "find known values" — a language model has no lookup table; it *predicts*, and the router is a **learned guess** about which tokens' predictions benefit from long-range evidence.

**(c) What is actually adjustable: how many tokens are *permitted* to go global.** The correct story:

1. Train your model normally (with the router, per section 7 of the plan).
2. After training, observe the router's scores: most tokens have a strong "local" gate; a minority (say 5–15%) ask for global.
3. **At inference time, choose a setting p** = "allow only the top p% most global-preferring tokens to actually use global attention; everyone else is forced onto the local branch."
4. p is your adjustable setting: p near 0% → nearly everything computed locally → **fast, lower quality**; p = 100% → everyone allowed global → **slowest, highest quality**. p in between traces the full quality-vs-speed trade-off.

That is the point of "one trained model, many budgets": the fixed-hybrid baseline (section 2) has its design locked at training time and cannot be re-tuned after deployment, while your router's decisions can be re-thresholded at inference with zero retraining. That contrast *is* novelty #3.

---

---

### I.13 — Novelty 4: length generalization and the data-scale question

*Source: main thesis session, message 99, assistant, 2026-11-08 16:54:29 UTC. Reproduced verbatim below.*

#### 8. Novelty #4: length generalization, and the data-scale question

**Length generalization** = does a model keep its quality when evaluated on inputs **longer than the ones it was trained on**? Why it is not automatic: a model is trained on sequences capped at some maximum length `L` (e.g., 2048 tokens, limited by GPU memory). At inference you often get inputs that are 10,000 or 100,000 tokens. Attention patterns in standard designs depend on *absolute position* (position embeddings/rope encode "token number 3,714"), so a network that has only ever seen positions 0–2047 may behave unpredictably at position 5,000.

Your setup has an interesting angle here: **your router is position-blind by design** — it reads only `h_t`, the token's content vector, never "token number t". So its decision rule was necessarily learned from content ("this looks like a pronoun needing global access"), not from position ("this is token 3,714"). Prediction to test: your model's *routing behavior* should transfer to unseen lengths sensibly, so the routed model should degrade less on 2×, 4× longer inputs than the baselines do. Experiment: train at 2048; evaluate perplexity at 4,096 / 8,192; compare degradation curves against the fixed-hybrid baseline. If the routed model wins, that is novelty #4 supported.

The second half of novelty #4 ("training-data properties that make routing learnable") is a smaller study: rerun the same training at 0.5B / 1B / 2B / 5B tokens and record at which data quantity the router starts producing meaningful (non-random, non-collapsed) decisions — i.e., *how much data a router needs to learn routing*. Both studies are sized correctly for your hardware.

---

---

## Part II — Structured analysis

## 0. Scope and source basis

**Scope.** This document specifies the proposed research design: research questions, architecture, router, training objective, baselines, ablations, analysis methods, validity threats, and the decisions still pending. It describes a plan and reports no results.

**Source basis.** Part I reproduces the complete relevant source text: the researcher's original topic statement (message 71), the architecture and training proposal (message 87), the router, novelty, and switching explanations (message 99), the two proposal drafts (messages 151 and 190), and the LoGo comparison (message 334). Part II is the structured specification derived from that text.

**Status.** No supervisor has approved any element. `[AI-SUGGESTION]` marks proposals; `[USER-PROVIDED]` marks the researcher's constraints; `[ESTABLISHED]` marks standard technical facts; `[LITERATURE]` marks secondary literature claims; `[UNRESOLVED]` marks choices that block protocol freeze.

**Fidelity rule.** Part I is verbatim. Part II may correct arithmetic, flag contradictions, and add structure, but it may not silently change a source statement. Where Part II and Part I differ, the difference is labeled.

## 1. Status, scope, and what this document is not

### 1.1 Status

- This document describes the methodology **as proposed in the conversation**. It is not a frozen protocol.
- `[AI-SUGGESTION]` marks every element that the AI proposed. These elements have no supervisor approval and no empirical support yet.
- `[USER-PROVIDED]` marks constraints supplied by the researcher, such as hardware and lab time.
- `[LITERATURE]` marks claims taken from the compiled literature file. Those claims are secondary until checked against the original papers.
- `[ESTABLISHED]` marks standard technical facts that do not depend on this project.
- `[UNRESOLVED]` marks a choice that must be made before the protocol can be frozen.
- `[CONTRADICTION]` marks two statements in the conversation that cannot both be true as written.

### 1.2 What this document is not

- It is not an implementation guide with code.
- It is not a final experimental protocol.
- It is not evidence that the proposed method works.
- It is not a claim of novelty. The closest prior work, LoGo (arXiv:2608.29539), already implements token-level local/global routing. `[LITERATURE]` See `literature_review.md`, Section 6.
- It is not a substitute for supervisor approval, a statistics consultation, or a literature verification pass.

### 1.3 The missing supervisor input

`[UNRESOLVED]` The conversation contains **no supervisor-provided instructions**. In particular, there is no recorded answer to:

- whether the topic is approved;
- whether the thesis must contain a novel mechanism or may be an empirical study;
- what thesis level, length, deadline, and citation style apply;
- whether the scale and datasets are acceptable;
- whether the novelty positioning relative to LoGo is acceptable.

These are P0 questions in `open_questions.md`. No implementation should begin until at least the topic and the novelty requirement are confirmed.

---

## 2. Research questions, hypotheses, and contributions

### 2.1 Problem statement

`[ESTABLISHED]` Full causal attention lets every token compare with every earlier token. With sequence length \(n\), the number of query–key pairs grows quadratically, so computation and memory grow quadratically. Local sliding-window attention reduces this to linear growth in \(n\) for a fixed window, but it cannot directly reach information outside the window.

`[ESTABLISHED]` A fixed hybrid — for example, five local layers followed by one global layer — reduces cost while keeping some long-range reach. However, the local/global pattern is chosen by humans before training and is applied identically to every input and every token. The model never learns which tokens actually need global information.

`[AI-SUGGESTION]` The thesis proposes to replace the human-chosen pattern with a small learned router that decides, for each token and each layer, whether that token uses the local window or the global view. The router is trained end-to-end with the language-model objective, with an auxiliary pressure to control how many tokens use the expensive branch.

### 2.2 Research questions

| ID | Research question | Main comparison | Primary evidence | What would count against the hypothesis |
|---|---|---|---|---|
| **RQ1** | At a fixed parameter count and token budget, how does a learned per-token local/global router compare with full attention, pure local attention, and a fixed layer-wise hybrid on language-modeling quality and downstream performance? | Routed hard vs full, local, fixed hybrid | Validation loss/perplexity, downstream accuracy, learning curves | Routed hard is materially worse than full at equal parameters/tokens, or no better than the fixed hybrid at comparable compute |
| **RQ2** | What input properties predict whether the router sends a token to global attention, and are those routing decisions functionally meaningful? | Learned router vs random/heuristic routing; category statistics; causal interventions | Gate statistics by linguistic category, layer, position; attention-distance analysis; forced-routing loss changes | Routing is explained only by position or frequency shortcuts, or forcing the opposite branch barely changes the output |
| **RQ3** | Can one trained routed model be reconfigured at inference to different global-attention budgets, and how does quality trade off against compute? | Routed model at several budgets vs fixed hybrid and random allocation at matched budgets | Quality-versus-FLOPs and quality-versus-wall-clock curves; long-context retrieval | Quality collapses at moderate budgets, or learned allocation is no better than random allocation |
| **RQ4** | When trained on 2,048-token sequences, do routing decisions and quality degrade gracefully at 4,096 and 8,192 tokens without length-extension training, relative to the baselines? | All models at 2K/4K/8K | Perplexity degradation, NIAH/RULER subset, routing statistics versus position | All models fail equally because of positional encoding, making routing effects unidentifiable; or routed models degrade faster than fixed hybrid |

`[AI-SUGGESTION]` These four questions are the proposed framing. They were not supplied by a supervisor. RQ2 and RQ3 are the strongest differentiators from LoGo, because the compiled summary says LoGo reports routing behavior only qualitatively and does not study inference-time budget control. `[LITERATURE]` That claim must be verified against the LoGo paper before it is used in the thesis.

### 2.3 Hypotheses

`[AI-SUGGESTION]` These are hypotheses to test, not expected results.

- **H1 (quality).** Routed hard will approach full attention on validation loss at equal parameters and tokens, and will outperform pure local and the fixed hybrid at comparable measured compute. The size of the acceptable gap must be pre-specified; otherwise “approach” is not falsifiable.
- **H2 (interpretability).** Global routing will be disproportionately assigned to rare words, paragraph-initial tokens, coreference anchors, named entities, and tokens whose correct prediction depends on distant context. Function words and highly predictable local tokens will favor local attention.
- **H3 (budget control).** At a matched average global fraction, learned token-level allocation will outperform random token-level allocation and layer-level allocation, especially at evaluation lengths longer than the training length.
- **H4 (length generalization).** Routed models will degrade more gracefully than pure local and fixed hybrid when evaluated beyond the training length, while full attention will remain the quality upper bound at higher cost.

`[UNRESOLVED]` H1 needs a numerical non-inferiority margin. H3 and H4 may fail; a well-documented null result is still a valid thesis outcome if the design is sound.

### 2.4 Contributions

`[AI-SUGGESTION]` The proposed contributions are:

1. **Minimal controlled comparison.** Isolate the smallest two-branch local/global router and compare it with full, local, and fixed-hybrid baselines under one codebase, one tokenizer, one data order, and one evaluation protocol.
2. **Systematic routing analysis.** Move beyond qualitative examples: category-level statistics, layer and position analyses, attention-distance measurements, and causal interventions that force routing decisions and measure the effect.
3. **Inference-time budget control.** Show whether one trained model can be run at several global-attention budgets, and compare learned allocation with random and layer-level allocation at matched budgets.
4. **Length generalization without extension training.** Test whether routing remains sensible at 2× and 4× the training length, and separate routing effects from positional-encoding effects.
5. **Reproducible small-scale artifact.** Release code, configs, logs, and analysis scripts that fit on a single consumer GPU, so the comparison can be repeated.

`[CONTRADICTION]` Earlier conversation described the contribution as “the minimal two-branch controlled study” and also claimed “novelty.” The core mechanism is **not** novel because LoGo already implements token-level local/global gating. The defensible contribution is the controlled study and the analyses, not the mechanism. The thesis must say this explicitly.

### 2.5 What the thesis must not claim

`[AI-SUGGESTION]`

- It must not claim to invent token-level local/global routing.
- It must not claim state-of-the-art quality or efficiency.
- It must not claim that routing is universally better than fixed hybrids.
- It must not claim scaling-law conclusions from 50–70M-parameter models trained on 0.5B tokens.
- It must not compare its absolute numbers directly with LoGo’s 1.5B–3.3B results as if they were comparable.
- It must not claim wall-clock speedups that were not measured.

---

## 3. Research design

### 3.1 Design type

`[AI-SUGGESTION]` A controlled, quantitative, comparative study with one primary manipulated factor: the attention allocation strategy. All other major factors are held constant across the five main models:

- same parameter count (within rounding);
- same tokenizer and vocabulary;
- same training corpus and token budget;
- same data order for a given seed;
- same optimizer, learning-rate schedule, and batch size in tokens;
- same positional encoding;
- same evaluation data and evaluation code;
- same number of layers, heads, and hidden size.

The independent variable is the attention pattern:

1. full causal attention;
2. local sliding-window attention;
3. fixed layer-wise local/global hybrid;
4. learned soft token-level routing;
5. learned hard token-level routing.

The dependent variables are:

- validation cross-entropy loss and perplexity;
- downstream zero-shot accuracy where measurable;
- long-context retrieval accuracy;
- routing statistics (global fraction, entropy, category means);
- theoretical FLOPs, measured wall-clock time, throughput, and peak memory;
- degradation curves across evaluation lengths.

### 3.2 Unit of analysis and replication

- **Training run** is the unit for quality comparisons. Each run produces one validation-loss trajectory and one final checkpoint.
- **Token** is the unit for routing analysis. Millions of token-level decisions are available per checkpoint, but they are correlated within documents and sequences. Confidence intervals must account for clustering by document or sequence, not just by token.
- **Seed** is the unit for run-to-run variability. With two to four seeds, variance estimates are weak. The thesis must report individual seed results, not only means.
- **Layer and head** are units for architectural analysis. Routing may differ sharply by layer; averaging over layers can hide the effect.

### 3.3 Controls and confounds

`[AI-SUGGESTION]` The design controls the obvious confounds but not all of them. The main residual confounds are:

| Confound | Why it matters | Proposed control | Residual risk |
|---|---|---|---|
| Parameter count | A larger model may win for reasons unrelated to routing | Same backbone; router adds <0.2% parameters | Router parameters are not exactly zero |
| Training compute | Local and routed models may see less attention compute | Report measured FLOPs; compare on quality–compute curves | Attention is a small share of 2K training compute (Section 3.4) |
| Data order | Different orders change loss curves | Same seed → same sampler order across models | Different seeds necessarily change order |
| Positional encoding | Learned absolute positions cannot extrapolate; RoPE can | Use one positional scheme for all models | Choice affects RQ4 |
| Tokenizer | Perplexity is not comparable across tokenizers | One tokenizer for all models | Limits comparison to external papers |
| Evaluation contamination | Pretraining corpus may overlap WikiText/PG-19 | Deduplication and n-gram overlap check | Perfect contamination removal is hard |
| Router initialization | Zero-init gives 50/50 gates; other init biases routing | Fixed initialization across routed runs | Interaction with load-balancing loss |
| Early training instability | Hard routing can collapse or diverge | Progressive masking or soft-to-hard schedule (proposed) | Adds another design choice |
| Multiple comparisons | Four RQs and many metrics inflate false positives | Pre-specify primary contrasts; correct secondary tests | Exploratory analyses remain exploratory |

### 3.4 Compute reality check: attention is small at 2K

`[AI-SUGGESTION]` This calculation is approximate and must be re-done with the actual implementation, but it changes how the thesis should frame efficiency.

Assume a 63.6M-parameter model, 12 layers, hidden size 512, 8 heads, a 512-token local window, and the standard approximation of about \(6N\) floating-point operations per token for forward plus backward training, where \(N\) is the parameter count. The feed-forward and projection work is roughly 382 MFLOPs per token. Causal attention work per token is roughly \(2 \cdot d \cdot n \cdot L\) for full attention, where \(d=512\), \(n\) is context length, and \(L=12\) layers. For local attention it is roughly \(2 \cdot d \cdot w \cdot L\), with \(w=512\).

| Context length | Full attention (MFLOPs/token) | Local attention, w=512 (MFLOPs/token) | Full total (MFLOPs/token) | Local total (MFLOPs/token) | Full ÷ local total |
|---:|---:|---:|---:|---:|---:|
| 2,048 | ~25 | ~6 | ~407 | ~388 | ~1.05× |
| 8,192 | ~101 | ~6 | ~483 | ~388 | ~1.24× |
| 32,768 | ~403 | ~6 | ~785 | ~388 | ~2.02× |

**Consequences:**

1. At 2,048 tokens, local attention saves only about **5% of total training compute**. A fixed hybrid and a 10%-global routed model save even less. Training-time speed is therefore **not** a convincing motivation at 2K.
2. At 8,192 tokens, local attention saves about **20%** of total compute; the fixed hybrid and a 10%-global routed model save about **16–18%**.
3. At 32,768 tokens, local attention saves about **half**; the fixed hybrid and routed models save about **42–46%**. The efficiency story belongs at **long inference contexts**, not at 2K training.
4. All five main runs will take roughly similar wall-clock time at 2K. The lab budget is dominated by tokens and model size, not by the attention pattern.
5. A reviewer may ask why the thesis trains at 2K if the cost motivation is weak there. The honest answer is lab memory and time; the thesis should state this limitation and evaluate efficiency at longer inference lengths.

`[UNRESOLVED]` Whether to train at 2,048 or 4,096 is a real design question. Training at 4,096 roughly doubles attention compute and activation memory, but makes the efficiency motivation stronger and tests longer dependencies. The conversation selected 2,048 for budget reasons; that choice is not final.

---

## 4. Proposed model architecture

### 4.1 Backbone

`[AI-SUGGESTION]` The backbone is a standard decoder-only transformer language model. The exact configuration below is a concrete proposal that lands inside the agreed 50–70M parameter range. It is **not** a finalized configuration.

`[CONTRADICTION → resolved]` The project-plan source reproduced in Part I (message 264, Part 2) specifies hidden size 768, 12 attention heads, and feed-forward size 3072. That is the earlier ~125M-parameter plan. The later scale reduction to fit the lab budget produced the ~63.6M configuration below. The earlier values remain in Part I as the historical record; the table below is the current proposal. See `decision_log.md` S2, S3, C1, and C15.

| Component | Proposed value | Notes |
|---|---|---|
| Architecture | Decoder-only transformer | GPT-style causal language model |
| Parameters | ~63.6M | Inside the 50–70M range from Session 12 |
| Layers | 12 | Same depth as GPT-2 small, narrower width |
| Hidden size \(d\) | 512 | 8 heads × 64 dimensions per head |
| Attention heads | 8 | Per layer |
| Feed-forward size | 2,048 | 4× hidden size, GELU |
| Normalization | Pre-layer-norm | Standard for stable training |
| Positional encoding | RoPE, base 10,000 | `[UNRESOLVED]` not finalized; see RQ4 confound |
| Vocabulary | 50,257 | GPT-2 BPE tokenizer, tied input/output embeddings |
| Context length | 2,048 tokens | Training length |
| Dropout | 0.0 | Pretraining at this scale usually uses little or no dropout |
| Bias terms | Included in linear layers | Simpler to match standard implementations |
| Tied embeddings | Yes | Saves ~25.7M parameters |

**Approximate parameter count:**

| Part | Calculation | Parameters |
|---|---|---:|
| Token embedding | 50,257 × 512 | 25,731,584 |
| Per layer: attention QKV | 3 × 512 × 512 + 3 × 512 | 787,968 |
| Per layer: attention output | 512 × 512 + 512 | 262,656 |
| Per layer: feed-forward | (512 × 2,048 + 2,048) + (2,048 × 512 + 512) | 2,099,712 |
| Per layer: two layer norms | 2 × (2 × 512) | 2,048 |
| Per layer total | | ~3,152,384 |
| 12 layers | 12 × 3,152,384 | 37,828,608 |
| Final layer norm | 2 × 512 | 1,024 |
| **Total** | | **~63,561,216 (63.6M)** |

`[ESTABLISHED]` The exact count depends on whether biases, dropout, and positional parameters are included. The important point is that all five models share the same backbone and differ only in the attention pattern. The router adds about 12,000 parameters (0.02%) if shared across heads, or about 98,000 (0.15%) if per-head.

### 4.2 The five attention variants

| Model | Attention pattern | What each token sees | Router? | Compute profile at 2K | Role |
|---|---|---|---|---|---|
| **Full** | Global causal | All earlier tokens | No | Highest, but only ~6% above local at 2K | Quality upper bound |
| **Local** | Sliding window, w=512 | Previous 512 tokens | No | Lowest | Cheap lower bound |
| **Fixed hybrid** | 5 local layers : 1 global layer | All earlier tokens in global layers; 512-window in local layers | No | Between local and full | Industrial-style baseline; layer-level allocation |
| **Routed soft** | Both branches computed; gates blend | Local window and all earlier tokens, blended | Yes | Higher than full (both branches) | Differentiable analysis model; not an efficiency model |
| **Routed hard** | One branch selected per token | Local window or all earlier tokens | Yes | Between local and full, depending on global fraction | Proposed efficient model |

`[CONTRADICTION]` The early proposal said the routed model would be compared “at equal compute” and would be cheaper. **Soft routing computes both branches, so it is more expensive than full attention, not cheaper.** Only hard routing can save computation, and even then only if the implementation actually skips the unselected branch. The thesis must not describe soft routing as an efficiency method.

### 4.3 Fixed hybrid placement

`[AI-SUGGESTION]` A 5:1 ratio over 12 layers is approximated by making layers 6 and 12 global (1-indexed) and the other ten layers local. This gives 10 local layers and 2 global layers, a 5:1 ratio. Alternative placements — for example, global layers at 3 and 9, or at 1 and 7 — are possible and may matter. The placement is a design choice, not a literature constant.

`[LITERATURE]` Production models such as Gemma 3 and gpt-oss reportedly use local/global interleaving ratios around 5:1. The exact ratios and layer placements must be verified in the original technical reports before being cited. See `literature_review.md`, Section 9.

### 4.4 Why the fixed hybrid is not a clean “equal compute” baseline

`[AI-SUGGESTION]` The fixed hybrid allocates global attention **by layer**: every token gets global attention in 2 of 12 layers, i.e. 16.7% of layers. The routed model allocates global attention **by token**: only a fraction of tokens get global attention in every layer. These are different allocation mechanisms, and their compute costs are not automatically equal.

- Fixed hybrid: global fraction of layers = 2/12 = 16.7%.
- Routed model with a 10% target: global fraction of tokens = 10% per layer.
- At 2K, the total compute difference between these two is small because attention is a small share of total compute.
- At 8K and beyond, the difference becomes material.

`[AI-SUGGESTION]` The comparison should therefore be reported as a **quality–compute frontier**, not as a single “equal compute” point. The routed model should be swept over several target global fractions (for example 5%, 10%, 16.7%, 25%) and compared with the fixed hybrid at its natural 16.7% layer fraction. The 10% target alone is not a fair single-point comparison.

### 4.5 Where routing is identifiable

`[ESTABLISHED]` For a causal model with a 512-token window, a token at position \(t < 512\) can see all of its predecessors in both the local and the global branch. If the two branches share the same QKV and output projections and differ only in the mask, as proposed, the two branches are **identical** for those tokens. Routing decisions at positions below the window size are then not meaningful and receive no useful routing signal. If the branches use separate projections, the outputs differ even when the mask is the same, and routing is identifiable at all positions; that variant must be analyzed separately.

`[AI-SUGGESTION]` Consequences for the design:

- Routing analysis should exclude, or separately report, tokens in the first 512 positions.
- Load-balancing statistics should be computed over tokens with \(t \ge 512\); otherwise the global fraction is diluted by tokens for which the choice does not matter.
- Compute accounting should count only tokens that can actually differ.
- The router may still produce gates for early tokens; those gates should be treated as unidentifiable, not as evidence about linguistic behavior.
- At 2,048 tokens, 75% of positions are at or beyond 512. At 8,192, 93.75% are. The routing problem is therefore relevant for most of a long sequence, but not for the first window.

### 4.6 Global branch subsumes local branch

`[ESTABLISHED]` Global causal attention over all earlier tokens includes the local window. A token that uses global attention can compute everything a local token can compute, plus more. Global attention is therefore at least as expressive as local attention for that token.

`[ESTABLISHED]` However, the softmax denominator includes the extra keys, so adding distant keys can change the weights on the local window. Global attention is a superset in **support**, not a guaranteed superset in **output**. This matters for interpreting why a token might prefer local attention: local attention can be sharper and less diluted, not merely cheaper.

`[AI-SUGGESTION]` This creates a strong collapse pressure toward global attention: the language-model loss can usually be reduced, or left unchanged, by giving a token more context. The router will not choose local attention just because local is cheaper unless an auxiliary pressure or a capacity constraint forces it. This is why the load-balancing loss and the target global fraction are central, and why “the router learns to save compute” cannot be assumed.

`[AI-SUGGESTION]` An alternative framing that may be more honest: the router is not learning “which attention is better” in an absolute sense; it is learning **which tokens can tolerate the cheaper approximation** under a fixed global budget. This framing should appear in the thesis.

---

## 5. Router design

### 5.1 Input and decision

`[AI-SUGGESTION]` At each layer, before attention, the router reads the token’s current hidden state \(h_t \in \mathbb{R}^{d}\). It produces two scores:

\[
s_t = W_r h_t + b_r, \qquad W_r \in \mathbb{R}^{2 \times d}, \quad b_r \in \mathbb{R}^{2}
\]

where row 1 is the local score and row 2 is the global score. The scores are converted to gates with a temperature-controlled softmax:

\[
g_t = \mathrm{softmax}(s_t / \tau), \qquad g_t = (g_{t,\text{local}}, g_{t,\text{global}})
\]

`[ESTABLISHED]` Softmax converts arbitrary scores into two positive numbers that sum to 1. A gate of 0.8 for global means the global branch receives 80% of the blend weight.

`[AI-SUGGESTION]` Proposed defaults: \(\tau = 1.0\) initially; zero-initialize \(W_r\) and \(b_r\) so the initial gates are 0.5/0.5. Zero initialization avoids an early bias toward either branch. Alternatives: initialize the global bias to a negative value to start local-heavy, or use a small random initialization. The choice interacts with the load-balancing loss and must be tested in the pilot.

### 5.2 Soft routing

\[
o_t = g_{t,\text{local}} \cdot \mathrm{Attn}_{\text{local}}(h_t) + g_{t,\text{global}} \cdot \mathrm{Attn}_{\text{global}}(h_t)
\]

`[ESTABLISHED]` This is differentiable end-to-end. The router receives gradients from the language-model loss through both branches.

`[AI-SUGGESTION]` Advantages: stable, no discrete gradient estimator, useful as a differentiable upper bound and for analysis. Disadvantages: both branches are computed, so it is the most expensive model; the gates may become near-binary or near-uniform; and the blend can create outputs that neither branch alone would produce, complicating interpretation.

`[UNRESOLVED]` Whether the soft model’s quality should be interpreted as an “upper bound” is not obvious. A soft blend is not necessarily better than either branch; it can also be worse because it mixes incompatible attention outputs. The thesis should call it a **differentiable reference model**, not an upper bound.

### 5.3 Hard routing

\[
b_t = \arg\max(g_t), \qquad o_t = \mathrm{Attn}_{b_t}(h_t)
\]

`[ESTABLISHED]` The argmax is not differentiable. The router’s parameters receive no gradient through the discrete choice unless a gradient estimator is used.

`[AI-SUGGESTION]` Two candidate remedies:

1. **Straight-through estimator (STE).** Use the hard branch in the forward pass, but in the backward pass pretend the gates were soft. This passes a gradient to the router while keeping the forward computation sparse.
2. **Gumbel-softmax.** Add Gumbel noise to the scores, apply softmax with a temperature that is annealed toward zero, and use the resulting soft sample. Early training explores; late training approaches a hard choice.

`[ESTABLISHED]` Both are standard techniques in the mixture-of-experts and sparse-attention literature. `[UNRESOLVED]` Which works better at 63M parameters and 0.5B tokens is unknown. The pilot must compare stability, global fraction, and validation loss.

### 5.4 Training-time versus inference-time routing

`[AI-SUGGESTION]` The router’s behavior can differ between training and inference:

- **Training:** soft or hard with STE/Gumbel; load-balancing loss active; target global fraction enforced.
- **Inference, unconstrained:** argmax or threshold on the gate; the global fraction is whatever the model chooses.
- **Inference, budgeted:** rank tokens by \(g_{t,\text{global}}\) and allow only the top \(p\%\) to use global attention; force the rest to local. This is the RQ3 intervention.

`[UNRESOLVED]` Whether the model is trained with the same mechanism it uses at inference is a serious design question. Training with soft gates and testing with hard top-\(p\) gates creates a train–test mismatch. The thesis should either train hard (with STE/Gumbel) or explicitly study the mismatch.

### 5.5 Router granularity

`[AI-SUGGESTION]` The main model uses **one router per layer, shared across all heads**. Each token gets one local/global decision per layer, and that decision applies to all 8 heads. Alternatives:

- **Per-head router:** each head decides independently. More expressive, more parameters, more complex analysis.
- **Per-block router:** decisions are made for blocks of tokens (for example 64), which is more hardware-friendly but no longer per-token.
- **Per-layer router with a shared decision across tokens:** equivalent to a learned fixed hybrid; not the thesis.

`[LITERATURE]` LoGo reportedly shares the routing decision across heads in a layer. `[UNRESOLVED]` The thesis has not decided whether to follow that choice or test per-head routing as an ablation. This affects both novelty and implementation difficulty.

### 5.6 Load-balancing loss

`[ESTABLISHED]` A router trained only on the language-model loss tends to collapse: most tokens choose the same branch. In this setting the likely collapse is toward global attention, because global attention is a superset of local attention.

`[AI-SUGGESTION]` The proposed auxiliary loss is a simple squared deviation between the realized global fraction \(\hat{f}\) and a target fraction \(f^\*\):

\[
L_{\text{balance}} = (\hat{f} - f^\*)^2
\]

with total loss:

\[
L = L_{\text{LM}} + \lambda L_{\text{balance}}
\]

Proposed starting values: \(f^\* = 0.10\), \(\lambda \in \{0.01, 0.05, 0.1\}\). These are not finalized.

`[ESTABLISHED]` The canonical Switch Transformer load-balancing loss uses both the fraction of tokens dispatched to each expert and the mean gate probability for each expert. The simpler squared-deviation form is a legitimate simplification for a two-branch thesis, but it should be cited correctly and its limitations acknowledged. `[LITERATURE]` Switch Transformer: Fedus, Zoph, Shazeer (2021), arXiv:2101.03961 (AI-recalled; verify).

`[AI-SUGGESTION]` Important details:

- Compute \(\hat{f}\) only over tokens with \(t \ge w\), because earlier tokens cannot differ.
- Decide whether \(\hat{f}\) is computed per layer, averaged over layers, or both. Per-layer balancing prevents some layers from becoming all-global while others are all-local.
- The loss is non-differentiable through the hard count. Use the mean gate probability as a differentiable surrogate, or use a soft count during training.
- A target of 10% is a compute-budget choice, not a claim that 10% is linguistically correct.
- Too large a \(\lambda\) can distort the language-model objective and hurt quality. The pilot should sweep \(\lambda\) on a short run.

### 5.7 Alternatives to the load-balancing loss

`[AI-SUGGESTION]` The thesis may compare:

1. **No auxiliary loss.** The router is free; collapse is likely.
2. **Squared-deviation loss.** Simple, interpretable, but a global target may be too coarse.
3. **Switch-style loss.** Uses both assignment fraction and mean gate probability; more standard.
4. **Fixed threshold.** Route global if \(g_{t,\text{global}} > \tau_g\); tune \(\tau_g\) on validation. No auxiliary loss, but the global fraction is uncontrolled during training.
5. **Adaptive threshold.** Update a layer-specific threshold to track a target fraction, following the idea reported for LoGo. This adds a controller and hyperparameters.
6. **Capacity factor.** Allow at most \(k\) global tokens per batch or per block; drop or reroute excess tokens. Common in MoE, but introduces token dropping.

`[UNRESOLVED]` The main model’s balancing mechanism is not chosen. The thesis plan mentions a load-balancing loss, but the literature’s closest work uses an adaptive threshold. A direct comparison is a possible contribution if budget allows.

### 5.8 Collapse diagnostics

`[AI-SUGGESTION]` Log the following during training:

- global fraction per layer, over tokens \(t \ge w\);
- mean and standard deviation of \(g_{t,\text{global}}\);
- histogram of gates;
- entropy of the gate distribution;
- fraction of tokens with \(g_{t,\text{global}} > 0.9\) and \(< 0.1\);
- correlation between gate value and position, frequency, and token category;
- number of layers that are effectively all-local or all-global.

`[AI-SUGGESTION]` Collapse triggers for the pilot:

- global fraction above 90% or below 1% for more than a fixed number of steps;
- gate entropy near zero in most layers;
- validation loss diverging while the balancing loss falls;
- router gradients near zero.

The response should be documented, not silently tuned: increase \(\lambda\), change initialization, use progressive masking, or switch the gradient estimator.

---

## 6. Training objective and optimization

### 6.1 Language-model loss

`[ESTABLISHED]` The model is trained with next-token prediction and cross-entropy loss:

\[
L_{\text{LM}} = -\frac{1}{T}\sum_{t=1}^{T}\log p_\theta(x_t \mid x_{<t})
\]

where \(T\) is the number of predicted tokens. Lower loss means the model assigns more probability to the correct next token. Perplexity is \(\exp(L_{\text{LM}})\).

### 6.2 Total loss

`[AI-SUGGESTION]`

\[
L = L_{\text{LM}} + \lambda L_{\text{balance}}
\]

No entropy regularization, z-loss, or router dropout is proposed in the main configuration. Those are optional ablations, not requirements.

### 6.3 Optimizer and schedule

`[AI-SUGGESTION]` Proposed starting recipe, to be validated in the pilot:

| Hyperparameter | Proposed value | Notes |
|---|---|---|
| Optimizer | AdamW | Standard for transformers |
| \(\beta_1, \beta_2\) | 0.9, 0.95 | Common for language models; GPT-2 used 0.9, 0.999 |
| \(\epsilon\) | \(1\times10^{-8}\) | Standard |
| Weight decay | 0.1 | Applied to matrices, not to biases, norms, or embeddings |
| Peak learning rate | \(3\times10^{-4}\) | For a 63M model; may be high or low |
| Warmup | 100–200 steps | About 2–5% of a 3,800-step run |
| Schedule | Cosine decay to 10% of peak | Standard |
| Gradient clipping | 1.0 | Global norm |
| Batch size | 131,072 tokens per step | 64 sequences × 2,048 tokens |
| Micro-batch | 8 sequences | Adjust to memory |
| Gradient accumulation | 8 | 8 × 8 × 2,048 = 131,072 tokens |
| Training tokens | 500,000,000 | About 3,815 steps |
| Precision | bf16 if supported, else fp16 with loss scaling | RTX 3060 supports bf16; GTX 1660 does not |
| Gradient checkpointing | Off if memory allows; on if needed | Trades compute for memory |

`[ESTABLISHED]` The effective batch size in tokens is micro-batch size × sequence length × gradient accumulation steps. The number of optimizer steps is total tokens ÷ tokens per step.

`[AI-SUGGESTION]` A 131k-token batch yields about 3,815 steps for 0.5B tokens. A 0.5M-token batch would yield only about 1,000 steps, which is likely too few for stable convergence at this scale. The pilot should compare step counts and loss curves, not assume.

### 6.4 No hyperparameter search

`[AI-SUGGESTION]` The lab budget does not allow a full hyperparameter search. The plan is to:

1. validate one recipe on the full-attention model at a short budget (for example 50M tokens);
2. use the same recipe for all five models;
3. document that the baselines may be under-tuned, which is a limitation;
4. avoid tuning each model separately, because that would confound the comparison.

`[UNRESOLVED]` Whether to tune the learning rate on the full-attention baseline only, or to use a small shared sweep, is not decided. A shared sweep is fairer but costs lab time.

### 6.5 Precision and stability

`[ESTABLISHED]` bf16 has a wider exponent range than fp16 and is generally more stable. The RTX 3060 is Ampere-generation and supports bf16. The GTX 1660 is Turing-generation and does not. On the GTX 1660, fp16 training may require loss scaling and can overflow; fp32 is safer but slower.

`[AI-SUGGESTION]` The lab runs should use bf16 if available. The home pilot should use fp32 or fp16 with a gradient scaler, and the difference should be documented. Numerical differences between home and lab are a reproducibility risk.

### 6.6 Checkpointing

`[AI-SUGGESTION]` Save a checkpoint every 30 minutes and at the end of each run. A checkpoint should contain:

- model state dict;
- optimizer state dict;
- learning-rate scheduler state;
- current step and tokens seen;
- random-number-generator states for Python, NumPy, and PyTorch;
- data sampler position or epoch;
- config and git commit hash;
- validation loss history;
- routing statistics summary.

Write atomically: save to a temporary file, flush, then rename. Keep the last two checkpoints plus the best-validation checkpoint. Test resume at least once before the lab sprint.

---

## 7. Baselines and comparison conditions

### 7.1 Main baselines

`[AI-SUGGESTION]`

| ID | Model | Purpose | Why it is included | Main weakness as a baseline |
|---|---|---|---|---|
| B1 | Full attention | Quality upper bound | Standard transformer; no sparsity confound | Most expensive at long context |
| B2 | Pure local, w=512 | Cheap lower bound | Tests how much long-range context matters | Cannot reach beyond 512 tokens directly |
| B3 | Fixed 5:1 hybrid | Industrial-style layer-level allocation | Matches reported production practice; tests whether learned token-level allocation adds value | Pattern is hand-chosen; placement arbitrary |
| B4 | Routed soft | Differentiable reference | Tests whether end-to-end soft routing can match full quality | Computes both branches; not efficient |
| B5 | Routed hard | Proposed efficient model | Tests whether discrete per-token routing can match quality at lower cost | Discrete gradients; possible collapse |

### 7.2 Additional analysis conditions (not main runs unless budget allows)

`[AI-SUGGESTION]`

| ID | Condition | Purpose | Cost | Priority |
|---|---|---|---|---|
| C1 | Random token routing at the same global fraction as routed hard | Isolates learned selection from mere token sparsity | One run or inference-only modification | High |
| C2 | Position-only routing (for example, global for every k-th token) | Tests whether the router learned anything beyond position | Inference-only | High |
| C3 | Frequency-only routing (global for rarest tokens) | Tests a simple linguistic heuristic | Inference-only | Medium |
| C4 | Oracle routing | Upper bound on what perfect per-token selection could achieve | Requires full-attention model and loss comparisons; inference-only | Medium |
| C5 | Fixed hybrid at several layer ratios (3:1, 7:1, 1:1) | Maps the layer-level quality–compute frontier | Several runs | Low/medium |
| C6 | Routed model at several target global fractions | Maps the token-level quality–compute frontier | Several runs or inference sweeps | High for RQ3 |

`[AI-SUGGESTION]` Random routing is the single most important additional control. Without it, a routed model that beats a fixed hybrid could be winning simply because token-level sparsity is better than layer-level sparsity, not because the router learned anything. The thesis should include random routing at least as an inference-time analysis.

### 7.3 Oracle routing: definition and limits

`[AI-SUGGESTION]` An oracle would need to know, for each token, how much the loss would change if the token were forced local versus global. One approximation:

1. Train a full-attention model.
2. For each token, compute the loss under full attention and under a local-only intervention.
3. Define the “benefit of global” as the loss increase when the token is forced local.
4. Route the top-\(p\)% highest-benefit tokens to global.

This is not a trainable router and it uses information unavailable at inference. It is an analysis tool to estimate the gap between learned and ideal allocation. It is expensive and should be optional.

### 7.4 Why LoGo, NSA, and MoBA are not reproduced

`[AI-SUGGESTION]`

- LoGo trains at 200M–3.3B parameters on 20 tokens per parameter, with Triton kernels and large data. Reproducing it is outside the lab budget.
- NSA and MoBA use multi-branch designs, custom kernels, and large-scale pretraining. Reproducing them would change the thesis from a minimal controlled study into a systems project.
- The thesis should cite their reported results qualitatively and explain why a direct numerical comparison is not valid at 63M parameters and 0.5B tokens.

`[LITERATURE]` LoGo is the closest prior work and must be cited explicitly. See `literature_review.md`, Section 6. The thesis must not present the core mechanism as new.

### 7.5 The “equal compute” problem

`[CONTRADICTION]` The early proposal promised comparisons “at equal compute.” The models are not equal-compute:

- Full attention: highest attention compute.
- Local: lowest attention compute.
- Fixed hybrid: between the two.
- Routed soft: higher than full because both branches are computed.
- Routed hard: depends on the realized global fraction and on whether the implementation truly skips the local branch.

At 2K, the differences are small in total compute (Section 3.4), so “equal tokens and equal parameters” is approximately “equal compute” for the non-soft models. But that is an accident of the 2K regime, not a general property.

`[AI-SUGGESTION]` The thesis should:

1. fix parameters and training tokens;
2. measure training FLOPs analytically and wall-clock empirically;
3. plot quality against measured compute, not assume equality;
4. describe soft routing as a non-efficiency reference;
5. avoid the phrase “equal compute” unless a specific matching procedure is defined.

`[UNRESOLVED]` Whether to add a compute-matched condition by varying tokens or model width is not decided. It would strengthen RQ1 but add runs.

---

## 8. Ablations

### 8.1 Prioritized ablation menu

`[AI-SUGGESTION]` The conversation proposed 2–4 ablation groups. The table below is a menu; only a subset can be run. Costs assume 0.5B tokens per run and 11–19 hours per run on the lab GPU; ablation runs could be shortened to 0.25B tokens if necessary, but then they are not directly comparable to the main runs.

| ID | Factor | Levels | New runs | Question | Priority | Main confound |
|---|---|---|---|---|---|---|
| A1 | Balancing mechanism | No auxiliary loss; squared-deviation loss; Switch-style loss; fixed threshold; adaptive threshold | 4–5 | Does the balancing method change quality, collapse, and routing? | High | Each method has its own hyperparameters |
| A2 | Target global fraction | 5%, 10%, 16.7%, 25%, 50% | 4 | What is the quality–budget frontier? | High | Changes compute; compare on frontier |
| A3 | Local window | 128, 256, 512, 1,024 | 3 | How much does window size drive quality and routing? | Medium/high | Changes compute and receptive field |
| A4 | Router granularity | Shared across heads vs per-head | 1 | Does head-specific routing help? | Medium | More parameters; harder analysis |
| A5 | Router input/capacity | Hidden state linear vs query-vector linear vs small MLP | 1–2 | Is a linear hidden-state router sufficient? | Medium | More parameters; interpretability |
| A6 | Global branch projections | Shared QKV vs separate QKV for global | 1 | Does branch-specific projection matter? | Low/medium | More parameters; LoGo uses decoupling |
| A7 | Progressive masking | On vs off | 1 | Does starting all-global stabilize hard routing? | Medium | Training schedule confound |
| A8 | Gradient estimator | STE vs Gumbel-softmax | 1 | Which trains hard routing more stably? | High if hard routing is primary | Different noise and temperature schedules |
| A9 | Positional encoding | RoPE vs learned absolute vs ALiBi | 2 | How much of RQ4 is positional encoding? | High for RQ4 | Changes the backbone, not just routing |

`[CONTRADICTION]` “2–4 ablation groups” is not the same as “2–4 ablation runs.” A group can contain several runs. If each group has 3–5 levels, the total is 6–20 runs, which does not fit the 90–140 GPU-hour budget. The thesis must choose a small number of **individual runs**, not a large number of full groups.

### 8.2 Minimum viable ablation set

`[AI-SUGGESTION]` If only two ablation runs are possible, choose:

1. **No load-balancing loss** — tests whether the balancing mechanism is necessary and whether collapse occurs.
2. **Target global fraction at 25%** — tests the sensitivity of quality to the budget and provides a second point on the frontier.

If four runs are possible, add:

3. **Window size 128** — tests whether the 512 window is doing most of the work and connects to LoGo’s reported 128 window.
4. **Per-head routing** — tests whether one decision per layer is too coarse.

`[UNRESOLVED]` The final ablation set must be chosen after the pilot, when throughput and collapse behavior are known. Choosing it now would be a guess.

### 8.3 Ablation reporting

`[AI-SUGGESTION]` Every ablation should report:

- validation loss/perplexity at the same token budget;
- global fraction and gate entropy;
- routing statistics by layer and category;
- measured FLOPs and wall-clock;
- whether the run collapsed or diverged;
- the exact config and seed.

Ablations run at a shorter token budget must be labeled as such and must not be mixed with main-run comparisons without a caveat.

---

## 9. Analysis methods

### 9.1 RQ1 — quality and compute

**Primary metric.** `[AI-SUGGESTION]` Validation cross-entropy loss on a held-out split of the pretraining corpus, reported as perplexity. Perplexity is comparable only because all models use the same tokenizer and evaluation data.

**Secondary metrics.**

- WikiText-103 test perplexity (standard external reference).
- PG-19 test perplexity (long-form books).
- Zero-shot accuracy on Lambada, PIQA, HellaSwag, WinoGrande, ARC-Easy, ARC-Challenge.
- Bits-per-byte on the same text, which is tokenizer-independent and useful for external comparison.

**Compute metrics.**

- Analytical FLOPs per token and total training FLOPs.
- Measured wall-clock time per 1,000 steps and total run time.
- Tokens per second.
- Peak GPU memory.
- Inference latency at 2K, 4K, 8K, and 16K, with batch size 1 and with batching.

**Statistical analysis.**

- Report every seed’s final loss, not only the mean.
- Mean ± standard deviation across seeds.
- Paired bootstrap confidence intervals over evaluation batches for a single run.
- For seed-level comparisons, use the range and a paired difference if the same seeds are used across models.
- Pre-specify the primary contrast: routed hard vs full, and routed hard vs fixed hybrid. Treat other contrasts as secondary.
- Do not claim statistical significance with two seeds unless the effect is much larger than the seed range.

**Non-inferiority framing.** `[UNRESOLVED]` The thesis needs a margin, for example “routed hard is no more than 2% worse in perplexity than full attention.” The margin should be justified before seeing results, not chosen after.

**Learning curves.** Plot validation loss against tokens seen and against estimated FLOPs. A single final point can hide differences in convergence speed.

### 9.2 RQ2 — what the router learns

**Data collection.**

`[AI-SUGGESTION]` Run a trained checkpoint over a held-out analysis corpus of about 1–5 million tokens. For every token and layer, record:

- position in the sequence;
- layer index;
- gate values \(g_{t,\text{local}}, g_{t,\text{global}}\);
- chosen branch under hard routing;
- token ID and decoded string;
- token frequency rank in the training corpus;
- part of speech and named-entity tag, if available;
- paragraph boundary indicator;
- whether the token is a pronoun/demonstrative from a fixed list;
- attention mass beyond the local window (for global tokens);
- loss under the learned routing and under forced local/global routing (for a sample).

**Category definitions.** `[AI-SUGGESTION]`

| Category | Operational definition | Why it might need global context | Labeling method |
|---|---|---|---|
| Rare words | Token frequency rank below a threshold, or word frequency below a threshold | Meaning may depend on earlier definition or entity | Corpus frequency table |
| Paragraph-initial tokens | First token after a paragraph break | The previous paragraph may be a different topic | Source formatting or blank-line detection |
| Coreference anchors | Pronouns and demonstratives such as he, she, it, they, this, that, these, those | Referent may be far back | Fixed list plus optional coreference tool |
| Named entities | Person, organization, location, product names | Entity attributes may be introduced earlier | spaCy NER or similar |
| Function words | Determiners, prepositions, conjunctions, auxiliary verbs | Usually predictable from local syntax | POS tagger |
| Numerals and dates | Digits and date expressions | May refer to earlier quantities | Regex plus POS |
| Tokens after a long dependency | Tokens whose syntactic head is more than 512 tokens back | Direct long-range dependency | Dependency parser, if available |

`[UNRESOLVED]` The exact thresholds and tools are not chosen. spaCy is a practical default, but its coreference support is limited. A manually annotated subset of a few hundred tokens may be needed to validate the automatic labels.

**Statistical analysis.**

- Compare mean global gate and global selection rate across categories, with confidence intervals clustered by document.
- Control for position and frequency using a logistic regression or mixed-effects model: global selection ~ category + position + log frequency + layer + (1 | document). This separates “rare words use global” from “late positions use global.”
- Report layer-wise patterns; do not average all layers into one number.
- Report seed-to-seed consistency of the category effects.
- Use permutation tests or bootstrap tests, and correct for multiple categories.
- Pre-register the primary categories to avoid post-hoc storytelling.

**Attention-distance analysis.**

`[AI-SUGGESTION]` For global tokens, measure the fraction of attention mass assigned to keys beyond the local window. If global tokens put almost all mass inside the window, the router is spending global compute without using distant information. Compare this with local tokens and with full-attention tokens. This is a direct mechanistic check on whether routing is functionally meaningful.

**Causal intervention.**

`[AI-SUGGESTION]` For a sample of tokens, compare the language-model loss under:

1. the learned routing;
2. forcing the token to local;
3. forcing the token to global;
4. random routing at the same global fraction.

If forcing local on a global-routed token causes a large loss increase, global attention is doing useful work for that token. If forcing global on a local-routed token causes little or no improvement, the router’s local choice is reasonable. If forcing global on local tokens **improves** loss substantially, the router is under-allocating global attention and the budget is too tight.

`[AI-SUGGESTION]` This intervention is one of the strongest differentiators from a purely qualitative routing analysis. It should be included if time allows.

**Qualitative case studies.** Show a small number of sequences with token-level routing decisions and attention maps. Case studies illustrate; they do not establish a general claim. They must be selected by a pre-defined rule, not cherry-picked.

### 9.3 RQ3 — inference-time budget control

**Procedure.**

`[AI-SUGGESTION]` For a trained routed model:

1. Run a forward pass on an evaluation sequence and record \(g_{t,\text{global}}\) for every token and layer.
2. Choose a budget \(p\) (the percentage of tokens allowed global attention).
3. For each layer, rank tokens by \(g_{t,\text{global}}\) and allow the top \(p\)% to use global; force the rest to local.
4. Compute the output and the loss.
5. Sweep \(p \in \{0, 1, 5, 10, 16.7, 25, 50, 100\}\).
6. Repeat for several sequences and seeds; average.

`[AI-SUGGESTION]` Important details:

- Ranking can be done per sequence or per batch. Per-sequence ranking is more natural for deployment; per-batch ranking is cheaper but couples examples.
- Tokens with \(t < w\) should be excluded from the budget count, because both branches are identical there.
- The budget can be applied per layer or globally across layers. Per-layer budgets give finer control but more hyperparameters.
- The top-\(p\) selection is a hard intervention; the model was not trained with it. This is a train–test mismatch and may hurt quality.
- Measure actual compute with the same mask used for evaluation. If the implementation computes both branches and then masks, the wall-clock cost will not drop even though the FLOP count does.

**Comparisons.**

- Routed model at budget \(p\).
- Random token selection at the same \(p\).
- Fixed hybrid at a layer ratio with approximately the same average global fraction.
- Full attention and pure local as endpoints.
- Oracle top-\(p\) using the forced-routing loss benefit, if available.

**Metrics.**

- Validation loss/perplexity versus \(p\).
- Validation loss/perplexity versus measured FLOPs.
- Validation loss/perplexity versus wall-clock latency.
- NIAH/RULER accuracy versus \(p\).
- Area under the quality–compute curve.
- Global fraction actually realized versus target \(p\).

`[UNRESOLVED]` Whether the budget should be expressed as a fraction of tokens, a fraction of attention FLOPs, or a fraction of wall-clock time is not decided. These are not equivalent because global tokens at late positions cost more than global tokens at early positions.

### 9.4 RQ4 — length generalization

**Procedure.**

`[AI-SUGGESTION]` Train at 2,048 tokens. Evaluate the same checkpoint at 2,048, 4,096, and 8,192 tokens without any length-extension training, position interpolation, or fine-tuning.

**Metrics.**

- Validation loss/perplexity at each length, using a fixed sliding-window protocol.
- Perplexity ratio relative to the 2K result.
- NIAH accuracy at each length.
- Routing global fraction and gate entropy versus position.
- Attention mass beyond the training window.
- Whether routing decisions become degenerate (all-global or all-local) at long positions.

**Controls.**

- Full attention at the same lengths: it also degrades if the positional encoding cannot extrapolate.
- Pure local: its receptive field is fixed, so its degradation is a lower bound on long-range ability.
- Fixed hybrid: its layer pattern is fixed, so any change is due to length, not routing.
- A positional-encoding ablation (RoPE vs learned absolute vs ALiBi) if budget allows. Without it, RQ4 may be measuring the positional encoding rather than the router.

`[CONTRADICTION]` The conversation proposed RoPE “for better length generalization” but also considered GPT-2-style learned positions for convenience. If learned absolute positions are used, the model cannot represent positions beyond 2,048, and RQ4 is largely uninterpretable. The positional encoding must be chosen before the main runs, not after.

`[UNRESOLVED]` Whether 8,192 is a fair zero-shot length for a model trained at 2,048 with RoPE is unknown. RoPE can extrapolate somewhat, but quality often degrades. The thesis should report the degradation honestly and not assume that routing is the cause.

### 9.5 Efficiency analysis

`[AI-SUGGESTION]` Report:

- analytical FLOPs for training and inference, with the formula and assumptions;
- measured wall-clock time on the lab GPU and, if possible, the home GPU;
- tokens per second for training;
- prefill latency and decode latency for inference at 2K, 4K, 8K, 16K;
- peak memory;
- batch size and sequence length for every measurement;
- warm-up runs and median of several measurements;
- whether the implementation actually skips the unselected branch.

`[ESTABLISHED]` Theoretical FLOP savings do not automatically become wall-clock savings. Kernel launch overhead, memory bandwidth, masking, gather/scatter, and batch effects can erase the benefit. A thesis that claims efficiency must measure it.

### 9.6 Statistical and reporting plan

`[AI-SUGGESTION]`

- Pre-register the primary contrasts and the non-inferiority margin before the main runs.
- Report all runs, including failed or diverged runs, with the reason.
- Report seed-level points, not only aggregate bars.
- Use confidence intervals, not only p-values.
- Distinguish confirmatory analyses from exploratory analyses.
- Do not compare absolute numbers across tokenizers or training corpora.
- Keep an analysis log with the date, code version, checkpoint, and command for every figure.

---

## 10. Threats to validity

### 10.1 Construct validity

| Threat | Why it matters | Mitigation | Residual risk |
|---|---|---|---|
| Perplexity is not the same as usefulness | A model can improve perplexity without becoming better at long-range tasks | Add NIAH/RULER and targeted diagnostics | Benchmarks at 63M are noisy |
| Zero-shot benchmarks may be near chance | A 63M model may not show meaningful accuracy differences | Report them, but do not make them the primary evidence; use perplexity and synthetic tasks | Downstream conclusions may be weak |
| “Global attention” is measured by a mask, not by understanding | A token may be allowed global attention but not use distant information | Attention-distance analysis; causal interventions | Mechanism remains partly opaque |
| Router categories are heuristic | Rare-word and paragraph labels may not match linguistic intuition | Manual validation subset; control for position and frequency | Label noise |
| “Compute” has several meanings | FLOPs, wall-clock, memory, and energy can diverge | Report all; define each metric | One metric may tell a different story |

### 10.2 Internal validity

| Threat | Why it matters | Mitigation | Residual risk |
|---|---|---|---|
| Parameter-count differences | Router adds parameters; fixed hybrid may differ slightly | Report exact counts; router is <0.2% | Small but nonzero |
| Compute differences | Soft routing is more expensive; hard routing may not save wall-clock | Measure and report; do not claim equal compute | Attention is a small share at 2K |
| Data-order differences | Different seeds change the data order | Same seed → same order across models | Seed effects remain |
| Positional-encoding confound | RQ4 may measure positions, not routing | One scheme for all models; optional ablation | Scheme choice affects all results |
| Router initialization | Initial gates affect early training and collapse | Fixed initialization; pilot comparison | Initialization may interact with balancing |
| Early stopping or run selection | Choosing the best checkpoint per model biases results | Fixed token budget; report final and best-val separately | Best-val selection is still a choice |
| Implementation bugs | A masking bug can make local attention leak future tokens or global attention miss tokens | Unit tests; reference comparisons; tiny overfit tests | Bugs can survive tests |
| Evaluation contamination | Pretraining data may contain evaluation text | Deduplication; n-gram overlap check | Cannot prove zero overlap |

### 10.3 External validity

| Threat | Why it matters | Mitigation | Residual risk |
|---|---|---|---|
| Small scale | 63M parameters and 0.5B tokens are far below modern LLMs | Frame as a controlled study, not a scaling claim | Results may not transfer |
| Undertraining | 0.5B tokens is about 8 tokens per parameter, below the 20:1 guideline | Report the token/parameter ratio; avoid strong quality claims | Differences may be noise |
| One corpus | FineWeb-Edu or C4 may not represent all text | Evaluate on WikiText and PG-19; acknowledge | Domain shift |
| English only | The tokenizer and data are English | State the scope | No multilingual claims |
| Academic hardware | One consumer GPU; no custom kernels | Release code; report limitations | Efficiency results are hardware-specific |
| Time period | The literature is moving quickly; LoGo is a 2026 preprint | Date the review; check for new work before submission | A newer paper may subsume the thesis |

### 10.4 Statistical conclusion validity

| Threat | Why it matters | Mitigation | Residual risk |
|---|---|---|---|
| Few seeds | 2–4 seeds give unstable variance estimates | Report individual seeds; use paired comparisons | Cannot estimate tail risk |
| Multiple comparisons | Four RQs and many metrics inflate false positives | Pre-specify primary contrasts; correct secondary tests | Exploratory findings remain |
| Small effect sizes | Attention changes may produce tiny differences at 2K | Use learning curves and targeted tasks; report CIs | A null result may be uninformative |
| Seed–model interaction | Some models may benefit from particular seeds | Same seed set across models where possible | Missing cells |
| Evaluation-batch correlation | Tokens within a document are correlated | Cluster bootstrap by document | Complex dependence |

### 10.5 Novelty and examiner risk

| Threat | Why it matters | Mitigation | Residual risk |
|---|---|---|---|
| LoGo already does token-level routing | The core mechanism is not novel | Cite LoGo; position as controlled study and analysis | Examiner may still see it as incremental |
| LoGo may add interpretability or budget control | The claimed differentiators may be weaker than believed | Verify the LoGo paper and any follow-up work before writing | The gap may close |
| Small-scale results may not impress | 63M models are far from LLM scale | Emphasize controlled comparison, reproducibility, and analysis | Perceived as a toy study |
| Thesis program may require a novel mechanism | An empirical study may not satisfy the requirement | Ask the supervisor early | Topic may need revision |
| Negative results | The router may not beat baselines | Pre-plan a null-result narrative; the analysis still has value | Examiner may see the thesis as failed |

### 10.6 What would falsify each hypothesis

`[AI-SUGGESTION]`

- **H1:** Routed hard is more than the pre-specified margin worse than full attention, or no better than the fixed hybrid at comparable compute, across seeds.
- **H2:** Category effects disappear after controlling for position and frequency, or forcing the opposite branch barely changes the loss.
- **H3:** Learned allocation is indistinguishable from random allocation at matched budgets, or quality collapses before any meaningful compute saving.
- **H4:** All models degrade at the same rate beyond 2K, and the degradation is explained by positional encoding rather than routing.

A falsified hypothesis is a result. The thesis should report it clearly rather than reframe it after the fact.

---

## 11. Ethics, data, and reproducibility

### 11.1 Data and licensing

`[UNRESOLVED]` The pretraining corpus is not finalized. FineWeb-Edu and C4 have different licenses, filtering, and availability. Before training:

- confirm the dataset license permits research use and redistribution of derived tokenized data (or do not redistribute it);
- record the dataset version, download date, and preprocessing hash;
- remove personal data where feasible;
- document any filtering.

`[AI-SUGGESTION]` The thesis is a language-modeling study on public text. It does not involve human subjects, but it may generate text that reflects biases in the corpus. A short ethics/limitations section should acknowledge this.

### 11.2 Compute and energy

`[AI-SUGGESTION]` Report the estimated GPU hours and, if possible, the energy use. The lab budget is small by modern standards, but the thesis should not ignore the cost.

### 11.3 Code and artifact release

`[AI-SUGGESTION]` Release:

- training and evaluation code;
- config files for every run;
- tokenizer and data preprocessing scripts (not necessarily the data);
- analysis notebooks/scripts;
- checkpoint metadata and, if permitted, model checkpoints;
- a README with reproduction commands and expected runtimes.

`[UNRESOLVED]` Whether the university permits public code release, and whether checkpoints can be shared, is not known.

### 11.4 AI assistance disclosure

`[UNRESOLVED]` The conversation used an AI assistant for literature analysis, planning, and drafting. The university’s policy on AI-assisted writing and code is unknown. The thesis should disclose AI assistance according to the applicable policy. The knowledge base itself is AI-generated and must be verified before submission.

### 11.5 Reproducibility checklist

`[AI-SUGGESTION]`

- [ ] Git commit hash recorded for every run.
- [ ] Python and PyTorch versions recorded.
- [ ] CUDA and driver versions recorded.
- [ ] Hardware model and GPU memory recorded.
- [ ] Dataset version and preprocessing hash recorded.
- [ ] Tokenizer version recorded.
- [ ] All hyperparameters in a config file, not in code.
- [ ] All seeds recorded.
- [ ] Data order and sampler state saved in checkpoints.
- [ ] Training logs and validation logs saved.
- [ ] Evaluation commands and harness versions saved.
- [ ] Figures generated by scripts, not by hand.
- [ ] Every table has a script that reproduces it.
- [ ] Failed runs recorded with the failure reason.

---

## 12. Pending decisions that block protocol freeze

`[UNRESOLVED]` The following must be resolved before the main runs. Each is tracked in `open_questions.md` and `decision_log.md`.

| # | Decision | Options | Why it blocks | Proposed resolution gate |
|---|---|---|---|---|
| M1 | Supervisor approval and thesis requirements | Approved / revise / unknown | Entire project | Before any implementation |
| M2 | Novelty positioning | Empirical study / add mechanism / extend LoGo | Related work and contributions | Before protocol freeze |
| M3 | Primary routing mode | Soft / hard / both | Run matrix and claims | After pilot |
| M4 | Balancing mechanism | None / squared loss / Switch-style / fixed / adaptive threshold | Training stability and compute | After pilot |
| M5 | Target global fraction | 5% / 10% / 16.7% / 25% / sweep | Compute and quality | After pilot and budget check |
| M6 | Local window | 128 / 256 / 512 / 1,024 | Compute, quality, comparability | Before main runs |
| M7 | Training length | 2,048 / 4,096 | Efficiency relevance, memory, time | Before main runs |
| M8 | Positional encoding | RoPE / learned absolute / ALiBi | RQ4 validity | Before main runs |
| M9 | Tokenizer | GPT-2 / Llama / other | Comparability and vocab size | Before data preprocessing |
| M10 | Pretraining corpus | FineWeb-Edu / C4 / other | Data license, quality, availability | Before data preprocessing |
| M11 | Seed count | 1 / 2 / 3 / 4 | Statistical claims and budget | After throughput pilot |
| M12 | Ablation set | 2 / 4 / more runs | Budget and scope | After main runs start |
| M13 | Compute-matching procedure | Equal params+tokens / equal FLOPs / frontier | RQ1 interpretation | Before main runs |
| M14 | Evaluation suite | Full / reduced | Time and relevance at 63M | Before evaluation |
| M15 | Non-inferiority margin | 1% / 2% / 5% perplexity | Falsifiability of H1 | Before main runs |
| M16 | Hard-routing implementation | STE / Gumbel / both | Stability and gradient flow | After pilot |
| M17 | Wall-clock efficiency implementation | Dense mask / gather-scatter / FlexAttention / no speedup claim | RQ3 and efficiency claims | After pilot |
| M18 | Data order across models | Same per seed / independent | Variance control | Before main runs |

---

## 13. One-page protocol summary

`[AI-SUGGESTION]` This is the proposed protocol in brief. It is **not** approved and **not** frozen.

**Models.** Five 63M-parameter decoder-only transformers: full attention, local w=512, fixed 5:1 hybrid (global layers 6 and 12), routed soft, routed hard.

**Router.** Per layer, per token, shared across heads; linear 2×512 layer on the pre-attention hidden state; softmax with temperature; zero-initialized; load-balancing loss with target 10% global (to be tuned); STE or Gumbel for hard routing.

**Data.** 0.5B tokens from FineWeb-Edu or C4 (not finalized), GPT-2 tokenizer, 2,048-token sequences, fixed data order per seed.

**Training.** AdamW, peak LR 3e-4, cosine decay, 131k-token batch, ~3,815 steps, bf16 on the lab GPU, checkpoint every 30 minutes.

**Runs.** 5 main models × 1 seed = 5 runs (~55–60 GPU hours at 5 TFLOPS effective). Add extra seeds for full and routed hard, then 2 ablations, within 90–140 hours. If time is short, drop soft routing and ablations before dropping the primary comparison.

**Evaluation.** Validation loss/perplexity; WikiText-103; PG-19; zero-shot suite; NIAH/RULER subset at 2K/4K/8K; routing statistics; causal interventions; budget sweep; efficiency measurements.

**Analysis.** RQ1 quality–compute; RQ2 category statistics + attention distance + interventions; RQ3 quality–budget curves vs random and layer-level; RQ4 degradation at 2×/4× length.

**Main risks.** The 2K regime makes efficiency differences small; 63M models may be undertrained; routing may collapse to global; hard routing may not save wall-clock without custom kernels; positional encoding may confound length generalization; LoGo limits novelty.

**Stop conditions.** Do not start main runs until: supervisor approval; code correctness tests pass; pilot shows non-degenerate routing; throughput and memory are measured; checkpoint resume works; the protocol and analysis plan are frozen.

---

## 14. What this methodology does not settle

- It does not prove the router will learn useful decisions.
- It does not prove the routed model will match full attention.
- It does not prove the efficiency benefit will be visible at 2K.
- It does not prove the category analysis will find linguistic structure.
- It does not prove the thesis is novel relative to LoGo or newer work.
- It does not replace supervisor approval, a statistics consultation, or a full literature verification.

Those are the open questions in `open_questions.md`; the decision history is in `decision_log.md`; the operational details are in `experimental_design.md`.

# Open Questions, Missing Information, and Assumptions

**Project:** Dynamic Local–Global Attention for Transformer Language Models
**Document status:** Living document. It records what is **not** known, not what has been decided.
**Basis:** `conversation_archive.md`, `research_foundations.md`, `literature_review.md`, `methodology.md`, `experimental_design.md`, `project_roadmap.md`.
**Supervisor instructions recorded:** **None.** No supervisor has answered any of the questions below.
**Purpose:** Prevent an AI coding assistant or the researcher from filling gaps with assumptions. Every unresolved item is labeled, prioritized, and assigned a resolution path.

**Document structure.** Part I reproduces the complete relevant source text verbatim from `conversation_archive.md`. Part II is the structured analysis. Part I is the historical record and is not rewritten; Part II may correct arithmetic, flag contradictions, and add structure, and every such intervention is labeled.

**Fidelity note.** Source headings were nested two Markdown levels deeper so that the document hierarchy stays readable. No wording, punctuation, ordering, or typo in the source text was changed. Code blocks and formulas are untouched.

**Historical statements in Part I.** Part I reproduces messages and compaction records exactly as written, including statements that later events superseded. The clearest example: several compaction records say that `Related_Studies.docx` was unread and might contain supervisor-approved requirements; the literature session subsequently generated that file on 2026-11-13 (message 249). Part II records the corrected status. Part I is a record of what was said, not a statement of current fact.

---

## Part I — Complete source text

This part contains the complete question-and-answer record: every user message in the main thesis session, reproduced in full, together with the full assistant responses that defined the teaching sequence, the proposal, the proposed work, the literature position, the LoGo comparison, and the final documentation status. Nothing is condensed. The pillar lessons requested by the user are reproduced in full in `research_foundations.md`, Part I.

### Source inventory

| # | Session | Message | Role | Timestamp (UTC) | Source section | Characters |
|---|---|---|---|---|---|---:|
| I.1 | main thesis | 4 | USER | 2026-11-08 08:35:15 UTC | Opening request: discuss and correct the thesis topic | 166 |
| I.2 | main thesis | 71 | USER | 2026-11-08 08:55:27 UTC | Researcher's initial understanding of the project | 674 |
| I.3 | main thesis | 87 | ASSISTANT | 2026-11-08 08:56:12 UTC | First full response: corrections, related work, architecture, training, data, evaluation, roadmap, risks | 14,515 |
| I.4 | main thesis | 98 | USER | 2026-11-08 16:54:28 UTC | Researcher's list of unclear points | 3,554 |
| I.5 | main thesis | 99 | ASSISTANT | 2026-11-08 16:54:29 UTC | Full answer to every unclear point | 37,286 |
| I.6 | main thesis | 111 | USER | 2026-11-11 14:42:07 UTC | Request for beginner-level, one-step-at-a-time teaching | 903 |
| I.7 | main thesis | 112 | ASSISTANT | 2026-11-11 14:42:07 UTC | Teaching rules, nine-pillar map, and Pillar 1 | 6,294 |
| I.8 | main thesis | 124 | USER | 2026-11-13 13:52:36 UTC | Request: explain Pillar 2 like Pillar 1 | 45 |
| I.9 | main thesis | 125 | ASSISTANT | 2026-11-13 13:52:36 UTC | Pillar 2: What attention is | 7,130 |
| I.10 | main thesis | 150 | USER | 2026-11-13 15:45:59 UTC | Request for a one-to-two-paragraph proposal | 245 |
| I.11 | main thesis | 151 | ASSISTANT | 2026-11-13 15:45:59 UTC | Proposal draft | 4,033 |
| I.12 | main thesis | 164 | USER | 2026-11-21 15:02:58 UTC | Request: explain Pillar 3 | 46 |
| I.13 | main thesis | 165 | ASSISTANT | 2026-11-21 15:02:58 UTC | Pillar 3: The cost problem | 5,122 |
| I.14 | main thesis | 177 | USER | 2026-11-22 06:05:11 UTC | Request: explain Pillar 4 | 46 |
| I.15 | main thesis | 178 | ASSISTANT | 2026-11-22 06:05:11 UTC | Pillar 4: Existing solutions and their limits | 4,518 |
| I.16 | main thesis | 189 | USER | 2026-11-22 08:21:16 UTC | Request for a detailed description of the proposed work | 153 |
| I.17 | main thesis | 190 | ASSISTANT | 2026-11-22 08:21:16 UTC | Proposed work: complete description | 8,449 |
| I.18 | main thesis | 201 | USER | 2026-11-22 14:04:52 UTC | Request: explain Pillar 5 | 46 |
| I.19 | main thesis | 202 | ASSISTANT | 2026-11-22 14:04:52 UTC | Pillar 5: The dynamic switch | 6,025 |
| I.20 | main thesis | 214 | USER | 2026-11-23 05:18:14 UTC | Request to read and analyze the 28-paper literature file | 427 |
| I.21 | main thesis | 251 | ASSISTANT | 2026-11-23 05:18:31 UTC | Cross-cutting synthesis, gaps, and thesis position | 4,382 |
| I.22 | main thesis | 263 | USER | 2026-11-23 05:31:47 UTC | Request for a complete project plan | 363 |
| I.23 | main thesis | 264 | ASSISTANT | 2026-11-23 05:31:47 UTC | Complete thesis project plan | 24,203 |
| I.24 | main thesis | 333 | USER | 2026-11-23 06:28:14 UTC | Questions about LoGo, novelty, and hardware | 871 |
| I.25 | main thesis | 334 | ASSISTANT | 2026-11-23 06:28:14 UTC | LoGo versus this thesis | 16,632 |
| I.26 | main thesis | 345 | USER | 2026-11-23 07:28:25 UTC | Request to build the knowledge-base package | 2,027 |
| I.27 | main thesis | 884 | ASSISTANT | 2026-11-23 08:00:06 UTC | Final package status report | 2,666 |
| I.28 | main thesis | 906 | USER | 2026-11-23 08:24:04 UTC | Request for exact, unabridged documentation | 279 |

---

### I.1 — Opening request: discuss and correct the thesis topic

*Source: main thesis session, message 4, user, 2026-11-08 08:35:15 UTC. Reproduced verbatim below.*

i am currently working on my thesis. I want to discuss my thesis topic so I can get a better understanding and you can correct any misunderstandings about my project.

---

### I.2 — Researcher's initial understanding of the project

*Source: main thesis session, message 71, user, 2026-11-08 08:55:27 UTC. Reproduced verbatim below.*

I am working in NLP domain. My understanding of my thesis is that current llms use an attention mechanism to form a relation among tokens. I will be creating a model, where the model will be dynamic and can chose when to use local attention and when to use global attention. This is all i understand about the project. I currently have no idea if my basic understanding is correct or not. How can i proceed to building this switching mechanism. how to train the model. what kind of dataset to use. in short, i just know what i want to do. i do not have any idea on how to proceed to working on my topic. please analyze this and give me a comprehensive breakdown of my topic.

---

### I.3 — First full response: corrections, related work, architecture, training, data, evaluation, roadmap, risks

*Source: main thesis session, message 87, assistant, 2026-11-08 08:56:12 UTC. Reproduced verbatim below.*

I ran a quick survey of the current literature so you don't waste your proposal on something that's already fully solved. Good news: your instinct is well-aimed, but your understanding needs refinement in a few places, and the field is much further along than you think — which is actually great for you, because it means there are strong papers to build on, strong baselines to compare against, and a clear, defensible niche for a thesis. Here is the full breakdown.

---

#### 1. Correcting / refining your basic understanding

What you said: *"Current LLMs use an attention mechanism to form a relation among tokens. I will make a model that decides when to use local vs global attention."*

What needs correction:

**Attention is weighted information mixing, not "forming relations."** In a transformer, each token computes a *query* (q), *key* (k), *value* (v). Attention output for token *t* is:

```
Attention(q_t) = Σ_j  softmax_j( q_t · k_j / √d ) · v_j
```

So each token pulls in a **weighted average of other tokens' value vectors**, where the weights are content-based similarity scores. "Forming relations" is an intuitive description, but in your thesis you must describe it precisely as *context aggregation*: each token decides how much information to copy from each other token.

**The real motivation is cost, not capability.** Vanilla attention (standard transformer, GPT-2, Llama, etc.) is **global**: every token looks at every other token. That is O(n²) in sequence length *n* — for n = 100,000 tokens that's 10¹⁰ computations per layer per head. Researcher consensus (verified by attention-map analysis) is that **most query–key pairs are nearly useless** — a token rarely needs to see 99% of the faraway context. Hence:

- **Local attention (sliding window):** token *t* may only attend to the last *w* tokens (e.g., w = 512). Cost O(n·w), captures grammar, local syntax.
- **Global attention:** full range. Needed for topic tracking, coreference, retrieval ("needle in a haystack"), document-wide dependencies.

**The field's current (fixed) solution:** modern production models **interleave** them — e.g., Gemma 3 and gpt-oss use roughly a **5:1 fixed ratio** of sliding-window layers to full/global layers. This works well in practice, but the ratio is a *hyperparameter chosen by humans, the same for every token*.

**Your thesis idea, in formal terms:** instead of a fixed pattern, add a small **learned router** that looks at a token's hidden state and decides — per token, per layer — whether that token should compute **local** attention or **global** attention. This makes your project part of the research area called **dynamic (learned) sparse attention** with **token routing** — conceptually borrowed from **Mixture-of-Experts (MoE)**, where a router sends each token to the "expert" that suits it.

So the one-paragraph framing for your proposal:

> *Variable-choice hybrid attention: we introduce a query-side router that dynamically selects, per token, between a sliding-window (local) attention branch and a full (global) attention branch, and we study under what conditions dynamic routing outperforms fixed interleaving of local and global attention at equal compute budget.*

That's a real, well-motivated, and feasible thesis.

---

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

#### 5. Data

- **Pretraining:** subsets of **The Pile / C4 / OpenWebText / FineWeb**. For a thesis on long-range behavior, include genuinely long documents: Project Gutenberg (**PG19**), **arXiv**, Wikipedia. Concatenate but keep document boundaries — packed 4096-token chunks are fine; add a line of longer-context (8k–16k) data if GPU memory allows.
- **LM evaluation:** **WikiText-103** (classic), perplexity on held-out Pile/FineWeb, **PG19** specifically to test long-range ability (where the global branch should show value).
- **Long-context ability:** **Needle-in-a-Haystack** retrieval, RULER or LongBench subsets — here a routing model must beat pure-local decisively, or your mechanism isn't doing its job.
- Zero fine-tuning needed; this is a pretraining-scale study. Budget ~10–20GB of tokens on disk, no issue.

---

#### 6. Evaluation plan (what makes this a *thesis* and not "I trained a model")

For every model, report **perplexity vs actual attention FLOPs** (compute-matched, not parameter-matched), on short and long contexts, plus NIAH retrieval. Then the two analysis chapters that give you intellectual weight:

1. **Router analysis:** histogram of gate values by token type/position/IDF; visualize routing maps over documents; correlate "goes global" decisions with linguistic phenomena (sentence boundaries, entity mentions). Even if results are messy, a well-executed analysis is publishable at workshop level.
2. **Adaptive inference:** fix the trained router, vary a global-budget knob at inference, plot quality vs FLOPs curve — the "one model, many budgets" story.

Also one budgetary framing note for your proposal: you are explicitly **not** trying to beat Llama at scale — you're testing a *hypothesis about attention allocation* at a scale where hypotheses are testable. Write that into the proposal verbatim; it pre-empts the "is this big enough to matter?" question in your defense.

---

#### 7. Step-by-step roadmap (semester-sized)

1. **Weeks 1–3:** Read 8 papers in this order: Longformer → Routing Transformer → CoLT5 → MoE/Switch → MoBA → NSA → MoSA → MoGA. Keep tables comparing them along: granularity / routing function / soft vs hard / branch types / training signal. Your proposal's related-work chapter is this table.
2. **Weeks 3–5:** Stand up a working nanoGPT (or Karpathy's nanoGPT directly) + your own plain attention; verify perplexity sanity; implement sliding-window attention yourself once so you understand it.
3. **Weeks 5–8:** Add the router (Option A), train 50–70M on 2–5B tokens; reproduce the three baselines; first result comparing routed vs fixed 5:1.
4. **Weeks 8–11:** Hard routing (STE + load balancing), FlexAttention for speed, 125M full run; ablations (granularity: per-layer vs per-token; λ; temperature; window size).
5. **Weeks 11–14:** Evaluation suite + router interpretability analysis.
6. **Final weeks:** write. Chapters: Intro/Motivation → Related Work → Method → Experiments → Analysis → Limitations/Future Work. Your limitations honestly state the scale.

---

#### 8. Risks you should know about (ranked by how likely they are to hurt you)

1. **Router collapse** (all-local or all-global) — near-certain without load balancing; solved, but you must implement it early.
2. **"MoBA/NSA already did this"** — softened by narrowing your claim to the simple two-branch formulation + analysis (Section 2).
3. **Compute shortfall** — mitigated by planning per-compute-matched comparisons at the minimum viable scale.
4. **Soft routing showing gains but no real speedup** — then your story shifts honestly to "soft routing as a regularizer + analysis," which is still a thesis.

---

#### Where to start tomorrow

Open the **Longformer** and **MoBA** PDFs and read them side by side with the fixed-vs-dynamic distinction above in mind — that contrast is the intellectual axis of your entire thesis. Then clone `nanoGPT` and get a vanilla model training.

When you're ready, I can help you concretely: scaffold the project (attention modules with the router, training script, baseline configs) right on this machine, draft the related-work comparison table, or write the proposal problem-statement section in thesis language. Which of those would be most useful first?

---

### I.4 — Researcher's list of unclear points

*Source: main thesis session, message 98, user, 2026-11-08 16:54:28 UTC. Reproduced verbatim below.*

There are some things in your explanation which I did not understand. Firstly, you said "the real motivation is cost, not capability" I did not understand what you mean by this exact line. Secondly, the paragraph where you explained the field's current (fixed) solution was something I also didnt understnad. I need a more comprehensive and simpler terms to understand these. Thirdly, the first line of my thesis idea, in formal terms where you proposed a small learned router. i  didnt understand this either. then next you mentioned dynamic (learned) sparse attention. To my understanding, dynamic sparse attention is an attention mechanism where each token is compared to a small or specific number of tokens and which tokens will be compared is selected dynamically. but in my thesis idea, in formal terms you mentioned a token routing system whose concept was borrowed from MoE. I did not clearly understand this. Next up, I did not understand my thesis novelties. Firstly, I need to understand the three complex branches of MoBA/NSA and how it helps me come up with my own novelty. I need you to explain their work and my novelty in comprehension. Then my 2nd novelty where I explain how the router learns to switch dynamically, I did not understand the rare words, paragraph initial tokens and conference anchors. I understand that the router's capability of switching and its explanation is a novelty but these terms which you mentioned are not understood. then in my third novelty, i understood that I will be training a model with a fixed threshold for example 512 tokens. This threshold can be turned up or down. Within this threshold if the value can be found then the model will use local attention and if not then it will switch to global. I want you to clarify if my understanding is correct or not. and next I did not understand what you meant by fixed hybrid. next up, I need to understand in comprehension what you said in novelty 4. Next, I did not understand a single thing in the Concrete architecture for switching mechanism. I need you to be more comprehensive and explain it like you are explaining to someone who does not understand these terms and the mathematical operations. Next in the How to train the model section, there are a lot of things that I do not understand. Firstly, I do not understan the params, then I also did not understand anything about the model training details which you explained here. Let me clarify one thing, I will be using my university pc to train the model which has an rtx 3060 with 12 gb vram and 32 gb ram. therefore, I will need you to explain the model training in much more comprehension and details for someone who has no clue what the terms are and how it matters.For now, only focus on the parts which I have written here. THe next parts of the project will be kept on hold for now. After we have cleared absolutely everything on this then we will proceed next. Now some things which you need to remember is I need you to explain all these in much comprehension and in simpler terms. As I am someone who has 0 idea about these, I need to properly learn everything there is to it. Therefore your explanations must be comprehensive for me to understand and should contain simpler terms so it is easy to understand. Keep in mind, by simpler terms, I mean do not use any analogies. Analogies are confusing and they are very hard to make sense of. Therefore your task is to explain these comprehensively and use simpler terms so that someone in the beginner position can understand properly.

---

### I.5 — Full answer to every unclear point

*Source: main thesis session, message 99, assistant, 2026-11-08 16:54:29 UTC. Reproduced verbatim below.*

Understood — I'll answer exactly the points you listed, in your order, with every term defined before I use it and no analogies. This will be long because you asked for depth. Take it one numbered section at a time.

---

#### 0. Vocabulary used throughout (read this first)

Later sections use these words constantly, so here they are with exact meanings:

- **Token**: the model does not read words. Text is first cut into small pieces called tokens (often parts of words: "unbelievable" might become "un + believ + able", and "the" is one token). Every token gets an ID number.
- **Vector / hidden size (d)**: a vector is an ordered list of numbers, for example `[0.5, -1.2, 3.1]`. Each token is represented inside the model by a list of `d` numbers. `d` is called the *hidden size*; in GPT-2-small, `d = 768`, so every token's representation is a list of 768 numbers.
- **Hidden state (h_t)**: the vector for token number `t` at some point inside the network. It is literally just those `d` numbers. As the token passes through layers, these numbers are updated, so `h_t` holds "what the network currently knows about this token".
- **Matrix / parameters**: a matrix is a rectangular table of numbers, e.g. 2 rows × 3 columns is 6 numbers. A trainable matrix is a table whose numbers are **not written by the programmer** — they start as small random values and are **adjusted automatically during training**. Every trainable number in the model is called a **parameter**. A model with "125 million parameters" is a collection of 125,000,000 numbers that training adjusts.
- **Matrix–vector product**: multiplying a matrix `W` by a vector `x` produces a new vector `y`, where each entry of `y` is a **weighted sum** of the entries of `x`, and the weights come from the rows of `W`. Tiny example: let W = [[0.5, −1.0], [2.0, 0.0]] and x = [1, 2]. Then y₁ = 0.5·1 + (−1.0)·2 = −1.5 and y₂ = 2.0·1 + 0.0·2 = 2.0, so y = [−1.5, 2.0]. That is the entire operation, and it is the mathematical core of neural networks.
- **Softmax**: a function that takes any list of numbers and converts it into a list of positive numbers that add up to 1. Tiny example: input [1.0, 3.0]. Compute e^1.0 = 2.72 and e^3.0 = 20.1; sum = 22.8; output = [2.72/22.8, 20.1/22.8] = [0.12, 0.88]. So softmax turns raw scores into **proportions** (12% and 88%). The model uses it because proportions can be multiplied (weighted averaging) and trained.
- **Temperature (τ)**: an optional small number you divide the input scores by *before* softmax. Same [1.0, 3.0] with τ = 0.5 gives inputs [2.0, 6.0] → e²=7.39, e⁶=403.4 → [0.018, 0.982]. So **smaller τ makes the proportions more extreme** (closer to 0%/100%), larger τ makes them more moderate. It is a standard adjustable setting, nothing Deep.
- **Layer / block**: a transformer is built by stacking nearly identical units called blocks. Each block contains one attention sub-step and one small feed-forward sub-step. GPT-2-small has 12 blocks. "Stack" here is literal: block 1's output feeds block 2, block 2's output feeds block 3, and so on.

---

#### 1. "The real motivation is cost, not capability"

Full (global) self-attention makes **every token compute a score against every other token**. With `n` tokens in the sequence, that is `n × n` score computations per layer, per attention head. The count grows *quadratically*:

| Sequence length n | Pairs (n²) |
|---|---|
| 1,000 | 1 million |
| 10,000 | 100 million |
| 100,000 | 10 billion |

And a real model has many layers and many heads, so these numbers get multiplied again. Doubling the input length **quadruples** the attention cost.

Now the meaning of my line. There are two possible stories about why "local attention" exists:

- **Capability story**: "local vs global attention changes what the model is able to understand." 
- **Cost story**: "full attention is the target quality, but it is too expensive, so researchers restrict tokens to attending locally in order to spend less computation, accepting a quality loss."

The accurate one is the **cost story**. Experiments on trained models show that the vast majority of the n×n pairs produce scores near zero — most tokens (grammar connecting words, a comma, a filler word) do not need information from 10,000 tokens away, and the model barely uses those pairs even when full attention is available. So local attention was invented **to save computation**, not because it makes the model smarter. On long-range tasks, pure local attention is actually slightly *worse* than full attention; its value is that it is much cheaper. Understanding this cost-vs-quality trade-off **is the central tension of your thesis topic**.

---

#### 2. The "fixed solution" and the meaning of "fixed hybrid"

First, the relevant background. A few years ago, industry model designers noticed both facts above at once: full attention is expensive, but *some* tokens in *some* situations do need long-range information. Their deployed solution was:

**Build the model so that most blocks use local (sliding-window) attention, but a small number of blocks use full (global) attention.**

Concretely: if the stack has 18 blocks, the designers *decided in advance*: block 1 → local, block 2 → local, …, block 5 → local, block 6 → global, blocks 7–11 → local, block 12 → global, etc. Gemma 3 and gpt-oss use roughly a **5:1 pattern** — five local blocks for every one global block.

Now the meaning of **"fixed hybrid"**:

- **Hybrid** = the architecture mixes two attention types (local and global) in one model. 
- **Fixed** = which block does what is **hard-coded before training and never varies**. The same pattern is applied to every input text, every token, every situation. No network component decides anything about it.

Why this is your thesis's target for comparison rather than plain vanilla attention: fixed hybrids are *already much cheaper than full attention* while losing very little quality. So if you claimed, "my dynamic model is better than full attention," the correct reply in your defense would be, "but the fixed 5:1 hybrid already achieves that cheaply; what does yours add?" Your research question must therefore be the sharper one: **is a network that chooses local-vs-global per token better than a human-picked fixed ratio, at the same computational cost?** That is the question your experiments must answer.

---

#### 3. What "a small learned router" means

Look back at section 2's weakness: the 5:1 pattern treats every token identically. Maybe 90% of tokens genuinely only need their local window, and the remaining 10% — specific tokens in specific situations — are the ones that truly need global attention. **If you could identify those 10% and give only them global attention, you would keep nearly all the quality while cutting the cost far below the fixed 5:1 design.**

The **router** is the component that makes those 10% decisions. In your architecture it is:

- A tiny extra trainable matrix (in each layer) of shape 2 × d. With d = 768 that is 2×768 = **1,536 numbers** — compare that to the ~125 million parameters of the rest of the model. That is why I called it "small".
- Its computation: it reads the token's hidden state `h_t` (768 numbers), multiplies by its 2×768 matrix, and produces **2 numbers**: one score for "local", one score for "global".
- Those 2 scores go through softmax, producing 2 proportions, e.g. [0.23, 0.77]: 23% weight to local attention, 77% to global. These proportions are called the **gates**.
- The gates then decide how the token's attention output is computed (details in section 7).

"Learned" means no human writes rules like "if rare word, use global". The 1,536 numbers of the router are trained **together with all other parameters** of the network, purely from the training signal described in section 8. Two more terms from that sentence: a **branch** is one of the two attention computations (the local branch or the global branch); **query-side** means the decision is made by the token that is *doing the looking* (see section 4 for query).

---

#### 4. "Dynamic sparse attention", MoE, and "token routing"

**Your own definition was correct — you have this one right.** Sparse attention = each token computes attention against only a *subset* of the other tokens (the subset is called its attention *pattern* or *support*). Dynamic (= learned, content-based) = the subset is **chosen at run time based on the content**, by the network itself, instead of being fixed in advance (Longformer's window is sparse but *static*; that is the difference). So your statement — each token attends to a small number of tokens, and *which* tokens is selected dynamically — is exactly right.

**Where MoE comes in.** MoE = Mixture-of-Experts, an older architecture idea from 1991 and revived around 2017 for transformers. Background: in a normal transformer, after attention, every token passes through the same feed-forward network (a set of weight matrices). MoE replaces that single network with **several parallel networks, called experts** (for example 8 of them), plus a **router**: a tiny matrix that, for each token, reads the token's vector and outputs a score for each expert, then picks the best 1 or 2 experts to process that token. Different tokens therefore get sent to different experts. The gain: the model's total capacity (total parameters) grows with the number of experts, but the computation spent *per token* stays small (each token only passes through its 1–2 chosen experts).

**The transfer to your thesis**: MoE routes a token to different *experts* (different weight matrices). Your idea instead routes a token to different **attention patterns** (the local branch or the global branch). Both cases share the identical three ingredients — which is what "the concept is borrowed from MoE" means:

1. A **router**: tiny trainable matrix, reads the token's hidden state.
2. **Token routing**: a decision made separately for every token (rather than one decision for the whole input).
3. **A learning problem made out of choices**: the router's parameters are adjusted by training, so the network *discovers* the decision rule.

One more distinction you will need from section 5: attention vocabulary calls the token **doing the looking** the *query*, and the tokens **being looked at** the *keys*. MoBA and NSA make routing decisions on the **key side** (they decide *which past tokens should be read*). Your proposal is **query-side** (each token decides *how far it needs to look*). Keep that distinction; your entire第一部 novelty depends on it.

---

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

#### 6. Novelty #2 terms: "rare words", "paragraph-initial tokens", "coreference anchors"

(Also a spelling correction: the term is *coreference* anchors, not "conference" — core·ference, meaning co-referring expressions.)

Novelty #2 is called an **interpretability analysis**: after training, you record the router's gate values for every token in new texts, and check *what kind of tokens received global attention*. If the answer to "which tokens?" turns out to be linguistically meaningful categories, you have shown the network discovered a genuine decision rule rather than random noise — that is the intellectual payoff. The three candidate categories I named:

- **Rare words**: low-frequency words — names ("Bukhara"), technical terms ("anisotropic", "mitochondria"). When the model reaches a rare word, the surrounding few tokens often do not establish what it means or refers to; the explanation typically sits earlier in the document (where the term was first introduced). Frequent words ("the", "and", "was") are predictable from nearby grammar alone. So a meaningful router would tend to send *rare* tokens global and *frequent* tokens local.
- **Paragraph-initial tokens**: the first tokens after a paragraph break. The immediately preceding text belongs to the previous paragraph's topic, so local context is temporarily *misleading*; information from across the document (what the whole text is about) is what helps a new topic sentence. A meaningful router would spike toward global attention at paragraph starts.
- **Coreference anchors**: tokens whose meaning points back to an entity introduced much earlier — principally **pronouns**: "he", "she", "it", "they", "this". Example: *"In 2019 the ministry announced a plan to digitize tax collection. Many districts resisted at first… By 2023, **it** had spread to every district."* Correctly interpreting "it" requires looking back hundreds of tokens to "the plan". **Anchor** here means the pronoun is the point where that back-reference must be resolved, so these tokens are where global attention is genuinely required.

The analysis method, concretely: for every test token you save (a) its gate value, (b) whether it is rare/frequent, (c) whether it starts a paragraph, (d) whether it is a pronoun or a name — then compute correlations/average gate values per category. Even a partial, messy positive result ("paragraph starts and pronouns receive 3× more global weight than random tokens") is a publishable-quality observation for a thesis; a null result documented carefully is still an honest finding.

---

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

#### 8. Novelty #4: length generalization, and the data-scale question

**Length generalization** = does a model keep its quality when evaluated on inputs **longer than the ones it was trained on**? Why it is not automatic: a model is trained on sequences capped at some maximum length `L` (e.g., 2048 tokens, limited by GPU memory). At inference you often get inputs that are 10,000 or 100,000 tokens. Attention patterns in standard designs depend on *absolute position* (position embeddings/rope encode "token number 3,714"), so a network that has only ever seen positions 0–2047 may behave unpredictably at position 5,000.

Your setup has an interesting angle here: **your router is position-blind by design** — it reads only `h_t`, the token's content vector, never "token number t". So its decision rule was necessarily learned from content ("this looks like a pronoun needing global access"), not from position ("this is token 3,714"). Prediction to test: your model's *routing behavior* should transfer to unseen lengths sensibly, so the routed model should degrade less on 2×, 4× longer inputs than the baselines do. Experiment: train at 2048; evaluate perplexity at 4,096 / 8,192; compare degradation curves against the fixed-hybrid baseline. If the routed model wins, that is novelty #4 supported.

The second half of novelty #4 ("training-data properties that make routing learnable") is a smaller study: rerun the same training at 0.5B / 1B / 2B / 5B tokens and record at which data quantity the router starts producing meaningful (non-random, non-collapsed) decisions — i.e., *how much data a router needs to learn routing*. Both studies are sized correctly for your hardware.

---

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

### I.6 — Request for beginner-level, one-step-at-a-time teaching

*Source: main thesis session, message 111, user, 2026-11-11 14:42:07 UTC. Reproduced verbatim below.*

You have given me a lot of information which is very hard for me as a beginner to understand. I do not want you to give me all information all at once and I need them in more simpler terms (no analogies) so I can understand everything from scratch as a beginner. I have no understanding of anything technical about the project and I simply want to understand what i am doing and how will I be doing it. Skip the math for now. Focus on the theory. Do not give me the entire project work flow all at once. Rather divide the work flow into steps/pillars of understanding. and give me comprehensive simple details of each step one at a time. Once I understand one step and tell you to proceed then you will explain the next step. Keeping all this in mind, I need you to again explain my project workflow and the details inside so i can understand everything properly before we start working on the pipeline.

---

### I.7 — Teaching rules, nine-pillar map, and Pillar 1

*Source: main thesis session, message 112, assistant, 2026-11-11 14:42:07 UTC. Reproduced verbatim below.*

Understood. New rules for how I teach you from now on: one step at a time, plain language, no analogies, no math until much later. Below is first the complete map of your project's learning steps — so you always know where you are — and then the full explanation of **Step 1 only**. Nothing else will be explained until you say "proceed".

---

#### The map: 9 pillars of your project

| # | Pillar | The one-sentence version |
|---|---|---|
| 1 | How a language model works | The model predicts the next piece of text, and its internal "layers" process information token by token. |
| 2 | What attention is | The mechanism inside each layer where tokens share information with each other. |
| 3 | The cost problem | Full attention is extremely expensive for long texts, and that is why your thesis topic exists. |
| 4 | Existing solutions and their limits | Current models use attention patterns fixed in advance; some are cheap but rigid. |
| 5 | Your idea: the dynamic switch | Your model has a small component that decides per token whether to look locally or globally. |
| 6 | How the model learns (training) | The model learns only from prediction mistakes on text data. |
| 7 | The data | What text you train and test on, and why. |
| 8 | Experiments and proof | How you show your idea actually works, and what you compare against. |
| 9 | The build pipeline | The concrete work plan: tools, order of tasks, your university PC. |

Each pillar will get its own full explanation. Today: Pillar 1.

---

#### Pillar 1: How a language model works

##### 1.1 What the model's job is

A language model has exactly one job: **given some text, predict what comes next.** That is all it is ever trained to do. If you type "The sky is" the model computes, for every possible next piece, a probability — "blue" gets a high probability, "purple" gets a lower one, "banana" gets almost zero.

##### 1.2 Tokens

The model does not read letters or whole words. Text is first cut into small pieces called **tokens**. A token is usually a word fragment of about 3–4 characters: the word "unbelievable" becomes several tokens ("un", "believ", "able"), and a short word like "the" is a single token. The model has a fixed **vocabulary**: a list of maybe 50,000 known tokens, each with an ID number. So from the model's point of view, text is just a sequence of ID numbers.

Generating text works by repetition: predict the next token, add it to the text, predict again, add again, thousands of times in a row. That repetition is how chatbots write whole paragraphs one token at a time.

##### 1.3 What the model is made of

The model is a very large collection of adjustable numbers — millions to billions of them. Nothing else. Every number is called a **parameter**. When people say "a 125 million parameter model", they mean the model is 125 million numbers whose values were found by training.

These numbers are organized into **layers**. Think of a layer as one processing stage. GPT-2, a small well-known model, has 12 layers. Every token in your input passes through layer 1, then layer 2, and so on, up to the last layer.

##### 1.4 What happens inside one layer

Each layer does two things to every token, in order:

1. **Attention** — the token gathers information from other tokens. This is the step where "cat" can pick up information from "sat", "mat", and the rest of the sentence. This is the component your thesis will modify.
2. **A small per-token transformation** — each token's information is transformed on its own, independently of other tokens. This component stays completely standard in your thesis; you never touch it.

Important: every layer does attention again. So a token gets many chances, throughout the stack of layers, to gather information from the rest of the text.

##### 1.5 What each token "is" while inside the model

While a token is being processed, it is represented by a list of numbers (in GPT-2: 768 numbers). This list is the token's current **understanding** — it holds what the model has figured out about that token so far, based on its position, its identity, and whatever it gathered through attention from other tokens. When we say a token "knows" something, we mean these numbers encode it.

##### 1.6 How the numbers got their values: training

Nobody writes the model's numbers by hand. Training works like this:

1. Start with all parameters as small random values — the model produces nonsense.
2. Show it a large amount of real text.
3. At every position, compare its prediction with the text that actually comes next.
4. Measure how wrong it was.
5. Adjust every parameter slightly in the direction that reduces the mistake.
6. Repeat this trillions of token-predictions in total.

There is no separate list of grammar rules, no facts database, no hand-written logic anywhere in the model. Grammar, facts, style — everything emerges from adjusting numbers to reduce prediction mistakes over enormous amounts of text. This is the single most important background fact for your thesis: **the model learns whatever patterns make next-token prediction succeed**, and anything you add to the architecture (like your switch) must also be learnable this way — it gets trained by the same process, never programmed directly.

##### 1.7 Where your thesis sits in this picture

Your thesis does not change the job (next-token prediction), the training process, or the per-token transformation. Your thesis changes **one thing**: the attention step inside the layers. Today, attention in standard models treats every token the same way. In your model, each token will get to process attention differently — and *which* way will be decided by a small learned component, not by a rule written by a human. Why anyone wants this, and what "locally" and "globally" mean, are Pillars 2, 3 and 5.

---

**Quick check before we move on.** Answer these three in your own words (a rough sentence each is enough):

1. What is the model's only trained skill?
2. What is a parameter?
3. Which part of the layer will your thesis change, and which part will you leave standard?

If any part of Pillar 1 is still unclear, ask me about that specific part and I will re-explain only that. When all three answers make sense to you, say "proceed" and I will explain Pillar 2: what attention is.

---

### I.8 — Request: explain Pillar 2 like Pillar 1

*Source: main thesis session, message 124, user, 2026-11-13 13:52:36 UTC. Reproduced verbatim below.*

explain pillar 2 same as you explain pillar 1

---

### I.9 — Pillar 2: What attention is

*Source: main thesis session, message 125, assistant, 2026-11-13 13:52:36 UTC. Reproduced verbatim below.*

#### Pillar 2: What attention is

##### 2.1 Why attention exists

After Pillar 1, you know each token is represented by a list of numbers — its current understanding. But here is the problem: when the model first sees a token, that list only describes the token itself ("I am the word 'it'"). It does not yet know anything about the rest of the sentence. To predict text well, "it" must connect to the words around it — who "it" refers to, what came before, what the topic is.

**Attention is the step where a token gathers information from other tokens and adds it to its own understanding.** That is the entire purpose. Everything below is just the precise description of how that gathering happens.

##### 2.2 Each token carries three sets of information

For attention to work, the model computes three separate sets of numbers for every token, all derived from the token's current representation. Each has a standard name, and you need these names because every paper you will read uses them:

- **Query**: the "asking" part of the token — it represents what this token is looking for in the other tokens.
- **Key**: the "label" part of a token — it represents what this token contains, so other tokens can judge how relevant it is to them.
- **Value**: the "content" part of the token — the actual information it will hand over if another token selects it.

To be precise about roles: every token simultaneously has all three. Whether a token acts as the asker or the asked depends on the direction of the interaction. A token that is *gathering* information uses its **query**; the tokens it *gathers from* contribute their **keys** and **values**.

##### 2.3 How one token gathers information, step by step

Take one token, call it the asker. The gathering works in four steps:

1. **Compare.** The asker takes its query and compares it against the key of every other token in the text. The comparison produces a **match score** for each pair — a single number saying "how relevant is that token to me?"
2. **Convert scores into shares.** The list of match scores is converted into **shares** (proportions) that add up to 100%. A strong match gets a large share; a weak match gets a small share. For example: strong match 40%, medium match 25%, weak match 5%, and so on.
3. **Collect.** The asker collects information from the other tokens — but not equally. From each token it takes an amount proportional to that token's share, and the information taken is that token's **value**.
4. **Merge.** The collected pieces are combined into one collected batch of information, and this batch is **added into the asker's own representation**. The token's list of numbers now describes not just itself, but itself *plus* what it gathered.

That is the complete mechanism: compare, convert to shares, collect in proportion, merge. No rule decides what the asker "should" look at — the query, keys, and values are all made of learned numbers, so **what the model learns to look at is itself discovered during training**, exactly like everything else in the model.

##### 2.4 Every token does this at the same time

The description above was for one token, but the layer runs it for **every token in the text at once**. Token 5 has its own query and gathers from all others; token 6 does the same; and so on. So after one attention step, every token's understanding has been updated with whatever it individually found relevant.

One restriction applies, and it matters: the asker only ever gathers from tokens **that came earlier** in the text, never later ones. Reason: the model is trained to predict the *next* token, and during training it must not use the future as a hint — otherwise it could just copy the answer. This backward-only rule is part of standard attention in text models and stays fixed in your thesis.

##### 2.5 The important twist: a token does not have to look at everyone

Here is the fact that your entire thesis stands on.

In step 1, the asker compared itself with **every** other token. But nothing forces that choice. The instruction "which tokens may this asker consider at all" is called the token's **attention pattern**, and it can be set differently:

- **Every token allowed** — the standard setting. Any asker may compare with all earlier tokens, no matter how far away. This is called **full (or global) attention**.
- **Only nearby tokens allowed** — the asker may compare with, say, only the 512 tokens immediately before it, and no earlier ones. This is called **local attention** (the allowed stretch is called a *window*).

The gathering mechanism (2.3) works identically in both cases. The only difference is the **allowed list**. Local attention is cheaper because the asker performs far fewer comparisons; global attention is more expensive but the asker can, in principle, reach any earlier token. Remember from Pillar 1 that this choice happens **separately in every layer** — a token can be restricted in layer 3 and unrestricted in layer 4.

For now, hold onto just this: **"local vs global" is not two different mechanisms — it is one mechanism with two different allowed lists.** Your thesis will let each token choose its allowed list dynamically. What that choice costs and why it is hard are Pillar 3 and Pillar 5.

##### 2.6 Heads: attention runs several times per layer

One more standard fact, briefly. In real models, the attention step is not run once per layer but several times in parallel — commonly 8 to 32 times. Each parallel run is called a **head**, and each head has its own learned queries, keys, and values. The reason: different heads learn to gather different *kinds* of information (one head may track which words are nearby, another may track the sentence topic). The results of all heads are combined at the end of the attention step. Your thesis will treat heads as they are; the local/global choice will apply to heads and layers the same way it applies to everything else — details in Pillar 5.

##### 2.7 Where your thesis sits in this picture

To summarize the pillar in terms of your project: attention = every token gathers information from a set of allowed tokens, in proportion to learned match scores. Everything in that sentence is either learned (queries, keys, values) or standard (backward-only rule, merging). The single remaining free design decision is the **allowed list** — and that is the decision your thesis turns from a fixed setting into something the model itself decides per token.

---

**Quick check before we move on.** Answer these in your own words:

1. What are the three names, and in one sentence: what does each represent?
2. In the gathering steps, what determines *how much* the asker takes from a given token?
3. What is the difference between local and global attention — and what is the same in both?
4. Why is a token never allowed to gather from tokens that come after it?

If any specific part is unclear, point at it and I will re-explain only that part. When these four answers feel solid, say "proceed" and I will explain Pillar 3: the cost problem — why the difference between the two allowed lists is worth an entire thesis.

---

### I.10 — Request for a one-to-two-paragraph proposal

*Source: main thesis session, message 150, user, 2026-11-13 15:45:59 UTC. Reproduced verbatim below.*

before starting pillar 3 i need you to write me a detailed explanation of my thesis proposal. I just need you to write me a one or two paragraph proposal of what my thesis project is. Not how to do it. just the problem statement and the proposal

---

### I.11 — Proposal draft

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

### I.12 — Request: explain Pillar 3

*Source: main thesis session, message 164, user, 2026-11-21 15:02:58 UTC. Reproduced verbatim below.*

explain pillar 3 as you explain pillar 1 and 2

---

### I.13 — Pillar 3: The cost problem

*Source: main thesis session, message 165, assistant, 2026-11-21 15:02:58 UTC. Reproduced verbatim below.*

#### Pillar 3: The cost problem

##### 3.1 What "cost" means here

When we say attention has a cost, we mean the computer work required to run the model on a piece of text. This work shows up as three things: how long the computation takes, how much memory it consumes, and how much electricity and heat it produces. All three matter because they limit how long a piece of text a model can process at once.

##### 3.2 Global attention: every token against every earlier token

In global attention, each token gathers information from every token that came before it. If a text has 1,000 tokens, token 1,000 compares with 999 earlier tokens; token 500 compares with 499; and so on. The total number of comparisons grows roughly as the text length multiplied by itself. Doubling the length of the text does not double the work — it multiplies the work by four. Tripling the length multiplies the work by nine. Because every layer of the model repeats this, and because a model has many layers, the work becomes very large very quickly as the input gets longer.

##### 3.3 Local attention: only nearby tokens allowed

In local attention, each token may compare only with tokens inside a fixed-size window close to it — for example, the 512 tokens immediately before it. No matter how long the whole text is, each token performs at most 512 comparisons. If the text has 1,000 tokens, the work is proportional to 1,000 times 512. If the text has 100,000 tokens, the work is proportional to 100,000 times 512. The work grows in direct proportion to the text length — if you double the length, you roughly double the work. This is dramatically cheaper than global attention for long texts.

##### 3.4 A concrete comparison

Suppose one attention layer runs on a text of 10,000 tokens.

- Global attention requires on the order of 100 million comparisons (10,000 × 10,000).
- Local attention with a window of 512 requires on the order of 5 million comparisons (10,000 × 512).

That is a twenty-fold difference in one layer. Real models have many layers and many attention heads, so the total difference between global and local across a whole model on long documents is enormous.

##### 3.5 What research shows about the usefulness of those comparisons

Studies of trained transformer models have found that in global attention, a very large share of the comparisons between distant tokens produce match scores near zero. The asker receives almost no information from most faraway tokens. In other words, global attention spends a great deal of computation on comparisons that barely matter. Only a small minority of comparisons — those involving tokens that genuinely connect to each other across distance — carry strong information.

##### 3.6 The trade-off between cost and capability

Global attention gives every token the theoretical ability to use information from anywhere in the text, which is useful for tasks like following a pronoun back to a noun introduced pages earlier, or tracking a topic across a long document. The price is the enormous computation described above. Local attention sacrifices that long-range reach: a token can only use information from nearby tokens, so if the answer depends on something far away, local attention cannot capture it. The benefit is that the computation stays manageable even for very long texts.

##### 3.7 What current models do: fixed hybrids

To balance these two facts, current production models use fixed hybrids. They decide in advance which layers use local attention and which use global attention — for example, five local layers followed by one global layer, repeated through the model. This pattern is the same for every input text and every token. It is cheaper than full global attention everywhere, but it is rigid: tokens that genuinely need long-range information get it only on the layers scheduled for global attention, and tokens that need only local information still pass through expensive global layers.

##### 3.8 Why this motivates your thesis

The fixed pattern is a human guess applied uniformly. Your thesis asks whether the model can instead decide, for each token individually and at each layer, whether local reach is enough or global reach is needed. If the model can make that decision sensibly, it might keep most of the quality of global attention while spending computation closer to local attention. The cost problem is therefore the reason your topic exists at all: without the quadratic expense of global attention, there would be no reason to build a switch between local and global.

---

**Quick check.** Answer these in your own words:

1. In global attention, what happens to the amount of work if you double the length of the text?
2. In local attention, what happens to the amount of work if you double the length of the text?
3. According to research on trained models, what is true about most comparisons between distant tokens in global attention?
4. Why is a fixed hybrid pattern described as rigid?

If any part is unclear, ask about that part. When you are ready, say "proceed" and I will explain Pillar 4: existing solutions and their limits.

---

### I.14 — Request: explain Pillar 4

*Source: main thesis session, message 177, user, 2026-11-22 06:05:11 UTC. Reproduced verbatim below.*

explain pillar 4 as you explain pillar 1 and 2

---

### I.15 — Pillar 4: Existing solutions and their limits

*Source: main thesis session, message 178, assistant, 2026-11-22 06:05:11 UTC. Reproduced verbatim below.*

#### Pillar 4: Existing solutions and their limits

##### 4.1 The three basic attention arrangements

From Pillars 2 and 3, you know there are two attention patterns: local and global. Current language models use one of three arrangements for these patterns across their layers:

1. **Pure local attention everywhere** — every layer uses local attention.
2. **Pure global attention everywhere** — every layer uses global attention.
3. **Fixed hybrid attention** — some layers are set to local and some to global, in a pattern chosen by humans before training begins.

These are the only arrangements in standard use. Your thesis does not invent a fourth kind of attention; it changes **who decides** between local and global for each token.

##### 4.2 Pure local attention everywhere

Every token gathers information only from nearby tokens inside its window. Tokens far apart never exchange information directly.

- **Advantage:** The computation is cheap, even for very long texts, because each token performs only a small number of comparisons.
- **Limit:** If the correct prediction depends on information from a distant token, the model cannot use it. The local window simply does not include that token, so the connection is impossible.

##### 4.3 Pure global attention everywhere

Every token gathers information from every earlier token in the text.

- **Advantage:** No distance limit. Any token can use information from any earlier token, no matter how far back it occurs.
- **Limit:** The computation is extremely expensive on long texts, as described in Pillar 3. Much of that computation produces match scores near zero — comparisons that barely matter — yet the model still pays the full cost of making them.

##### 4.4 Fixed hybrid attention

Human designers decide before training which layers use local attention and which use global attention. A typical choice: five local layers followed by one global layer, repeated through the model. That pattern is then applied identically to every input text, every token, and every situation.

- **Advantage:** Cheaper than pure global attention while keeping some layers capable of long-range connections.
- **Limit:** The pattern is **rigid**. It does not change based on the content. A token that genuinely needs long-range information gets it only on the layers scheduled for global attention; on all other layers it is restricted to its local window. A token that needs only nearby information still passes through expensive global layers where its distant comparisons produce almost nothing useful. The decision is fixed once and for all; the model never learns to alter it.

##### 4.5 What is fixed versus what is learned

In all three arrangements above, the attention pattern is fixed before training. The model learns its queries, keys, and values during training, but it never learns whether to use local or global attention. That choice belongs entirely to the human designer.

##### 4.6 Dynamic attention work that already exists

Some research systems make the attention pattern depend on the content of the text rather than on a fixed human choice. These systems exist, but they are complex: they often use three or more attention branches, select information in blocks rather than token-by-token, or make routing decisions on the side of the token being read rather than the token doing the asking.

Your thesis takes a simpler, narrower question: a model with exactly two attention options — local and global — where each token chooses one of them through a small learned component, and the decision is made by the token that is doing the asking.

##### 4.7 The gap your thesis fills

No controlled small-scale study has examined whether a simple per-token learned switch between local and global attention can outperform a fixed hybrid pattern at the same computational cost, and then analyzed which tokens choose global attention and why. That gap is what your thesis will study.

---

**Quick check.** Answer these in your own words:

1. Name the three attention arrangements currently used in language models.
2. Why can pure local attention not capture connections between distant tokens?
3. Why is pure global attention expensive?
4. What does "rigid" mean when describing a fixed hybrid pattern?
5. In current models, does the model learn whether to use local or global attention, or is that decided by humans?

If any part is unclear, ask about that part. When you are ready, say "proceed" and I will explain Pillar 5: your idea — the dynamic switch.

---

### I.16 — Request for a detailed description of the proposed work

*Source: main thesis session, message 189, user, 2026-11-22 08:21:16 UTC. Reproduced verbatim below.*

before proceeding to pillar 5. i want you to explain the proposed work for my thesis. give me a detailed comprehensive understanding of my thesis project

---

### I.17 — Proposed work: complete description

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

### I.18 — Request: explain Pillar 5

*Source: main thesis session, message 201, user, 2026-11-22 14:04:52 UTC. Reproduced verbatim below.*

explain pillar 5 as you explain pillar 1 2 3 4

---

### I.19 — Pillar 5: The dynamic switch

*Source: main thesis session, message 202, assistant, 2026-11-22 14:04:52 UTC. Reproduced verbatim below.*

#### Pillar 5: Your idea — the dynamic switch

##### 5.1 What your thesis changes

From Pillars 1–4 you know: a language model processes text through stacked layers. In every layer, each token gathers information from other tokens through attention. The allowed list — which earlier tokens a token may gather from — has been decided in advance by human designers, and that decision stays the same for every input.

**Your thesis proposes that this decision should not be fixed in advance.** Instead, the model itself should decide, separately for each token in each layer, whether to use local attention or global attention. That learned, per-token decision is the dynamic switch — it is the single modification your project adds to a standard language model.

##### 5.2 The router

To make this switch possible, your model adds one small extra component inside each layer. This component is called a **router**. Its job is simple: when a token finishes its current step in the layer, the router looks at that token’s current internal representation (its list of numbers) and decides whether this token should gather information locally or globally for the rest of this layer.

The router is **not** a list of hand-written rules such as “if the token is a pronoun, use global attention.” It is a small set of trainable numbers — tiny compared with the rest of the model — whose values are discovered during training, just like every other number in the network.

##### 5.3 How the switch works inside one layer

Here is what happens to one token inside one layer of your model:

1. The token has its current list of numbers, which describes what the model knows about it so far.
2. The router reads that list.
3. Based on what it reads, the router makes one of two choices:
   - **Choice A — local:** this token gathers information only from nearby tokens inside a fixed window.
   - **Choice B — global:** this token gathers information from every earlier token in the text.
4. The token performs the chosen type of attention and produces its updated list of numbers.
5. That updated list passes to the next layer.

A different token in the same sentence can make a different choice at the same layer. Token 5 might be sent local while token 6 is sent global. The decision is made separately for every token, every time.

##### 5.4 Why per-token decisions matter

In a fixed hybrid design, the pattern is the same for every token. If the human designer chose layer 3 to be local, then every token in layer 3 is local — even the tokens that genuinely need long-range information.

With your dynamic switch:

- A common word like “the” or “and” might be sent local most of the time, because nearby grammar is enough to predict it.
- A pronoun like “it” might be sent global, because understanding “it” requires looking back at a noun introduced far earlier.
- The first token after a paragraph break might be sent global, because the new topic likely connects to ideas earlier in the document, not just the last few tokens.

Different tokens face different situations, so allowing different decisions per token is the point of the switch.

##### 5.5 The two options remain the same

Important: the switch does not invent a new kind of attention. It chooses between two existing options you already know from Pillars 2 and 3:

- **Local attention:** restricted window of nearby tokens.
- **Global attention:** all earlier tokens allowed.

The mechanism inside each option — compare, convert to shares, collect, merge — is unchanged. Only the allowed list changes, and now that allowed list is chosen by the router instead of by a fixed human pattern.

##### 5.6 How the router learns

The router’s numbers start as random values. During training, the model makes next-token predictions and measures how wrong it was. The training process adjusts every number in the model to reduce mistakes — including the router’s numbers.

As training continues, the router gradually discovers which kinds of tokens tend to benefit from local attention and which tend to benefit from global attention. No human tells the router what a pronoun is or what a paragraph break is. The router learns those associations indirectly, because making good choices helps the model predict better.

##### 5.7 What your thesis does not change

To keep the project focused, your thesis leaves everything else exactly as it is in a standard model:

- The job is still next-token prediction.
- Training still adjusts numbers based on prediction mistakes.
- The per-token transformation inside each layer is unchanged.
- The backward-only rule (a token never gathers from later tokens) stays fixed.
- The vocabulary, tokens, and layers remain standard.

Only the local-versus-global decision inside the attention step becomes dynamic and learned.

##### 5.8 What your thesis will test

After building this model, you will compare it against the three fixed arrangements from Pillar 4 under identical conditions:

1. Pure local attention everywhere.
2. Pure global attention everywhere.
3. Fixed hybrid attention.

You will measure prediction quality and computation cost. You will also examine what the router learned — which tokens choose global attention, whether those tokens correspond to recognizable situations, and whether the decisions remain sensible on longer text than seen during training.

---

**Quick check.** Answer these in your own words:

1. What is the one modification your thesis adds to a standard language model layer?
2. Is the router a hand-written rule or a learned component?
3. Can two different tokens in the same sentence make different local/global choices at the same layer?
4. What two attention options does the router choose between?
5. What does the router use to make its decision — the token’s current list of numbers, or a fixed position pattern?

If any part is unclear, ask about that part. When you are ready, say “proceed” and I will explain Pillar 6: how the model learns — training, loss, and what the router is actually adjusting.

---

### I.20 — Request to read and analyze the 28-paper literature file

*Source: main thesis session, message 214, user, 2026-11-23 05:18:14 UTC. Reproduced verbatim below.*

before moving on to pillar 6. I want you to read and analyze the literature_review_master.md file in "C:\Users\Prova\Desktop\thesis". I need you to properly understand the prior works, understand their gaps, their methodology, results and how their work is relevant to my thesis project. Given your understanding of the literature I will give you further instructions. Do not miss any key points and analyze every single paper.

---

### I.21 — Cross-cutting synthesis, gaps, and thesis position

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

### I.22 — Request for a complete project plan

*Source: main thesis session, message 263, user, 2026-11-23 05:31:47 UTC. Reproduced verbatim below.*

Now given my thesis project discussion so far. Can you give me full detailed and comprehensive plan of how to proceed? I need you to first explain what my project is. How to proceed to the methodology. WHat dataset will I be using for this project. What would be the model training process. Give me an in depth comprehensive overview of the entire thesis project.

---

### I.23 — Complete thesis project plan

*Source: main thesis session, message 264, assistant, 2026-11-23 05:31:47 UTC. Reproduced verbatim below.*

### Complete Thesis Project Plan

Below is the full plan, written as a document you can adapt into your proposal and methodology chapters. It covers: what the project is, the methodology, the datasets, the training process, the evaluation, the timeline, and the risks.

---

#### Part 1: What your project is

##### 1.1 The problem

Transformer language models process text through stacked layers. In every layer, each token gathers information from other tokens through attention. In the standard design, every token may attend to every earlier token — this is **global attention**. Global attention has two costs:

1. **Computational cost:** the number of token-to-token comparisons grows with the square of the sequence length. Doubling the text length quadruples the work.
2. **Wasted computation:** research on trained models shows that most comparisons between distant tokens contribute almost nothing to the prediction. Most tokens need only nearby context.

The cheaper alternative is **local attention**: each token may attend only to a fixed window of nearby tokens. This reduces cost from quadratic to linear, but it removes the ability to use information from far away.

Current production models use **fixed hybrids**: humans decide before training which layers use local attention and which use global attention (for example, five local layers followed by one global layer, repeated). This is cheaper than global attention everywhere, but it is rigid: the same pattern applies to every input and every token. Tokens that need long-range information do not necessarily get it, and tokens that need only local information still pass through expensive global layers.

##### 1.2 Your proposed solution

Your thesis proposes a model that decides **for itself, separately for each token in each layer**, whether that token should use local attention or global attention. The decision is made by a small **router** — a tiny learned component that reads the token's current internal representation and selects one of the two attention modes.

The router is not programmed with rules. It is trained together with the rest of the model through standard next-token prediction. The model discovers on its own which tokens benefit from local attention and which benefit from global attention.

##### 1.3 Your research questions

Your thesis answers four questions:

**RQ1 (Primary):** At equal computational budget, does a learned per-token local/global router achieve better prediction quality than a fixed hybrid pattern?

**RQ2 (Interpretability):** What kinds of tokens does the router send to global attention? Do these correspond to recognizable linguistic situations (pronouns, paragraph starts, rare words)?

**RQ3 (Compute-adaptive inference):** Can one trained model adjust its global-attention budget at inference time without retraining, trading quality for speed?

**RQ4 (Length generalization):** Do the router's decisions remain sensible on inputs longer than those seen during training?

##### 1.4 Your contributions

1. A minimal two-branch formulation (local vs global, per token, query-side) with systematic ablations — no paper in your literature review studies this exact minimal design in isolation.
2. A systematic interpretability analysis of what the router learns — LoGo (the closest prior work) reports patterns only qualitatively.
3. A compute-adaptive inference study — no prior paper turns the global budget up/down at inference with a fixed trained router.
4. A controlled small-scale comparison (70–125M parameters) under identical conditions — all dynamic sparse papers train at 1B+ parameters on large clusters; no controlled small-scale study exists.
5. A length-generalization study of routing decisions — not addressed by LoGo, NSA, or MoBA.

##### 1.5 How your project differs from the closest prior work

The closest paper is **LoGo** (Pan et al., 2026), which already implements token-level dynamic local-global attention with a learned gate. Your thesis must position itself honestly relative to LoGo:

| Aspect | LoGo | Your thesis |
|--------|------|-------------|
| Core idea | Token-level learned local/global gate | Same core idea |
| Branches | Local (w=128) + global, with per-head transformation and ContextNorm | Local (w=512) + global, minimal two-branch design, no extra transformations |
| Budget control | Adaptive threshold maintains target ratio during training | Load-balancing loss during training; inference-time budget knob (RQ3) |
| Interpretability | Qualitative patterns reported | Systematic linguistic analysis (RQ2) |
| Length generalization | Not studied | Studied explicitly (RQ4) |
| Scale | 200M–3.3B parameters, 100B tokens | 70–125M parameters, 2–5B tokens |
| Evaluation | Training loss, WikiText, Lambada, commonsense, RULER | Perplexity, RULER, attention FLOPs, router analysis |

Your thesis does not claim to invent the core idea. It claims to provide the first controlled, small-scale, systematically analyzed study of the minimal version — which is a legitimate and defensible contribution.

---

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

#### Part 6: Thesis structure and timeline

##### 6.1 Thesis chapters

1. **Introduction** — problem, motivation, research questions, contributions.
2. **Background** — transformers, attention, local vs global attention, efficient attention literature.
3. **Related Work** — fixed sparse patterns, dynamic sparse attention, routing, long-context methods; position your work relative to LoGo, NSA, MoBA, Longformer, BigBird, Routing Transformer.
4. **Methodology** — model architecture, router design, training procedure, baselines, evaluation metrics.
5. **Experiments** — main comparison (RQ1), ablations.
6. **Analysis** — router interpretability (RQ2), compute-adaptive inference (RQ3), length generalization (RQ4).
7. **Discussion** — what the results mean, limitations, threats to validity.
8. **Conclusion** — summary, contributions, future work.

##### 6.2 Timeline (20 weeks)

| Weeks | Task |
|-------|------|
| 1–2 | Literature review completion; finalize proposal; set up codebase (nanoGPT or similar) |
| 3–4 | Implement baselines (full, local, fixed hybrid); validate training pipeline |
| 5–6 | Implement router (soft); first routed training run; debug |
| 7–8 | Implement hard routing (STE/Gumbel); load-balancing loss; main comparison at 2B tokens |
| 9–10 | Main runs at 5B tokens; 2–3 seeds; statistical analysis |
| 11–12 | Ablations (granularity, temperature, λ, window, budget) |
| 13–14 | Router interpretability analysis (RQ2); compute-adaptive inference (RQ3) |
| 15–16 | Length generalization (RQ4); final experiments |
| 17–18 | Write chapters 1–4 |
| 19–20 | Write chapters 5–8; figures; revisions |

##### 6.3 Deliverables

- Code repository (training scripts, model, evaluation).
- Trained model checkpoints (at least the main comparison models).
- Results tables and figures.
- Thesis document (8 chapters, ~60–100 pages depending on your department's requirements).

---

#### Part 7: Risks and mitigations

| Risk | Likelihood | Mitigation |
|------|-----------|------------|
| Router collapse (all tokens choose one branch) | High without countermeasure | Load-balancing loss; monitor gate distribution every 100 steps |
| LoGo already covers the core idea | Certain | Position as minimal two-branch study + interpretability + compute-adaptive inference + length generalization; cite LoGo explicitly |
| Results show no advantage over fixed hybrid | Moderate | Even a null result is a valid thesis finding; analyze why; report honestly |
| Training takes longer than planned | Moderate | Start with 70M model and 2B tokens; scale up only after pipeline is validated |
| GPU memory insufficient | Moderate | Gradient checkpointing; smaller micro-batch; shorter context for ablations |
| Loss spikes / instability | Moderate | Gradient clipping; lower LR; longer warmup; monitor |
| Hard routing does not train well | Moderate | Fall back to soft routing for main results; report hard routing as exploratory |
| Insufficient compute for all ablations | Moderate | Prioritize RQ1 and RQ2; run RQ3/RQ4 at smaller scale if needed |

---

#### Part 8: What to do first

**This week:**
1. Finalize the proposal document (use Part 1 of this plan).
2. Set up the codebase: clone nanoGPT or a similar small GPT implementation; verify it trains on a small sample.
3. Download the pretraining dataset sample (FineWeb-Edu or C4, ~10 GB).
4. Measure your GPU throughput: train a 70M model for 100 steps; record tokens/second and memory usage.

**Next week:**
5. Train the pure global baseline on 500M tokens; confirm the loss curve is sensible.
6. Train the pure local baseline on the same data; compare.
7. Begin implementing the router (soft version).

Do not start with the router. Start with the baselines. You cannot evaluate a new design without a working reference.

---

This plan is complete enough to serve as your methodology chapter skeleton. The next step is to begin Stage 1 (pipeline validation) and to decide whether you want to implement the router first in soft form or reproduce a fixed hybrid baseline first. When you are ready, tell me which stage you want to start, and I will help you set up the code and the first training run.

---

### I.24 — Questions about LoGo, novelty, and hardware

*Source: main thesis session, message 333, user, 2026-11-23 06:28:14 UTC. Reproduced verbatim below.*

I need to understand a few things. Firstly, what is the main difference between Logo and my project. Please explain comprehensively but with simple terms on what was done on that paper and what will I be doing different. I need to understand what is my novel contribution to this thesis. Please explain all this in comprehension. and I want to clarify one thing. I have a gtx 1660, 16 gb ram pc at home. I indend to perform test runs of the pipeline at home to ensure everything works properly and then conduct the main model runs at the lab pc. I will have limited time at my lab pc. On average I will be getting 6-7 hours of pc time at my lab, 5 days a week and around 3-4 weeks total. So given that, how will my thesis implementation be? Please explain these to me in comprehensive details. Do not summarize or shorten your answer. and do not leave any key points out.

---

### I.25 — LoGo versus this thesis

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

### I.26 — Request to build the knowledge-base package

*Source: main thesis session, message 345, user, 2026-11-23 07:28:25 UTC. Reproduced verbatim below.*

Now with all this context in mind, I need you to create a new folder and do the following: # Thesis Knowledge Consolidation and Project Documentation

I have completed an extensive learning and research discussion regarding my thesis project.

I want you to consolidate our discussions⅞ into a structured research documentation package.

**Important instructions:**

1. Do not invent research decisions or fill gaps with assumptions.
2. Distinguish established facts, supervisor-provided instructions, literature-supported findings, AI suggestions and unresolved questions.
3. Preserve references to research papers, including titles, authors, publication years and DOI/URLs where available. Flag references that have not been independently verified.
4. Identify contradictions or outdated decisions in our conversation.
5. Explain technical concepts in language appropriate for a beginner researcher.

Create the following Markdown documents:

- `conversation_archive.md`: Organized archive of our discussions.
- `research_foundations.md`: Technical concepts and theoretical foundations.
- `literature_review.md`: Relevant research papers, methods and research gaps.
- `methodology.md`: Detailed explanation of the proposed research methodology.
- `experimental_design.md`: Dataset, models, training/inference procedures, validation, testing and evaluation metrics, as applicable.
- `project_roadmap.md`: Detailed implementation and research milestones.
- `open_questions.md`: Unresolved questions, missing information and assumptions requiring verification.
- `decision_log.md`: Important research decisions and their justifications.

Do not start implementing the project.

The objective is to create a reliable knowledge base that another AI coding assistant can independently examine before any implementation begins. Keep in mind to keep the files extremely detailed and comprehensive. DO not miss any key details and create the files with all details about everything. If you understand all my instructions then proceed.

---

### I.27 — Final package status report

*Source: main thesis session, message 884, assistant, 2026-11-23 08:00:06 UTC. Reproduced verbatim below.*

The eight-document knowledge base is complete and structurally verified: all files exist, none contain placeholders, and the cross-document corrections landed.

| File | Contents |
|---|---|
| `conversation_archive.md` | Chronology, label conventions, package status, reading order |
| `research_foundations.md` | Beginner-level technical primer |
| `literature_review.md` | 28-paper analysis, LoGo deep dive, seven proposed differences, reference verification table |
| `methodology.md` | RQ1–RQ4, router design, baselines, ablations, analysis methods, threats to validity |
| `experimental_design.md` | Datasets, 63.6M config, run matrix, GPU-hour scenarios, evaluation protocols |
| `project_roadmap.md` | Phases 0–8, lab sprint, milestones, risk register, decision gates |
| `open_questions.md` | Q1–Q130 by priority, assumptions register, supervisor question list |
| `decision_log.md` | D1–D35, superseded decisions, contradictions, pending decisions, audit trail |

**What the consolidation surfaced**

- **Zero supervisor instructions or approvals** are recorded anywhere. Every design choice is either a researcher constraint, an established fact, a literature claim, or an unapproved AI proposal.
- **LoGo is the main novelty risk.** The core mechanism is not novel; the defensible contribution is the controlled study and analysis. The LoGo date/ID mismatch (`2608` = August 2026 vs. stated September 1, 2026) is flagged.
- **The original run budget does not fit.** Five models × one seed is roughly 55–95 GPU hours at 0.5B tokens per run. Two to four seeds plus two to four ablations only fit at fast throughput; prioritized Lean/Base/Full scenarios are documented.
- **Soft routing is not an efficiency method.** It computes both branches. Hard routing may not save wall-clock time without custom kernels.
- **At 2K, attention is only ~5–6% of training compute.** The efficiency argument belongs at long inference contexts, not at 2K training.
- **All 28 references remain unverified**, the MOGA name collision is unresolved, and the Sparse Transformers venue is flagged.
- **`Related_Studies.docx` is still unread** and may contain supervisor-approved related work or requirements.

**What blocks everything now (P0)**

Supervisor approval and framing; thesis level, deadline, format, and citation style; whether a novel mechanism is required; the AI-use policy; confirmed lab hardware and access; data license; and the contents of `Related_Studies.docx`.

The three files to read first are `conversation_archive.md`, `decision_log.md`, and `open_questions.md` — they contain the constraints and unresolved decisions that the later documents depend on.

---

### I.28 — Request for exact, unabridged documentation

*Source: main thesis session, message 906, user, 2026-11-23 08:24:04 UTC. Reproduced verbatim below.*

I do not want you to give me summarized or shortened versions of the files. The conversation file should have the exact entire conversation here. and the other documents should also have every detail in comprehension. no summary or shortened text. full detailed and comprehensive

---

## Part II — Structured analysis

## 1. How to use this document

### 1.1 Priority levels

| Priority | Meaning | When it must be answered |
|---|---|---|
| **P0** | Blocks any implementation or blocks the thesis's legitimacy | Before writing code or before the supervisor meeting |
| **P1** | Blocks the main training runs or the primary analysis | Before the lab sprint |
| **P2** | Blocks writing, submission, or a defensible claim | Before the relevant chapter or before submission |
| **P3** | Improves quality but does not block progress | When time allows |

### 1.2 Status labels

| Status | Meaning |
|---|---|
| **Open** | No answer recorded. |
| **Assumption** | A working assumption is being used for planning, but it is not verified. |
| **Needs verification** | A claim or number exists but has not been checked against a primary source. |
| **Partially answered** | Some information exists, but a key part is missing. |
| **Answered** | Confirmed by the researcher, supervisor, or a primary source. |

### 1.3 The rule

`[AI-SUGGESTION]` If a question is marked **Open** or **Assumption**, an AI coding assistant must not silently choose an answer and present it as a decision. It may propose an option, but the proposal must be labeled `[AI-SUGGESTION]` and recorded in `decision_log.md`.

---

## 2. Blocking summary

### 2.1 P0 — before any implementation

1. **Q1. Supervisor approval.** Is the topic approved?
2. **Q2. Thesis requirements.** Level, deadline, length, format, citation style.
3. **Q3. Novelty requirement.** Must the thesis contain a novel mechanism, or is an empirical study acceptable?
4. **Q4. LoGo positioning.** Is the “controlled study + analysis” framing acceptable given that LoGo already implements the core mechanism?
5. **Q5. AI-use policy.** What assistance is permitted and what must be disclosed?
6. **Q6. Lab hardware.** What GPU, VRAM, RAM, disk, and software does the lab actually have?
7. **Q7. Lab access.** Are the hours, days, and remote/overnight rules as assumed?
8. **Q8. Data license.** Can the chosen corpus be used, stored, and (if needed) redistributed?
9. **Q9. `Related_Studies.docx` review and approval.** The document is an AI-generated draft dated 2026-11-13 (reported as ~3,900 words and 27 references), not a supervisor-supplied requirement. Has the supervisor reviewed it, and are its references and its LoGo characterization approved? Its contents still require independent verification against the source PDFs.

### 2.2 P1 — before the lab sprint

1. **Q10. Corpus and tokenizer.** Which exact dataset snapshot and tokenizer?
2. **Q11. Positional encoding.** RoPE, learned absolute, or ALiBi?
3. **Q12. Training length.** 2,048 or 4,096?
4. **Q13. Primary routing mode.** Soft, hard, or both?
5. **Q14. Balancing mechanism and target.** None, squared loss, Switch-style, fixed, or adaptive threshold; what target fraction?
6. **Q15. Window size.** 128, 256, 512, or 1,024?
7. **Q16. Seed count and run matrix.** What fits the measured throughput?
8. **Q17. Compute matching.** Equal parameters and tokens, equal FLOPs, or a quality–compute frontier?
9. **Q18. Non-inferiority margin.** What counts as “matching” full attention?
10. **Q19. Evaluation suite.** Full, reduced, or pilot-level?
11. **Q20. Hard-routing implementation.** STE, Gumbel, or both; does it actually save wall-clock time?
12. **Q91–Q92. LoGo verification.** Does LoGo exist, and what exactly does it report about interpretability, budget control, and length generalization?

### 2.3 P2 — before submission

1. **Q21. All references verified.** Titles, authors, years, venues, DOIs/arXiv IDs.
2. **Q22. MOGA collision resolved.** 1995 genetic algorithms vs 2026 attention paper.
3. **Q23. LoGo claims verified.** The differentiators must be checked against the paper.
4. **Q24. Data and code licenses.** Redistribution and release.
5. **Q25. AI-assistance disclosure.** Written according to policy.
6. **Q26. Statistical reporting.** Enough seeds and appropriate tests.
7. **Q27. Negative-result framing.** If the results are null, how are they presented?
8. **Q28. Thesis format.** Template, length, figures, appendices.

---

## 3. Academic and administrative questions

| ID | Priority | Question | Why it matters | Current status | How to resolve |
|---|---|---|---|---|---|
| Q1 | P0 | Has the supervisor approved the topic? | Everything depends on it | **Open.** No approval recorded | Supervisor meeting; written confirmation |
| Q2 | P0 | What is the thesis level (undergraduate, master's, doctoral)? | Determines scope, novelty, and length | **Open.** Never stated | Ask supervisor/program |
| Q3 | P0 | What is the submission deadline? | Determines the 20-week plan and the lab sprint | **Open.** Never stated | Ask supervisor/program |
| Q4 | P0 | What are the required length, format, and citation style? | Affects writing and reference management | **Open.** Never stated | Program handbook |
| Q5 | P0 | Must the thesis contain a novel mechanism? | The proposed contribution is a study, not a mechanism | **Open.** Critical risk | Ask supervisor explicitly |
| Q6 | P0 | Is the “controlled study + interpretability + budget control + length generalization” framing acceptable? | This is the only defensible positioning relative to LoGo | **Open.** AI-suggested only | Supervisor meeting with the LoGo summary |
| Q7 | P0 | What is the university's policy on AI-assisted writing, coding, and literature review? | Non-compliance can be serious | **Open.** Never discussed | Program handbook; ask supervisor |
| Q8 | P1 | Is there a required ethics review for web-text language modeling? | Some programs require a light review even for public text | **Open.** Not discussed | Ask supervisor |
| Q9 | P1 | Is there a required data-management plan? | Affects storage and release | **Open.** Not discussed | Program handbook |
| Q10 | P1 | Is there a required progress-report or milestone schedule? | Affects the roadmap | **Open.** Not discussed | Ask supervisor |
| Q11 | P2 | Who are the examiners, and what is the viva format? | Affects preparation | **Open.** Not discussed | Program handbook |
| Q12 | P2 | Is there funding for cloud compute, data storage, or conference travel? | Could relieve the lab bottleneck | **Open.** No cloud budget assumed | Ask supervisor |

`[AI-SUGGESTION]` The most important administrative question is **Q5**. If the program requires a novel mechanism, the current plan may be rejected even if the empirical study is well executed. This must be resolved before any code is written.

---

## 4. Scope and novelty questions

| ID | Priority | Question | Why it matters | Current status | How to resolve |
|---|---|---|---|---|---|
| Q13 | P0 | Is token-level local/global routing already fully covered by LoGo? | The core mechanism is not novel | **Needs verification.** Based on the compiled summary, not the paper | Read LoGo and any follow-up work |
| Q14 | P0 | Does LoGo already provide systematic interpretability, inference-time budget control, or length generalization? | These are the claimed differentiators | **Needs verification.** Compiled summary says no, but must be checked | Read LoGo's experiments and appendix |
| Q15 | P1 | Is a minimal two-branch model still interesting if LoGo uses a more complex design? | Simplicity is a contribution only if it yields insight | **Open.** AI-suggested | Supervisor and literature discussion |
| Q16 | P1 | Should the thesis add a small novel component to reduce novelty risk? | A purely empirical study may be seen as incremental | **Open.** Not decided | Supervisor; cost-benefit analysis |
| Q17 | P1 | What would count as a sufficient contribution for the thesis level? | Prevents over- or under-scoping | **Open.** Depends on Q2/Q5 | Supervisor |
| Q18 | P2 | Is the thesis allowed to reproduce or extend LoGo's code? | Could strengthen the comparison but may be infeasible | **Open.** No code checked | Check LoGo repository/paper |
| Q19 | P2 | Is a negative or null result acceptable? | The router may not beat baselines | **Open.** Program-dependent | Supervisor |
| Q20 | P2 | Should the thesis target a workshop or conference paper? | Affects timeline and scope | **Open.** Not discussed | Supervisor |

`[CONTRADICTION]` Earlier conversation called the work “novel” and also admitted that LoGo already implements the core mechanism. Both cannot be true in the strong sense. The defensible claim is a **novel controlled study and analysis**, not a novel mechanism. This must be stated consistently in the thesis, the proposal, and any supervisor discussion.

---

## 5. Hardware and environment questions

| ID | Priority | Question | Why it matters | Current status | How to resolve |
|---|---|---|---|---|---|
| Q21 | P0 | What is the exact lab GPU model? | The plan assumes RTX 3060 12 GB | **Assumption.** Stated earlier, not re-verified | Check the machine or ask the lab |
| Q22 | P0 | How much VRAM does it have? | Determines micro-batch and model size | **Assumption.** 12 GB | `nvidia-smi` |
| Q23 | P0 | How much system RAM and disk? | Affects data and checkpoint handling | **Assumption.** 32 GB RAM; disk unknown | Check the machine |
| Q24 | P0 | What is the exact lab access schedule? | The entire sprint plan depends on it | **Partially answered.** 6–7 h/day, 5 days/week, 3–4 weeks | Confirm dates and rules |
| Q25 | P1 | Can jobs run overnight or remotely? | Could double the effective lab time | **Open.** Not discussed | Ask the lab |
| Q26 | P1 | Does the lab PC have internet access? | Needed for downloads and packages | **Open.** Not confirmed | Check |
| Q27 | P1 | Are software installations permitted? | The environment may need PyTorch, CUDA, etc. | **Open.** Not confirmed | Ask the lab administrator |
| Q28 | P1 | What are the CUDA, driver, and PyTorch versions? | Compatibility and reproducibility | **Open.** Unknown | Check |
| Q29 | P1 | Is the lab PC shared with other students? | Contention changes throughput and access | **Open.** Not discussed | Ask the lab |
| Q30 | P1 | Is there a UPS or protected power supply? | A power loss can corrupt a checkpoint | **Open.** Unknown | Check |
| Q31 | P1 | What is the exact home GPU model and VRAM? | The plan assumes GTX 1660 6 GB | **Assumption.** Not verified | `nvidia-smi` |
| Q32 | P1 | What is the home OS and WSL availability? | Affects tooling and file paths | **Partially answered.** Windows; WSL unknown | Check |
| Q33 | P2 | Is there enough home disk for data and checkpoints? | The dataset and checkpoints need several GB | **Open.** Unknown | Check free space |
| Q34 | P2 | Is there a backup drive or cloud storage? | Protects against data loss | **Open.** Unknown | Check |
| Q35 | P2 | Is the home internet fast enough to download the corpus? | Could take hours or days | **Open.** Unknown | Speed test |

`[AI-SUGGESTION]` The lab GPU specification is the single most important hardware unknown. If it is not an RTX 3060 12 GB, the entire run matrix and time estimate change. Verify it before Phase 4.

---

## 6. Data questions

| ID | Priority | Question | Why it matters | Current status | How to resolve |
|---|---|---|---|---|---|
| Q36 | P1 | Which pretraining corpus: FineWeb-Edu, C4, or another? | Affects quality, license, and comparability | **Open.** Both proposed; neither chosen | Check license, availability, and supervisor preference |
| Q37 | P1 | Which exact snapshot/version? | Datasets change over time | **Open.** No version recorded | Pin a HuggingFace revision or local copy |
| Q38 | P1 | What is the license, and does it permit research use and derived data? | Legal and ethical requirement | **Open.** Not checked | Read the dataset card/license |
| Q39 | P1 | How many tokens exactly: 0.5B, 0.3B, or another budget? | Determines training time and statistical power | **Assumption.** 0.5B main | Decide after throughput pilot |
| Q40 | P1 | Which tokenizer: GPT-2 BPE or another? | Changes vocabulary, sequence length, and comparability | **Assumption.** GPT-2 BPE | Decide before tokenization |
| Q41 | P1 | How are documents split into train/validation/test? | Leakage and comparability | **Open.** No split policy finalized | Define and document |
| Q42 | P1 | How is packing handled, and are paragraph boundaries preserved? | RQ2 needs paragraph-initial tokens | **Open.** Packing policy proposed, not final | Implement metadata preservation |
| Q43 | P1 | How is deduplication done? | Contamination and quality | **Open.** Method not chosen | Choose a practical method |
| Q44 | P1 | How is evaluation contamination checked? | WikiText/PG-19 may overlap | **Open.** No check run | 13-gram overlap |
| Q45 | P2 | Is the corpus English-only? | Scope of claims | **Assumption.** Mostly English | Check corpus card |
| Q46 | P2 | Are there personal or sensitive data in the corpus? | Ethics | **Open.** Not assessed | Check corpus documentation; filter if needed |
| Q47 | P2 | Will the tokenized data be released? | Reproducibility vs license | **Open.** Not decided | Check license and supervisor |
| Q48 | P2 | Is a smaller local corpus needed for home pilots? | Home disk and speed | **Open.** Not chosen | Use a small public sample |

`[AI-SUGGESTION]` Do not mix corpora between models. If the corpus changes mid-project, all models must be retrained or the comparison is confounded.

---

## 7. Model and training questions

| ID | Priority | Question | Why it matters | Current status | How to resolve |
|---|---|---|---|---|---|
| Q49 | P1 | Is 63.6M the right parameter count, or should it be 50M or 70M? | Affects time, memory, and comparability | **AI-SUGGESTION.** Concrete config proposed | Pilot and supervisor |
| Q50 | P1 | Is 12 layers / 512 hidden / 8 heads the right shape? | Depth and width affect routing and quality | **AI-SUGGESTION.** Not finalized | Pilot; compare with 6/768 or 16/448 |
| Q51 | P1 | RoPE, learned absolute positions, or ALiBi? | RQ4 is confounded by this choice | **Open.** RoPE proposed | Decide before main runs |
| Q52 | P1 | Train at 2,048 or 4,096 tokens? | Efficiency relevance and memory | **Open.** 2,048 assumed | Pilot; lab memory |
| Q53 | P1 | Is the 512-token local window right? | Affects quality and compute | **AI-SUGGESTION.** 512 proposed | Ablation or literature |
| Q54 | P1 | Is the router a linear layer on the hidden state, or something else? | Core design | **AI-SUGGESTION.** Linear 2×d proposed | Pilot |
| Q55 | P1 | Is the router shared across heads or per-head? | Expressivity and analysis | **AI-SUGGESTION.** Shared proposed | Ablation |
| Q56 | P1 | Is soft or hard routing the primary model? | Run matrix and claims | **Open.** Both proposed | Pilot stability |
| Q57 | P1 | STE or Gumbel-softmax for hard routing? | Stability and gradient flow | **Open.** Both mentioned | Pilot |
| Q58 | P1 | What balancing mechanism and target fraction? | Collapse and compute | **Open.** Squared loss, 10% proposed | Pilot and budget |
| Q59 | P1 | Is the balancing loss computed per layer or globally? | Prevents layer-wise collapse | **Open.** Not decided | Pilot |
| Q60 | P1 | Are tokens with \(t < 512\) excluded from routing statistics? | They are unidentifiable | **AI-SUGGESTION.** Yes | Implement and document |
| Q61 | P1 | What learning rate, batch size, and schedule? | Quality and stability | **AI-SUGGESTION.** 3e-4, 131k tokens, cosine | Pilot |
| Q62 | P1 | Is 0.5B tokens enough to see differences? | Models are undertrained | **Open.** 8 tokens/parameter | Pilot; literature |
| Q63 | P1 | How many seeds are feasible? | Statistical claims | **Open.** 2–4 proposed, budget-limited | Throughput pilot |
| Q64 | P1 | Is the fixed hybrid placement (layers 6 and 12) right? | Baseline strength | **AI-SUGGESTION.** Proposed | Ablation or literature |
| Q65 | P1 | Should the fixed hybrid be 5:1 or another ratio? | Comparability with production models | **LITERATURE.** 5:1 reported, not verified | Verify Gemma/gpt-oss |
| Q66 | P1 | Should global and local branches share QKV projections? | Quality and parameter count | **AI-SUGGESTION.** Shared proposed | Ablation |
| Q67 | P1 | Should the router see the query vector instead of the hidden state? | Decision input | **AI-SUGGESTION.** Hidden state proposed | Ablation |
| Q68 | P2 | Should the router be initialized to favor local or global? | Early training and collapse | **AI-SUGGESTION.** Zero init | Pilot |
| Q69 | P2 | Should progressive masking be used? | Stabilizes hard routing | **AI-SUGGESTION.** Optional | Ablation |
| Q70 | P2 | Should the model use dropout? | Regularization at small scale | **AI-SUGGESTION.** 0.0 | Pilot |
| Q71 | P2 | Should the output embeddings be tied? | Parameter count | **AI-SUGGESTION.** Tied | Standard practice |
| Q72 | P2 | Should the model use bias terms? | Minor parameter and implementation choice | **AI-SUGGESTION.** Yes | Standard practice |

`[CONTRADICTION]` The proposal text says “approximately 70–125 million parameters,” while the revised plan says 50–70M. The concrete 63.6M config is inside the revised range but outside the low end of the proposal range. The proposal must be revised before it is shown to the supervisor.

---

## 8. Evaluation questions

| ID | Priority | Question | Why it matters | Current status | How to resolve |
|---|---|---|---|---|---|
| Q73 | P1 | Is validation loss/perplexity the primary metric? | Determines the main claim | **AI-SUGGESTION.** Yes | Supervisor |
| Q74 | P1 | Which held-out corpus for the primary metric? | Comparability | **Open.** Same-corpus split proposed | Decide with data |
| Q75 | P1 | Which zero-shot benchmarks, if any? | At 63M, many are near chance | **AI-SUGGESTION.** Lambada, PIQA, HellaSwag, WinoGrande, ARC | Pilot; time |
| Q76 | P1 | Is NIAH feasible and meaningful at 63M? | Long-context evidence | **Open.** Proposed, not tested | Pilot |
| Q77 | P1 | Which RULER subset, if any? | Standard long-context benchmark | **Open.** Not chosen | Check implementation cost |
| Q78 | P1 | What budget values for RQ3? | Quality–compute curve | **AI-SUGGESTION.** 0/1/5/10/16.7/25/50/100% | Pilot |
| Q79 | P1 | Is the budget per layer, per sequence, or global? | Changes the intervention | **Open.** Not decided | Define before evaluation |
| Q80 | P1 | What is the non-inferiority margin? | Makes H1 falsifiable | **Open.** 1%, 2%, or 5% proposed | Pre-specify before results |
| Q81 | P1 | How many seeds for the primary comparison? | Statistical power | **Open.** Budget-limited | After pilot |
| Q82 | P1 | Which statistical test for seed-level comparisons? | Few seeds | **Open.** Paired difference/range proposed | Consult a statistician |
| Q83 | P1 | How is routing category labeling done? | RQ2 validity | **Open.** spaCy/heuristics proposed | Pilot; manual validation |
| Q84 | P1 | What is the causal intervention design? | Strongest RQ2 evidence | **AI-SUGGESTION.** Forced local/global | Implement and pilot |
| Q85 | P1 | How is attention mass beyond the window measured? | Tests whether global is used | **Open.** Proposed, not implemented | Implement |
| Q86 | P2 | Is a human evaluation needed? | Not typical for a pretraining study | **Assumption.** No | Supervisor |
| Q87 | P2 | Is BLiMP or another linguistic benchmark needed? | Linguistic competence evidence | **Open.** Optional | Time |
| Q88 | P2 | How is efficiency measured fairly? | FLOPs vs wall-clock | **Open.** Both proposed | Implement benchmark |
| Q89 | P2 | Is 8K a fair length-generalization test? | RoPE may fail for all models | **Open.** Not tested | Pilot |
| Q90 | P2 | Should the test set be used once or repeatedly? | Multiple looks inflate false positives | **Open.** Protocol not frozen | Freeze before test |

`[CONTRADICTION]` The plan says the thesis will evaluate “downstream performance,” but at 63M parameters the zero-shot benchmarks may be at chance. The thesis must either use more sensitive synthetic/linguistic tasks or explicitly downgrade downstream claims. It cannot treat near-chance accuracy as evidence about routing.

---

## 9. Literature and reference questions

| ID | Priority | Question | Why it matters | Current status | How to resolve |
|---|---|---|---|---|---|
| Q91 | P1 | Does LoGo (arXiv:2608.29539) exist and is it accessible? | Closest prior work; the novelty framing depends on it | **Needs verification.** AI-recalled ID | Check arXiv |
| Q92 | P1 | What exactly does LoGo report about interpretability, budget control, and length generalization? | The differentiators depend on it | **Needs verification.** Compiled summary only | Read the paper |
| Q93 | P2 | Is LoGo peer-reviewed or a preprint? | Affects how it is cited | **Needs verification.** Compiled file says preprint | Check venue |
| Q94 | P2 | Is there LoGo code available? | Could enable a reproduction or comparison | **Open.** Not checked | Search repository |
| Q95 | P2 | Is the 1995 MOGA paper relevant? | It is not attention-related | **Contradiction.** Name collision | Remove or replace |
| Q96 | P2 | Does “MoGA: Mixture-of-Groups Attention” (ICLR 2026) exist? | Potentially relevant | **Needs verification.** Web search only | Check ICLR proceedings |
| Q97 | P2 | Are the Gemma 3 and gpt-oss 5:1 local/global ratios correct? | Baseline justification | **Needs verification.** Web search only | Read technical reports |
| Q98 | P2 | Are the arXiv IDs for the 28 papers correct? | Citation accuracy | **Needs verification.** Many AI-recalled | Check each on arXiv |
| Q99 | P2 | Are the missing DOIs/URLs findable? | Citation completeness | **Open.** Several missing | Search DOI/venue |
| Q100 | P2 | Was `literature_review_master.md` produced by the researcher, a supervisor, or an AI tool? | Affects trust in its summaries | **Open.** Not stated | Ask the researcher |
| Q101 | P2 | Have the 28 PDFs been read in full? | The summaries may be inaccurate | **Open.** Not confirmed | Read key papers |
| Q102 | P2 | Are there newer papers (2026) that subsume the thesis? | Novelty risk | **Open.** No fresh search | Search before submission |
| Q103 | P2 | Is CoLT5 relevant and correctly cited? | Close in spirit (light/heavy branches) | **Needs verification.** Not in folder | Read paper |
| Q104 | P2 | Is MoSA relevant and correctly cited? | Mixture of sparse attention | **Needs verification.** Web search only | Read paper |
| Q105 | P2 | Is the Switch Transformer citation correct? | Load-balancing loss | **Needs verification.** AI-recalled | Check arXiv:2101.03961 |
| Q106 | P2 | Is the Chinchilla 20-tokens-per-parameter guideline being used correctly? | Scale justification | **Needs verification.** AI-recalled | Check arXiv:2203.15556 |
| Q107 | P2 | Is RULER the right benchmark and citation? | Long-context evaluation | **Needs verification.** AI-recalled | Check arXiv:2404.06654 |
| Q108 | P2 | Are FlashAttention, SDPA, and FlexAttention citations/versions correct? | Implementation claims | **Needs verification.** General knowledge | Check docs/papers |

`[AI-SUGGESTION]` The reference verification table in `literature_review.md` is the starting point. Do not cite a paper from the compiled file without checking at least its title, authors, year, and identifier.

---

## 10. Reproducibility and engineering questions

| ID | Priority | Question | Why it matters | Current status | How to resolve |
|---|---|---|---|---|---|
| Q109 | P1 | Will the code be released? | Reproducibility and contribution | **Open.** Not decided | Supervisor; license |
| Q110 | P1 | Will the checkpoints be released? | Reproducibility | **Open.** Not decided | Supervisor; size |
| Q111 | P1 | What is the code license? | Legal | **Open.** Not chosen | Choose before release |
| Q112 | P1 | How are configs and logs stored? | Reproducibility | **AI-SUGGESTION.** YAML + JSONL | Implement |
| Q113 | P1 | How is the environment pinned? | Reproducibility | **AI-SUGGESTION.** requirements.txt + versions | Implement |
| Q114 | P1 | How is the data hash recorded? | Reproducibility | **AI-SUGGESTION.** SHA-256 | Implement |
| Q115 | P1 | How is checkpoint resume verified? | Lab reliability | **AI-SUGGESTION.** Kill/resume test | Implement |
| Q116 | P1 | How are failed runs recorded? | Honest reporting | **Open.** No template yet | Add to run log |
| Q117 | P2 | Is there a code-review or testing standard? | Quality | **Open.** Not discussed | Adopt a simple standard |
| Q118 | P2 | Is there a backup strategy for code and data? | Data loss | **Open.** Not decided | Git + external drive |
| Q119 | P2 | Is there a compute-usage log? | Thesis reporting | **Open.** Not started | Add to run log |
| Q120 | P2 | Is there an AI-assistance log? | Disclosure | **Open.** Not started | Keep a log |

---

## 11. Timeline and logistics questions

| ID | Priority | Question | Why it matters | Current status | How to resolve |
|---|---|---|---|---|---|
| Q121 | P0 | When does the 20-week timeline start? | Converts relative weeks to dates | **Open.** No start date | Supervisor/program |
| Q122 | P0 | When is the submission deadline? | Determines the schedule | **Open.** Not stated | Supervisor/program |
| Q123 | P0 | When exactly is the lab available? | The sprint depends on it | **Open.** Only “3–4 weeks” stated | Book dates |
| Q124 | P1 | Are there holidays, exams, or other commitments? | Affect the schedule | **Open.** Not discussed | Personal calendar |
| Q125 | P1 | Is there a backup lab or cloud option? | Mitigates access risk | **Open.** Not discussed | Ask |
| Q126 | P1 | Who else uses the lab PC? | Contention | **Open.** Not discussed | Ask |
| Q127 | P1 | Is there a lab administrator who can help? | Setup and permissions | **Open.** Not discussed | Ask |
| Q128 | P2 | Is there a thesis template or Overleaf project? | Formatting | **Open.** Not provided | Program handbook |
| Q129 | P2 | Is there a reference manager? | Citation consistency | **Open.** Not chosen | Zotero/Mendeley |
| Q130 | P2 | Is there a writing group or feedback schedule? | Writing quality | **Open.** Not discussed | Supervisor |

---

## 12. Assumptions register

`[AI-SUGGESTION]` These assumptions are being used for planning. **None is verified.** If an assumption is wrong, the impact column says what changes.

| ID | Assumption | Basis | Impact if wrong | Verification |
|---|---|---|---|---|
| A1 | Lab GPU is RTX 3060 12 GB | Researcher statement earlier | Run matrix, batch size, time estimates change | `nvidia-smi` |
| A2 | Lab RAM is 32 GB | Researcher statement earlier | Data loading and preprocessing may be slower | Check |
| A3 | Lab access is 6–7 h/day, 5 days/week, 3–4 weeks | Researcher statement | Sprint plan changes | Confirm dates |
| A4 | Home GPU is GTX 1660 6 GB | Researcher statement | Home pilots may be smaller or slower | `nvidia-smi` |
| A5 | Home RAM is 16 GB | Researcher statement | Data preprocessing may be limited | Check |
| A6 | No cloud GPU budget | Not discussed | If available, could relieve lab bottleneck | Ask |
| A7 | 63.6M parameters fits in 12 GB at 2,048 tokens | Estimate | If not, reduce batch or use checkpointing | Pilot |
| A8 | 0.5B tokens is enough to see differences | Estimate | Results may be null | Pilot/literature |
| A9 | FineWeb-Edu or C4 is available and licensed | General knowledge | Corpus choice changes | Check |
| A10 | GPT-2 tokenizer is acceptable | General knowledge | Tokenizer change invalidates data | Supervisor |
| A11 | RoPE is available or implementable | General knowledge | RQ4 may be uninterpretable | Code check |
| A12 | SDPA/FlexAttention is enough for the attention patterns | General knowledge | May need custom kernels, which are out of scope | Pilot |
| A13 | Hard routing can be implemented without custom kernels | Estimate | Wall-clock savings may not appear | Pilot |
| A14 | 2–4 seeds fit the budget | Estimate | Likely false; see contradiction | Throughput pilot |
| A15 | 2–4 ablations fit the budget | Estimate | Likely false; see contradiction | Throughput pilot |
| A16 | The thesis is allowed to be an empirical study | Assumption | Topic may need revision | Supervisor |
| A17 | LoGo is the closest prior work | Literature review | A newer paper may be closer | Fresh search |
| A18 | The 28-paper compilation is accurate | Secondary source | Citations may be wrong | Verify |
| A19 | The researcher can implement and debug the code | Beginner status | Timeline may be much longer | Pilot |
| A20 | The lab PC can run for 6–7 hours without interruption | Assumption | Checkpoint/resume is essential | Lab log |
| A21 | The university permits the chosen data and code licenses | Assumption | Release or use may be restricted | Check |
| A22 | AI assistance is permitted with disclosure | Assumption | Process may need revision | Check policy |
| A23 | The 20-week timeline is realistic | AI estimate | Deadline may be missed | Supervisor |
| A24 | The evaluation suite is feasible at 63M | Estimate | Benchmarks may be uninformative | Pilot |

---

## 13. Questions to ask the supervisor

`[AI-SUGGESTION]` A concise list for the first meeting. Do not ask all at once; prioritize.

**Topic and scope**

1. Is the topic approved: a learned per-token router between local and global attention?
2. Must the thesis contain a novel mechanism, or is a controlled empirical study acceptable?
3. Given LoGo (2026), is the “minimal two-branch controlled study + interpretability + budget control + length generalization” framing sufficient?
4. Is the 50–70M parameter, 0.5B-token, 2,048-context scale acceptable?
5. Are the five models (full, local, fixed hybrid, routed soft, routed hard) the right comparison?

**Data and evaluation**

6. Is FineWeb-Edu or C4 acceptable? Is there a preferred corpus?
7. Is the GPT-2 tokenizer acceptable?
8. Are WikiText-103, PG-19, Lambada, PIQA, HellaSwag, WinoGrande, ARC, and NIAH/RULER appropriate?
9. Is a null result acceptable if the router does not beat the baselines?

**Logistics**

10. What are the deadline, length, format, and citation style?
11. When is the lab available, and what are the access rules?
12. Is there cloud compute or funding?
13. What is the AI-assistance policy?
14. Is there an ethics or data-management requirement?
15. Can I show you a one-page protocol before I start coding?

---

## 14. Verification checklist

`[AI-SUGGESTION]` Copy this into the project tracker and check items off only when there is evidence.

### Before implementation

- [ ] Supervisor approves the topic.
- [ ] Supervisor approves the empirical-study framing (or a revised scope).
- [ ] Thesis level, deadline, length, format, and citation style confirmed.
- [ ] AI-use policy confirmed.
- [ ] Lab GPU, RAM, disk, and software confirmed.
- [ ] Lab schedule confirmed.
- [ ] Data license confirmed.
- [ ] `Related_Studies.docx` reviewed; provenance (AI-generated draft, not supervisor-supplied) recorded; references verified.
- [ ] LoGo paper read and its claims verified.
- [ ] MOGA collision resolved.
- [ ] Reference verification started.

### Before the lab sprint

- [ ] Corpus and tokenizer frozen.
- [ ] Data tokenized, hashed, and split.
- [ ] Positional encoding chosen.
- [ ] Training length chosen.
- [ ] Primary routing mode chosen.
- [ ] Balancing mechanism and target chosen.
- [ ] Window size chosen.
- [ ] Run matrix and seed count chosen.
- [ ] Compute-matching procedure chosen.
- [ ] Non-inferiority margin chosen.
- [ ] Evaluation suite chosen.
- [ ] Hard-routing implementation tested.
- [ ] Correctness tests pass.
- [ ] Tiny overfit passes.
- [ ] Checkpoint resume passes.
- [ ] Throughput and memory measured.
- [ ] Protocol frozen.

### Before submission

- [ ] All references verified.
- [ ] All numbers traced to scripts.
- [ ] All figures reproducible.
- [ ] Data and code licenses checked.
- [ ] AI assistance disclosed.
- [ ] Negative results reported honestly.
- [ ] Limitations section written.
- [ ] Supervisor approves the draft.
- [ ] Archive prepared.

---

## 15. What is not an open question

`[USER-PROVIDED]` The following are constraints, not questions:

- The researcher is a beginner and wants beginner-level explanations.
- The researcher wants no analogies and, initially, no math.
- The researcher wants one pillar at a time and waits for “proceed.”
- The researcher has a home GTX 1660 / 16 GB RAM PC and limited lab access.
- The researcher does not want implementation to start yet.
- The documentation must distinguish facts, supervisor instructions, literature, AI suggestions, and unresolved questions.
- References must be preserved and unverified references flagged.

`[ESTABLISHED]` The following are technical facts, not open questions:

- Full attention is quadratic in sequence length.
- Local attention is linear for a fixed window.
- Softmax converts scores into positive weights that sum to 1.
- Causal masking prevents attention to future tokens.
- Global attention includes the local window for a causal model.
- Soft routing computes both branches; hard routing can skip one.
- Perplexity is exp(cross-entropy loss).

If a statement is not in one of these two lists, treat it as open, assumed, or unverified until proven otherwise.

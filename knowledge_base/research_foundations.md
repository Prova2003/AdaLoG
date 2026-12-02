# Research Foundations — Technical Concepts and Theoretical Background

**Project:** Dynamic Local–Global Attention for Transformer Language Models
**Purpose:** A beginner-level but comprehensive explanation of every technical concept used in the thesis discussions. This document is written so that a researcher with no prior technical background, or an AI coding assistant with no context, can understand the vocabulary and theory before implementation.
**Supervisor instructions recorded:** **None.** No supervisor has approved the terminology, scope, or technical framing in this document.
**Status labels:** `[ESTABLISHED]`, `[USER-PROVIDED]`, `[LITERATURE]`, `[AI-SUGGESTION]`, `[UNRESOLVED]`, `[SUPERSEDED]`, `[CONTRADICTION]` — see `conversation_archive.md` for definitions.
**Important note:** The explanations in Part I are AI-generated simplifications of standard material. They are intended for orientation, not as a substitute for a textbook or for the original papers. Before writing these concepts into the thesis, verify them against standard sources and the cited papers.

**Document structure.** Part I reproduces the complete relevant source text verbatim from `conversation_archive.md`. Part II is the structured analysis. Part I is the historical record and is not rewritten; Part II may correct arithmetic, flag contradictions, and add structure, and every such intervention is labeled.

**Fidelity note.** Source headings were nested two Markdown levels deeper so that the document hierarchy stays readable. No wording, punctuation, ordering, or typo in the source text was changed. Code blocks and formulas are untouched.

---

## Part I — Complete source text

This part contains the full teaching sequence that produced the thesis plan: the teaching rules, the nine-pillar map, all five pillar lessons, the shared vocabulary, the switching mechanism rebuilt from zero, the beginner-level training treatment, and the early correction of the researcher's initial understanding. Nothing is condensed.

### Source inventory

| # | Session | Message | Role | Timestamp (UTC) | Source section | Characters |
|---|---|---|---|---|---|---:|
| I.1 | main thesis | 112 | ASSISTANT | 2026-11-11 14:42:07 UTC | Teaching rules: one pillar at a time | 343 |
| I.2 | main thesis | 112 | ASSISTANT | 2026-11-11 14:42:07 UTC | The map: nine pillars of the project | 1,159 |
| I.3 | main thesis | 112 | ASSISTANT | 2026-11-11 14:42:07 UTC | Pillar 1: How a language model works | 4,788 |
| I.4 | main thesis | 125 | ASSISTANT | 2026-11-13 13:52:36 UTC | Pillar 2: What attention is | 7,130 |
| I.5 | main thesis | 165 | ASSISTANT | 2026-11-21 15:02:58 UTC | Pillar 3: The cost problem | 5,122 |
| I.6 | main thesis | 178 | ASSISTANT | 2026-11-22 06:05:11 UTC | Pillar 4: Existing solutions and their limits | 4,518 |
| I.7 | main thesis | 202 | ASSISTANT | 2026-11-22 14:04:52 UTC | Pillar 5: The dynamic switch | 6,025 |
| I.8 | main thesis | 99 | ASSISTANT | 2026-11-08 16:54:29 UTC | Vocabulary used throughout the explanation | 2,852 |
| I.9 | main thesis | 99 | ASSISTANT | 2026-11-08 16:54:29 UTC | The switching mechanism, rebuilt from zero | 6,586 |
| I.10 | main thesis | 99 | ASSISTANT | 2026-11-08 16:54:29 UTC | Training the model: full beginner-level treatment | 9,167 |
| I.11 | main thesis | 87 | ASSISTANT | 2026-11-08 08:56:12 UTC | Early correction and refinement of the basic understanding | 2,801 |
| I.12 | main thesis | 99 | ASSISTANT | 2026-11-08 16:54:29 UTC | The real motivation: cost, not capability | 1,599 |
| I.13 | main thesis | 99 | ASSISTANT | 2026-11-08 16:54:29 UTC | The fixed solution and the meaning of fixed hybrid | 1,692 |
| I.14 | main thesis | 99 | ASSISTANT | 2026-11-08 16:54:29 UTC | Dynamic sparse attention, MoE, and token routing | 2,515 |

---

### I.1 — Teaching rules: one pillar at a time

*Source: main thesis session, message 112, assistant, 2026-11-11 14:42:07 UTC. Reproduced verbatim below.*

Understood. New rules for how I teach you from now on: one step at a time, plain language, no analogies, no math until much later. Below is first the complete map of your project's learning steps — so you always know where you are — and then the full explanation of **Step 1 only**. Nothing else will be explained until you say "proceed".

---

---

### I.2 — The map: nine pillars of the project

*Source: main thesis session, message 112, assistant, 2026-11-11 14:42:07 UTC. Reproduced verbatim below.*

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

---

### I.3 — Pillar 1: How a language model works

*Source: main thesis session, message 112, assistant, 2026-11-11 14:42:07 UTC. Reproduced verbatim below.*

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

### I.4 — Pillar 2: What attention is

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

### I.5 — Pillar 3: The cost problem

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

### I.6 — Pillar 4: Existing solutions and their limits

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

### I.7 — Pillar 5: The dynamic switch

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

### I.8 — Vocabulary used throughout the explanation

*Source: main thesis session, message 99, assistant, 2026-11-08 16:54:29 UTC. Reproduced verbatim below.*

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

---

### I.9 — The switching mechanism, rebuilt from zero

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

### I.10 — Training the model: full beginner-level treatment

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

### I.11 — Early correction and refinement of the basic understanding

*Source: main thesis session, message 87, assistant, 2026-11-08 08:56:12 UTC. Reproduced verbatim below.*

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

---

### I.12 — The real motivation: cost, not capability

*Source: main thesis session, message 99, assistant, 2026-11-08 16:54:29 UTC. Reproduced verbatim below.*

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

---

### I.13 — The fixed solution and the meaning of fixed hybrid

*Source: main thesis session, message 99, assistant, 2026-11-08 16:54:29 UTC. Reproduced verbatim below.*

#### 2. The "fixed solution" and the meaning of "fixed hybrid"

First, the relevant background. A few years ago, industry model designers noticed both facts above at once: full attention is expensive, but *some* tokens in *some* situations do need long-range information. Their deployed solution was:

**Build the model so that most blocks use local (sliding-window) attention, but a small number of blocks use full (global) attention.**

Concretely: if the stack has 18 blocks, the designers *decided in advance*: block 1 → local, block 2 → local, …, block 5 → local, block 6 → global, blocks 7–11 → local, block 12 → global, etc. Gemma 3 and gpt-oss use roughly a **5:1 pattern** — five local blocks for every one global block.

Now the meaning of **"fixed hybrid"**:

- **Hybrid** = the architecture mixes two attention types (local and global) in one model. 
- **Fixed** = which block does what is **hard-coded before training and never varies**. The same pattern is applied to every input text, every token, every situation. No network component decides anything about it.

Why this is your thesis's target for comparison rather than plain vanilla attention: fixed hybrids are *already much cheaper than full attention* while losing very little quality. So if you claimed, "my dynamic model is better than full attention," the correct reply in your defense would be, "but the fixed 5:1 hybrid already achieves that cheaply; what does yours add?" Your research question must therefore be the sharper one: **is a network that chooses local-vs-global per token better than a human-picked fixed ratio, at the same computational cost?** That is the question your experiments must answer.

---

---

### I.14 — Dynamic sparse attention, MoE, and token routing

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

## Part II — Structured analysis

## 1. What a language model is

`[ESTABLISHED]` A language model is a mathematical function that assigns probabilities to sequences of text. In modern practice, a language model is trained to perform one task: **predict the next token given all previous tokens**. If the model sees "The sky is", it produces a probability for every token in its vocabulary; the token "blue" receives a high probability, "purple" a lower one, and "banana" a very low one.

Text generation is repetition. The model predicts a token, adds it to the input, predicts the next token, adds it, and continues. A chatbot writing a paragraph performs this operation hundreds or thousands of times.

`[ESTABLISHED]` The model is not given grammar rules, a fact database, or hand-written logic. All linguistic behavior emerges from adjusting numerical parameters to reduce prediction errors on large amounts of text.

---

## 2. Tokens and vocabulary

`[ESTABLISHED]` A **token** is a small piece of text. Tokenization is not the same as splitting on spaces. A common scheme (byte-pair encoding, BPE) splits frequent words into single tokens and rare words into several pieces. For example, "unbelievable" might become "un", "believ", "able". A short word such as "the" is one token.

`[ESTABLISHED]` The **vocabulary** is the fixed list of all tokens the model knows. GPT-2 uses a vocabulary of 50,257 tokens. Each token has an integer ID. The model receives a sequence of IDs, not raw text.

`[ESTABLISHED]` The choice of tokenizer affects sequence length, vocabulary size, and the number of tokens needed to represent a document. The thesis discussions assumed the GPT-2 tokenizer for convenience. `[AI-SUGGESTION]` This choice is not final.

---

## 3. Parameters, layers, and the transformer block

`[ESTABLISHED]` A **parameter** is a trainable number inside the model. A model described as having 125 million parameters contains 125 million adjustable numbers. These numbers are organized into matrices (rectangular tables of numbers) and vectors (ordered lists of numbers).

`[ESTABLISHED]` A **layer** (or **block**) is one processing stage. A decoder-only transformer is a stack of nearly identical blocks. GPT-2 small has 12 blocks; larger models have 24, 32, 48, or more. Every token passes through block 1, then block 2, and so on.

`[ESTABLISHED]` Each block contains two main sub-steps:

1. **Attention:** tokens exchange information with other tokens.
2. **Feed-forward network (FFN):** each token's representation is transformed independently by a small neural network (usually two linear layers with a nonlinearity between them).

`[ESTABLISHED]` Residual connections add the input of each sub-step to its output, and layer normalization stabilizes the scale of activations. These details matter for implementation but are not the focus of the thesis.

`[ESTABLISHED]` A **hidden state** is the vector representing a token at a given point in the network. In GPT-2 small, each hidden state has 768 numbers. The **hidden size** (often written d or d_model) is the number of entries in these vectors.

`[ESTABLISHED]` **Positional information** tells the model where a token sits in the sequence. Two common schemes are learned absolute position embeddings (GPT-2) and rotary position embeddings (RoPE, used by Llama and many recent models). `[AI-SUGGESTION]` The thesis discussions proposed RoPE for better length generalization, but this was not tested or finalized.

---

## 4. The attention mechanism

### 4.1 Purpose

`[ESTABLISHED]` Attention is the step where a token gathers information from other tokens and adds it to its own representation. Without attention, each token would be processed in isolation and the model could not use context.

### 4.2 Query, key, value

`[ESTABLISHED]` For every token, the model computes three vectors from its hidden state using three learned weight matrices:

- **Query (q):** what this token is looking for.
- **Key (k):** what this token offers as a match target.
- **Value (v):** the information this token will hand over if selected.

A token that is gathering information uses its query. The tokens being gathered from contribute their keys and values.

### 4.3 The four-step gathering process

`[ESTABLISHED]` For one token (the asker):

1. **Compare:** compute a match score between the asker's query and every allowed token's key. The standard score is the dot product q · k, often divided by the square root of the head dimension for numerical stability.
2. **Convert to shares:** apply the softmax function to the scores. Softmax converts arbitrary real numbers into positive numbers that sum to 1. A high score receives a large share; a low score receives a small share.
3. **Collect:** multiply each allowed token's value vector by its share and sum the results.
4. **Merge:** add the collected vector to the asker's representation (through the attention output projection and residual connection).

### 4.4 Simultaneous computation and causal masking

`[ESTABLISHED]` Every token performs this gathering at the same time. In a decoder-only language model, a token may attend only to earlier tokens, never to later ones. This is enforced by **causal masking**: scores for future positions are set to negative infinity before softmax, so their shares become zero. The restriction is necessary because the model is trained to predict the next token and must not see the answer.

### 4.5 Heads

`[ESTABLISHED]` Real transformers run several attention operations in parallel per layer. Each parallel operation is called a **head**. GPT-2 small uses 12 heads per layer. Each head has its own learned query, key, and value projections, so different heads can learn different patterns (for example, one head may track nearby syntax, another may track topic words). The outputs of all heads are concatenated and projected back to the hidden size.

### 4.6 Reference formula

For reference only; the researcher requested that mathematics be skipped during the learning discussions. The standard scaled dot-product attention is:

```
Attention(Q, K, V) = softmax(Q Kᵀ / √d_k + mask) V
```

where Q, K, V are matrices of queries, keys, and values for a sequence, d_k is the key dimension, and mask sets disallowed positions to negative infinity. `[ESTABLISHED]`

---

## 5. Local attention, global attention, and cost

### 5.1 Global attention

`[ESTABLISHED]` In **global attention** (also called full attention), every token may compare with every earlier token. With n tokens, the number of query–key pairs is approximately n². Doubling the sequence length quadruples the attention computation. This is called quadratic complexity, written O(n²).

### 5.2 Local attention

`[ESTABLISHED]` In **local attention** (also called sliding-window attention), each token may compare only with tokens inside a fixed-size window of recent positions. If the window size is w, each token performs at most w comparisons, so the total work is approximately n·w. This is linear complexity in n for fixed w. A common window size in the literature is 512 tokens; some models use 128, 256, 1,024, or other values.

### 5.3 The trade-off

`[ESTABLISHED]` Global attention preserves the ability to use information from any earlier position, which matters for tasks such as resolving a pronoun whose referent appeared thousands of tokens earlier, tracking a topic across a long document, or retrieving a specific fact. The cost is quadratic computation. Local attention is cheap but cannot directly use information outside the window.

`[LITERATURE]` Analyses of trained transformers report that a large fraction of attention weights between distant tokens are very small, meaning much of the quadratic computation contributes little to the output. This claim appears in several efficient-attention papers and surveys. It should be verified in the specific source before being cited.

### 5.4 Concrete numbers

`[ESTABLISHED]` For a sequence of 10,000 tokens:

- Global attention: approximately 10,000 × 10,000 = 100 million query–key pairs per layer per head.
- Local attention with window 512: approximately 10,000 × 512 = 5.12 million pairs per layer per head.
- Ratio: approximately 19.5×.

With 12 layers and 12 heads, these numbers are multiplied by 144.

---

## 6. Fixed hybrid attention

`[ESTABLISHED]` A **fixed hybrid** mixes local and global attention across layers in a pattern chosen by human designers before training. For example, a model may use five local layers followed by one global layer, repeating through the stack. `[LITERATURE]` This pattern is used in production models such as Gemma 3 and gpt-oss, with reported ratios around 5:1 local-to-global. The exact ratios and layer placements vary by model and must be verified in the original technical reports.

`[ESTABLISHED]` The pattern is applied identically to every input and every token. It does not change during training or inference. The model learns the attention weights inside each layer, but it does not learn which layers are local and which are global.

`[AI-SUGGESTION]` The thesis treats a fixed 5:1 hybrid as the main industrial-style baseline.

---

## 7. Dynamic sparse attention and routing

### 7.1 Sparse attention

`[ESTABLISHED]` **Sparse attention** means each token attends to only a subset of the allowed tokens, rather than all of them. The subset is called the attention pattern, support, or allowed list.

### 7.2 Static versus dynamic sparsity

`[ESTABLISHED]` **Static sparsity:** the pattern is fixed in advance by a human or a fixed rule. Examples: sliding windows, strided patterns, fixed global tokens. **Dynamic sparsity:** the pattern is chosen at run time based on the input content, usually by a learned component. The thesis belongs to the dynamic category.

### 7.3 Routing

`[ESTABLISHED]` **Routing** means making a per-item decision about where information should go or where computation should be directed. In this thesis, routing means a per-token decision between two attention modes: local and global.

### 7.4 Query-side versus key-side routing

`[ESTABLISHED]` Attention has two sides. The **query side** is the token doing the looking. The **key side** is the set of tokens being looked at.

- **Query-side routing:** each query token decides how far it needs to look (local or global).
- **Key-side routing:** the model decides which keys or key blocks are worth reading (for example, top-k block selection).

`[LITERATURE]` MoBA and NSA route primarily on the key side: they select which past blocks or tokens to read. `[AI-SUGGESTION]` The thesis is query-side: each token chooses between a local window and full global attention.

### 7.5 Mixture-of-Experts lineage

`[ESTABLISHED]` **Mixture-of-Experts (MoE)** is an architecture in which several parallel feed-forward networks ("experts") exist, and a small **router** sends each token to one or more experts. The router reads the token's hidden state and produces a score for each expert; the top-scoring expert or experts process that token. The total parameter count grows with the number of experts, but the computation per token stays limited because each token uses only a few experts.

`[ESTABLISHED]` The transfer to this thesis is conceptual: instead of routing a token to different feed-forward experts, the router routes a token to different attention modes. The shared ingredients are: a small learned router, a per-token decision, and end-to-end training.

---

## 8. Router design and gating

### 8.1 The router

`[AI-SUGGESTION]` In the proposed design, each layer contains a small trainable matrix with 2 rows and d columns, where d is the hidden size (for example, 768). The router computes:

```
scores = W_router · h_t
```

where h_t is the token's hidden state vector and W_router is the 2×d matrix. The result is a vector of two numbers: one score for local attention and one for global attention.

### 8.2 Softmax and gates

`[ESTABLISHED]` The two scores are converted into **gates** using softmax:

```
gates = softmax(scores / τ)
```

where τ (tau) is a temperature. The gates are two positive numbers that sum to 1. A gate value of 0.8 for global means the token places 80% of its attention output weight on the global branch.

### 8.3 Temperature

`[ESTABLISHED]` Temperature controls how sharp the gate distribution is. Dividing by a small τ makes the larger score dominate, pushing the gates toward 0 and 1. Dividing by a large τ makes the gates closer to 0.5 and 0.5. Typical values discussed: τ = 1.0, 0.5, 0.1.

### 8.4 Soft routing

`[AI-SUGGESTION]` In **soft routing**, the model computes both branches and blends them:

```
output = gate_local · output_local + gate_global · output_global
```

This is fully differentiable, so standard training works without special gradient handling. The disadvantage is that both branches are computed, so no computation is saved.

### 8.5 Hard routing

`[AI-SUGGESTION]` In **hard routing**, the model computes only the selected branch:

```
branch = argmax(gates)
output = output of the selected branch
```

This saves computation, but `argmax` is not differentiable. The router's parameters would receive no gradient. Two standard remedies are used:

- **Straight-through estimator (STE):** use the hard choice in the forward pass, but pretend the gates were soft in the backward pass, so gradients flow to the router.
- **Gumbel-softmax:** add random noise from the Gumbel distribution to the scores before softmax, and anneal the temperature toward zero during training. Early training is soft and exploratory; late training approaches a hard choice while remaining approximately differentiable.

`[ESTABLISHED]` Both techniques are standard in the MoE and sparse-attention literature. `[UNRESOLVED]` Which one will work better at the thesis's small scale is unknown and must be tested.

---

## 9. Load-balancing loss

`[ESTABLISHED]` A router trained only on the language-model loss tends to **collapse**: all tokens choose the same branch. In this thesis, the likely collapse is toward global attention, because global attention can compute everything local attention computes plus more, so it is the easier path to lower prediction loss. If every token chooses global, the model becomes equivalent to a full-attention transformer and the routing contribution disappears.

`[AI-SUGGESTION]` The proposed countermeasure is an auxiliary **load-balancing loss** added to the main language-model loss:

```
L_total = L_language + λ · L_balance
```

A simple form of L_balance is the squared difference between the realized global fraction and a target fraction:

```
L_balance = (fraction_global − target_global)²
```

The weight λ controls how strongly balance is enforced. Typical values discussed: λ = 0.01, 0.05, 0.1. The target global fraction discussed: 10% (not finalized).

`[ESTABLISHED]` The canonical Switch Transformer formulation uses both the fraction of tokens routed to each branch and the mean gate probability for each branch. The simpler squared-deviation form is acceptable for a thesis if the concept is cited correctly. `[UNRESOLVED]` The exact loss form and target fraction are not finalized.

---

## 10. Training mechanics

### 10.1 The training objective

`[ESTABLISHED]` Language-model training uses **next-token prediction**. For each position in a text sequence, the model outputs a probability distribution over the vocabulary for the next token. The **cross-entropy loss** measures how much probability the model assigned to the correct token:

```
loss = − average over positions of log P(correct next token)
```

If the model assigns probability 0.9 to the correct token, the loss contribution is −log(0.9) ≈ 0.105. If it assigns 0.001, the contribution is −log(0.001) ≈ 6.9. Lower loss means better prediction.

### 10.2 Perplexity

`[ESTABLISHED]` **Perplexity** is defined as exp(loss). It is the standard language-modeling metric. Lower perplexity means the model is less uncertain about the next token. Perplexity is comparable only when the tokenizer and evaluation data are the same.

### 10.3 Gradient descent and backpropagation

`[ESTABLISHED]` Training repeats the following loop:

1. Take a batch of text sequences.
2. Run the forward pass through the model and compute the loss.
3. Run the backward pass (backpropagation) to compute the gradient of the loss with respect to every parameter. The gradient indicates whether increasing or decreasing each parameter would reduce the loss, and by how much.
4. Update every parameter a small step opposite to its gradient.

The basic update is `parameter ← parameter − learning_rate × gradient`. Modern training uses the **AdamW optimizer**, which maintains per-parameter estimates of the first and second moments of the gradients and adapts the step size. AdamW stores two extra numbers per parameter, which matters for memory.

### 10.4 Learning rate and schedule

`[ESTABLISHED]` The **learning rate** controls the size of each parameter update. Too large and training becomes unstable; too small and training is slow. A standard schedule for transformer language models is **cosine decay with warmup**: start at a small learning rate, increase linearly to a peak over the first 1,000–2,000 steps, then decrease smoothly following a cosine curve to about 10% of the peak by the final step. `[AI-SUGGESTION]` The thesis plan uses a peak learning rate of 3×10⁻⁴.

### 10.5 Batches, steps, and gradient accumulation

`[ESTABLISHED]` A **batch** is the set of sequences processed together in one forward/backward pass. A **step** is one parameter update. The number of tokens per step equals batch size × sequence length.

`[ESTABLISHED]` **Gradient accumulation** computes gradients over several small micro-batches before applying one update. This allows a larger effective batch size when GPU memory is limited. For example, micro-batch 4 with accumulation 8 gives an effective batch of 32 sequences.

### 10.6 Epochs versus tokens

`[ESTABLISHED]` In language-model pretraining, training is usually measured in **tokens seen**, not epochs. An epoch is one full pass over a dataset. Because pretraining corpora are enormous, models rarely complete even one epoch; the researcher chooses a token budget instead.

### 10.7 Seeds and reproducibility

`[ESTABLISHED]` A **random seed** initializes random number generators. Different seeds produce different parameter initializations and data orders, so results vary slightly between runs. Reporting results from multiple seeds and their variance is standard practice. `[AI-SUGGESTION]` The thesis plan includes two to three seeds for the primary comparison.

---

## 11. Mixed precision and memory

`[ESTABLISHED]` **Precision** refers to the number of bits used to store numbers. Float32 (fp32) uses 32 bits and is the default for stability. Float16 (fp16) and bfloat16 (bf16) use 16 bits, halving memory and often increasing throughput on GPUs with tensor cores.

`[ESTABLISHED]` **bfloat16** has a wider exponent range than fp16 and is generally more stable for training. It is supported on Ampere-generation GPUs and newer (for example, RTX 3060, A100, H100). The GTX 1660 is Turing-generation and does not support bfloat16.

`[ESTABLISHED]` **Mixed precision** training keeps some values in fp32 (for example, the optimizer's master copy of the weights) and uses 16-bit values for the forward and backward computations. PyTorch provides automatic mixed precision utilities.

`[ESTABLISHED]` **VRAM** is the memory physically attached to the graphics card. Model parameters, gradients, optimizer states, and activations must fit in VRAM during training. **RAM** is the computer's main memory; it is larger and slower and is used for data storage and preprocessing.

`[ESTABLISHED]` A rough training memory estimate is 16–20 bytes per parameter for mixed-precision AdamW training: 2 bytes for the bf16 weights, 4 bytes for the fp32 master copy, 8 bytes for the two AdamW moments, and 2–4 bytes for gradients. A 124M-parameter model therefore requires roughly 2.0–2.5 GB just to hold the model and optimizer state; activations add more.

`[ESTABLISHED]` **Gradient checkpointing** (also called activation recomputation) reduces activation memory by recomputing some intermediate values during the backward pass instead of storing them. It trades additional computation for lower memory.

---

## 12. Efficient attention implementations

`[ESTABLISHED]` **FlashAttention** is an optimized attention algorithm that reduces memory traffic by computing attention in tiles and never materializing the full n×n attention matrix. It is implemented in custom GPU kernels and is available through libraries.

`[ESTABLISHED]` PyTorch provides `torch.nn.functional.scaled_dot_product_attention` (SDPA), which dispatches to optimized backends including a FlashAttention-style kernel on supported hardware (Ampere and newer). On the RTX 3060, SDPA provides efficient attention without custom kernel development. On the GTX 1660 (Turing), SDPA uses a memory-efficient backend rather than the FlashAttention kernel.

`[ESTABLISHED]` **FlexAttention** is a PyTorch API that allows a researcher to declare custom attention masks and score modifications, and compiles them into an optimized kernel. It is useful for local windows, global tokens, and per-token patterns. `[AI-SUGGESTION]` The thesis plan proposes using plain PyTorch first for correctness and FlexAttention later for speed.

`[ESTABLISHED]` Writing custom Triton or CUDA kernels is a specialist task. The thesis plan explicitly avoids custom kernels, accepting a smaller wall-clock speedup in exchange for reproducibility.

---

## 13. Evaluation metrics

### 13.1 Language-modeling quality

`[ESTABLISHED]` **Validation loss** is the cross-entropy loss on held-out text. **Perplexity** is exp(validation loss). Lower is better. Both must be computed with the same tokenizer and the same evaluation data when comparing models.

### 13.2 Zero-shot benchmarks

`[ESTABLISHED]` **Zero-shot evaluation** tests a pretrained model on a task without task-specific fine-tuning. Standard small-model benchmarks include:

- **Lambada:** predict the final word of a passage; requires using the preceding context.
- **PIQA:** physical commonsense reasoning.
- **HellaSwag:** sentence-completion commonsense.
- **WinoGrande:** coreference and commonsense reasoning.
- **ARC-Easy / ARC-Challenge:** science question answering.

`[LITERATURE]` LoGo used this suite for scaling comparisons. The exact evaluation protocol (prompt format, number of shots, scoring method) must match across models.

### 13.3 Long-context evaluation

`[ESTABLISHED]` **Needle-in-a-haystack (NIAH)** places a specific fact at a random position in a long text and asks the model to retrieve it. **RULER** extends this idea with multiple needles, variable tracking, and other synthetic long-context tasks at controlled lengths. These benchmarks test whether a model can actually use information from far back in the context.

`[LITERATURE]` RULER is used by LoGo, NSA, MoBA, TCA, and CCA. It is the standard long-context benchmark in this literature.

### 13.4 Efficiency metrics

`[ESTABLISHED]` **FLOPs** (floating-point operations) measure theoretical computation. **Wall-clock time** measures actual elapsed time. **Throughput** measures tokens processed per second. **Peak memory** measures the maximum VRAM used. A complete efficiency report includes all four, because theoretical FLOP savings do not always translate into wall-clock savings.

---

## 14. Interpretability of routing

`[AI-SUGGESTION]` The thesis proposes to analyze which tokens the router sends to global attention. The method is to record the gate values for every token in a held-out corpus and compute statistics by category.

`[ESTABLISHED]` Linguistic categories relevant to long-range context include:

- **Rare words:** low-frequency words such as names, technical terms, and foreign words. Their meaning often depends on earlier context.
- **Paragraph-initial tokens:** the first tokens after a paragraph break. The immediately preceding text belongs to the previous topic, so global context may be more useful than local context.
- **Coreference anchors:** pronouns and other expressions that refer back to an entity introduced earlier (for example, "he", "she", "it", "they", "this"). Resolving them may require long-range information.
- **Named entities:** names of people, organizations, and places.
- **Function words:** frequent grammatical words such as "the", "of", "and", which are usually predictable from local context.

`[AI-SUGGESTION]` The analysis will compare average gate values across these categories. A positive result is that categories differ meaningfully; a null result is also a valid finding if documented.

---

## 15. Length generalization

`[ESTABLISHED]` **Length generalization** is the ability of a model trained on sequences of length L to maintain quality on longer sequences. It is not automatic. Positional encodings, attention patterns, and training data all affect it.

`[AI-SUGGESTION]` The thesis proposes to train at 2,048 tokens and evaluate at 2,048, 4,096, and 8,192 tokens without additional length-extension training. It will measure perplexity degradation and whether routing decisions remain sensible at longer lengths.

`[UNRESOLVED]` Whether a content-based router actually generalizes better than a fixed pattern is an open empirical question. The thesis tests it; it does not assume the answer.

---

## 16. Compute-adaptive inference

`[AI-SUGGESTION]` After training, the router's gate scores can be used to rank tokens by their preference for global attention. At inference, the model can allow only the top p% of tokens to use global attention and force the rest to local attention. Varying p from 0% to 100% produces a quality-versus-computation curve for one fixed set of trained weights.

`[ESTABLISHED]` A fixed hybrid cannot do this: its local/global pattern is locked at training time. A routed model can, in principle, be reconfigured after training. `[UNRESOLVED]` Whether the quality remains acceptable at low p is unknown and must be measured.

---

## 17. Hardware concepts

`[ESTABLISHED]` A **GPU** (graphics processing unit) is a processor with many small compute units designed for parallel arithmetic on large arrays of numbers. Neural-network training is dominated by matrix multiplication, which maps well to GPUs.

`[ESTABLISHED]` **Tensor cores** are specialized GPU units for matrix multiplication in reduced precision. They accelerate fp16 and bf16 training. The RTX 3060 has tensor cores; the GTX 1660 does not.

`[ESTABLISHED]` **CUDA** is NVIDIA's programming platform for GPU computation. PyTorch uses CUDA to run on NVIDIA GPUs. The installed CUDA toolkit version must be compatible with the PyTorch build.

`[ESTABLISHED]` **VRAM** is the GPU's dedicated memory. The RTX 3060 has 12 GB; the GTX 1660 has 6 GB (standard model). **System RAM** is the motherboard memory. The home PC has 16 GB; the lab PC is assumed to have 32 GB, but this was stated by the researcher earlier and has not been re-verified.

---

## 18. Reference formulas and complexity summary

This section is included for the coding assistant. The researcher requested that mathematics be skipped during the learning discussions, so these formulas are not required for the researcher's current understanding.

| Concept | Formula / complexity |
|---|---|
| Scaled dot-product attention | softmax(QKᵀ / √d_k + mask) V |
| Global attention complexity | O(n² · d) per layer per head |
| Local attention complexity | O(n · w · d) per layer per head |
| Router scores | s = W_r · h_t, W_r ∈ R^(2×d) |
| Router gates | g = softmax(s / τ) |
| Soft routing output | g_local · o_local + g_global · o_global |
| Hard routing output | o_branch where branch = argmax(g) |
| Load-balancing loss (simple) | (fraction_global − target)² |
| Total loss | L_language + λ · L_balance |
| Perplexity | exp(cross-entropy loss) |
| Approximate training memory | 16–20 bytes per parameter (mixed precision, AdamW) |

---

## 19. Glossary

| Term | Definition |
|---|---|
| Attention | Mechanism where tokens gather information from other tokens. |
| Attention pattern / support | The set of tokens a given token is allowed to attend to. |
| Autoregressive | Generating one token at a time, each conditioned on previous tokens. |
| bf16 / fp16 / fp32 | 16-bit and 32-bit floating-point number formats. |
| Batch | A group of sequences processed together in one step. |
| Causal mask | Restriction preventing a token from attending to future tokens. |
| Checkpoint | A saved copy of model and optimizer state for resuming training. |
| Context length | Maximum number of tokens the model processes at once. |
| Cross-entropy loss | Training objective measuring predicted probability of the correct next token. |
| Causal language model | A model that predicts the next token using only previous tokens. |
| Decoder-only transformer | A transformer stack without a separate encoder; used by GPT-style models. |
| Feed-forward network (FFN) | Per-token neural network inside each transformer block. |
| Fixed hybrid | Local/global pattern chosen by humans before training. |
| FLOPs | Floating-point operations; a measure of computation. |
| Gate | A value between 0 and 1 controlling how much of a branch's output is used. |
| Global attention | Every token may attend to every earlier token. |
| Gradient | Derivative of the loss with respect to a parameter; indicates update direction. |
| Gradient accumulation | Summing gradients over micro-batches before one update. |
| Gradient checkpointing | Recomputing activations to save memory. |
| Head | One parallel attention operation inside a layer. |
| Hidden state | The vector representing a token inside the model. |
| Hidden size (d) | Number of entries in a hidden-state vector. |
| Key | The "label" vector a token offers for matching. |
| Layer | One transformer block. |
| Learning rate | Step size for parameter updates. |
| Load balancing | Auxiliary pressure keeping router usage across branches near a target. |
| Local attention | Each token may attend only to a fixed window of nearby tokens. |
| Loss | A number measuring prediction error; training minimizes it. |
| Micro-batch | The subset of a batch processed in one forward/backward pass when using gradient accumulation. |
| Mixed precision | Using 16-bit and 32-bit formats together during training. |
| Mixture-of-Experts (MoE) | Architecture with multiple feed-forward experts and a router. |
| Parameter | A trainable number in the model. |
| Perplexity | exp(loss); standard language-modeling quality metric. |
| Precision | Number of bits used to store a number. |
| Query | The "asking" vector of a token. |
| Router | Small learned component that makes per-token routing decisions. |
| Seed | Random-number initialization controlling reproducibility. |
| Softmax | Function converting scores into positive shares summing to 1. |
| Sparse attention | Attention restricted to a subset of tokens. |
| Straight-through estimator (STE) | Gradient trick for training through discrete choices. |
| Temperature (τ) | Divisor before softmax controlling sharpness. |
| Token | A small piece of text; the model's basic input unit. |
| Transformer | The neural-network architecture based on stacked attention and feed-forward blocks. |
| Value | The "content" vector a token hands over when selected. |
| VRAM | GPU memory. |

---

## 20. What is established versus what is proposed

To prevent confusion:

- **Established:** the definitions of tokens, parameters, layers, attention, query/key/value, softmax, causal masking, local/global attention, quadratic versus linear complexity, fixed hybrids, MoE, gradient descent, AdamW, learning-rate schedules, mixed precision, FlashAttention/SDPA, perplexity, FLOPs, VRAM.
- **Literature claims requiring verification:** the exact local/global ratios in Gemma 3 and gpt-oss; the claim that most attention weights are near zero; all specific numbers from the 28 papers.
- **AI suggestions, not approved:** the thesis framing, the two-branch router design, the 2×d router matrix, the load-balancing loss form, the 50–70M parameter scale, the 0.5B-token budget, the 512-token window, the 2,048 context length, the dataset choices, the evaluation suite, the timeline, and the novelty claims.
- **Unresolved:** everything listed in `open_questions.md`.

An AI coding assistant must not treat the AI suggestions as requirements. It should check `decision_log.md` for status and `open_questions.md` for missing approvals.

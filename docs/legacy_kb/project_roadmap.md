# Project Roadmap — Phases, Schedule, Milestones, and Risks

**Project:** Dynamic Local–Global Attention for Transformer Language Models
**Document status:** Planning only. No implementation has started.
**Basis:** `conversation_archive.md`, `methodology.md`, `experimental_design.md`.
**Supervisor instructions recorded:** **None.** No deadline, thesis level, format, or approval has been confirmed.
**Purpose:** Turn the research plan into a realistic sequence of phases, with explicit gates, deliverables, and risks. The dates below are **relative** (Week 1, Week 2, …) because the actual start date and submission deadline are unknown.

**Document structure.** Part I reproduces the complete relevant source text verbatim from `conversation_archive.md`. Part II is the structured analysis. Part I is the historical record and is not rewritten; Part II may correct arithmetic, flag contradictions, and add structure, and every such intervention is labeled.

**Fidelity note.** Source headings were nested two Markdown levels deeper so that the document hierarchy stays readable. No wording, punctuation, ordering, or typo in the source text was changed. Code blocks and formulas are untouched.

---

## Part I — Complete source text

This part contains the full source of the schedule and risk analysis: the semester-sized roadmap and risk ranking, the thesis structure and timeline, the risks and mitigations, the first actions, and the hardware reality and implementation plan. Nothing is condensed.

### Source inventory

| # | Session | Message | Role | Timestamp (UTC) | Source section | Characters |
|---|---|---|---|---|---|---:|
| I.1 | main thesis | 87 | ASSISTANT | 2026-11-08 08:56:12 UTC | Step-by-step semester-sized roadmap | 1,116 |
| I.2 | main thesis | 87 | ASSISTANT | 2026-11-08 08:56:12 UTC | Risks ranked by likelihood of harm | 1,196 |
| I.3 | main thesis | 264 | ASSISTANT | 2026-11-23 05:31:47 UTC | Project plan Part 6: Thesis structure and timeline | 1,893 |
| I.4 | main thesis | 264 | ASSISTANT | 2026-11-23 05:31:47 UTC | Project plan Part 7: Risks and mitigations | 1,159 |
| I.5 | main thesis | 264 | ASSISTANT | 2026-11-23 05:31:47 UTC | Project plan Part 8: What to do first | 1,102 |
| I.6 | main thesis | 334 | ASSISTANT | 2026-11-23 06:28:14 UTC | Hardware reality and implementation plan | 17,348 |

---

### I.1 — Step-by-step semester-sized roadmap

*Source: main thesis session, message 87, assistant, 2026-11-08 08:56:12 UTC. Reproduced verbatim below.*

#### 7. Step-by-step roadmap (semester-sized)

1. **Weeks 1–3:** Read 8 papers in this order: Longformer → Routing Transformer → CoLT5 → MoE/Switch → MoBA → NSA → MoSA → MoGA. Keep tables comparing them along: granularity / routing function / soft vs hard / branch types / training signal. Your proposal's related-work chapter is this table.
2. **Weeks 3–5:** Stand up a working nanoGPT (or Karpathy's nanoGPT directly) + your own plain attention; verify perplexity sanity; implement sliding-window attention yourself once so you understand it.
3. **Weeks 5–8:** Add the router (Option A), train 50–70M on 2–5B tokens; reproduce the three baselines; first result comparing routed vs fixed 5:1.
4. **Weeks 8–11:** Hard routing (STE + load balancing), FlexAttention for speed, 125M full run; ablations (granularity: per-layer vs per-token; λ; temperature; window size).
5. **Weeks 11–14:** Evaluation suite + router interpretability analysis.
6. **Final weeks:** write. Chapters: Intro/Motivation → Related Work → Method → Experiments → Analysis → Limitations/Future Work. Your limitations honestly state the scale.

---

---

### I.2 — Risks ranked by likelihood of harm

*Source: main thesis session, message 87, assistant, 2026-11-08 08:56:12 UTC. Reproduced verbatim below.*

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

### I.3 — Project plan Part 6: Thesis structure and timeline

*Source: main thesis session, message 264, assistant, 2026-11-23 05:31:47 UTC. Reproduced verbatim below.*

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

---

### I.4 — Project plan Part 7: Risks and mitigations

*Source: main thesis session, message 264, assistant, 2026-11-23 05:31:47 UTC. Reproduced verbatim below.*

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

---

### I.5 — Project plan Part 8: What to do first

*Source: main thesis session, message 264, assistant, 2026-11-23 05:31:47 UTC. Reproduced verbatim below.*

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

### I.6 — Hardware reality and implementation plan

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

## Part II — Structured analysis

## 1. Scope and source basis

**Scope.** This document converts the research plan into a phased schedule with gates, deliverables, and a risk register. All dates are relative (Week 1, Week 2, …) because the start date and submission deadline are unknown.

**Source basis.** Part I reproduces the complete relevant source text: the semester-sized roadmap and risk list (message 87), the thesis structure, timeline, risks, and first actions (message 264, Parts 6–8), and the hardware reality and implementation plan (message 334, Part 2). Part II is the structured schedule derived from that text.

**Status.** No supervisor has confirmed a deadline, thesis level, format, or approval. The schedule is a planning proposal, not a commitment.

**Fidelity rule.** Part I is verbatim. Part II may resolve arithmetic conflicts between the source messages, and it does so explicitly; it may not silently change a source statement.

## 2. Planning assumptions

`[USER-PROVIDED]`

- Home PC: GTX 1660, 16 GB RAM. Exact VRAM assumed 6 GB, not verified.
- Lab PC: RTX 3060, 12 GB VRAM, 32 GB RAM (stated earlier, not re-verified).
- Lab access: about 6–7 hours per day, 5 days per week, for 3–4 weeks.
- Total lab budget: roughly 90–140 GPU hours.
- The researcher is a beginner and is learning the material while planning.

`[AI-SUGGESTION]`

- Overall thesis timeline: about 20 weeks, including writing and revision.
- Lab sprint: weeks 7–10 of the 20-week plan, or whenever lab access is available.
- Buffer: 20% of the total time.
- No cloud GPU budget is assumed.
- No custom CUDA/Triton kernel development is assumed.

`[UNRESOLVED]`

- Thesis level (undergraduate, master's, doctoral).
- Submission deadline.
- Required thesis length and format.
- Whether the university requires a novel mechanism.
- Whether the lab PC is available on the assumed schedule.
- Whether the lab has internet access and installation permissions.
- Whether the researcher can access the lab PC remotely or leave jobs running overnight.

These are P0 questions in `open_questions.md`. The roadmap cannot be converted into calendar dates until they are answered.

---

## 3. Phase overview

| Phase | Name | Duration | Location | Main output | Exit gate |
|---|---|---|---:|---|---|
| **0** | Approval and verification | 1–2 weeks | Home / supervisor | Approved scope, verified references, confirmed hardware | Supervisor approves topic and empirical-study framing |
| **1** | Environment and data | 1–2 weeks | Home | Reproducible environment, tokenized corpus, data loader | Data hash, splits, and loader tests pass |
| **2** | Baseline implementation | 2 weeks | Home | Full, local, fixed-hybrid models; attention tests | Correctness tests and tiny overfit pass |
| **3** | Router implementation and pilot | 2–3 weeks | Home | Soft/hard router, balancing loss, pilot results | Router learns non-degenerate routing on a small run |
| **4** | Protocol freeze and lab preparation | 1 week | Home | Frozen configs, run matrix, resume test, transfer plan | All pre-lab checks pass |
| **5** | Lab training sprint | 3–4 weeks | Lab | Five main runs, extra seeds, ablations | At least four main runs complete |
| **6** | Evaluation and analysis | 3–4 weeks | Home | Perplexity, downstream, NIAH, routing, budget, length results | All primary analyses complete |
| **7** | Writing and figures | 4–6 weeks | Home | Thesis draft, figures, tables, related work | Supervisor approves a full draft |
| **8** | Revision and submission | 2–3 weeks | Home | Final thesis, code archive, viva preparation | Submission and reproducibility package |

`[AI-SUGGESTION]` Phases 1–4 overlap with the literature review and thesis writing. They are not strictly sequential. Phase 5 is the critical path; everything before it should be finished or nearly finished before lab time starts.

---

## 4. Detailed phase plans

### Phase 0 — Approval and verification (Weeks 1–2)

**Objective.** Confirm that the thesis is allowed, that the scope is acceptable, and that the literature claims are accurate before any code is written.

**Tasks.**

1. **Supervisor meeting.** Present:
   - the one-paragraph problem statement;
   - the four research questions;
   - the five-model comparison;
   - the LoGo positioning and the honest novelty statement;
   - the 50–70M / 0.5B-token scale and its limitations;
   - the lab budget and the fallback plan.
2. **Ask the supervisor explicitly:**
   - Is the topic approved?
   - Must the thesis contain a novel mechanism, or is a controlled empirical study acceptable?
   - Is the scale acceptable for the thesis level?
   - Are the datasets and evaluation suite acceptable?
   - What are the deadline, length, format, and citation style?
   - What is the policy on AI-assisted writing and code?
3. **Verify the literature.** At minimum:
   - confirm that LoGo (arXiv:2608.29539) exists and is accessible;
   - read the LoGo paper and check the claims attributed to it;
   - verify the arXiv IDs and DOIs flagged “needs verification” in `literature_review.md`;
   - resolve the MOGA name collision;
   - check for newer work that may subsume the thesis.
4. **Verify the hardware.** Confirm:
   - the lab GPU model and VRAM;
   - the lab RAM and disk;
   - the lab software and internet access;
   - the lab schedule and access rules;
   - whether jobs can run overnight or remotely.
5. **Verify the data license.** Confirm that the chosen corpus can be used and that derived data can be stored.
6. **Review `Related_Studies.docx`.** The file is an AI-generated draft dated 2026-11-13 (reported as ~3,900 words and 27 references), not a supervisor-supplied requirement. Check its references against the PDFs, correct its LoGo characterization if needed, and obtain supervisor review. Do not treat its contents as approved.

**Deliverables.**

- A one-page approved scope statement.
- A list of supervisor answers.
- A verified reference table with corrections.
- A confirmed hardware sheet.
- A data-license note.

**Exit gate.** Do not start implementation until the supervisor has approved the topic and the empirical-study framing, or has given a clear instruction to proceed conditionally. If the supervisor requires a novel mechanism, the project must be revised before coding.

---

### Phase 1 — Environment and data (Weeks 1–3)

**Objective.** Build a reproducible environment and a tokenized dataset that all models will share.

**Tasks.**

1. **Set up the repository.**
   - Create a git repository with `README.md`, `requirements.txt`, `configs/`, `src/`, `scripts/`, `tests/`, `analysis/`.
   - Add a `.gitignore` for data, checkpoints, and logs.
   - Choose a license for the code (if it will be released).
2. **Set up the environment.**
   - Python 3.10/3.11, PyTorch 2.x, CUDA.
   - Pin versions; save `pip freeze`.
   - Verify GPU availability with a small tensor operation.
3. **Download and inspect the corpus.**
   - Record the dataset name, version, and hash.
   - Inspect a sample of documents.
   - Check for encoding issues, boilerplate, and duplicates.
4. **Preprocess and tokenize.**
   - Split documents into train/validation/test before tokenization.
   - Tokenize with the chosen tokenizer.
   - Append end-of-text separators.
   - Pack into 2,048-token windows.
   - Save as uint16 arrays.
   - Compute and record the hash.
5. **Build the data loader.**
   - Deterministic shuffling with a seed.
   - Save the sampler state.
   - Support resume from a given position.
   - Test with a small subset.
6. **Write the data card.**
   - Source, license, size, splits, tokenizer, preprocessing, known issues.

**Deliverables.**

- Reproducible environment.
- Tokenized train/validation/test arrays.
- Data loader with resume support.
- Data card.
- A decoded sample that matches the original text.

**Exit gate.** A fresh environment can reproduce the tokenized data from the raw download, and the data loader produces the same batch order for the same seed.

---

### Phase 2 — Baseline implementation (Weeks 2–5)

**Objective.** Implement and test the full, local, and fixed-hybrid models before adding the router.

**Tasks.**

1. **Implement the transformer backbone.**
   - Token embedding, positional encoding, 12 blocks, final norm, output projection.
   - Pre-layer-norm, GELU feed-forward, residual connections.
   - Causal mask.
2. **Implement the three attention patterns.**
   - Full causal attention.
   - Local sliding-window attention with window 512.
   - Fixed hybrid: global in layers 6 and 12, local elsewhere.
3. **Use PyTorch SDPA.**
   - Start with a dense mask for correctness.
   - Later, test FlexAttention or a block-sparse path for speed.
   - Do not write custom CUDA/Triton kernels for the main implementation.
4. **Write correctness tests.**
   - For \(t < 512\), local attention output equals full attention output (within numerical tolerance).
   - For \(t \ge 512\), local attention does not attend beyond the window.
   - No attention to future tokens in any model.
   - Fixed hybrid uses the intended pattern in each layer.
   - Output shapes and parameter counts match the config.
5. **Overfit a tiny batch.**
   - Take 2–4 sequences.
   - Train for a few hundred steps.
   - The loss should approach zero. If it does not, there is a bug.
6. **Benchmark.**
   - Measure tokens per second and memory at 512, 1,024, and 2,048 tokens on the home GPU.
   - Measure the same on the lab GPU when access is available.
7. **Implement checkpointing and resume.**
   - Save and restore model, optimizer, scheduler, RNG, and sampler.
   - Test a 100-step run with a kill/resume at step 50.

**Deliverables.**

- Working full, local, and fixed-hybrid models.
- Test suite with passing attention and causality tests.
- Tiny-overfit result.
- Throughput and memory measurements.
- Resume test.

**Exit gate.** All correctness tests pass, the tiny overfit succeeds, and the resume test produces a continuous loss curve. Do not add the router until this gate is cleared.

---

### Phase 3 — Router implementation and pilot (Weeks 4–6)

**Objective.** Add the router, the balancing loss, and the soft/hard routing paths; run a small pilot to check that routing is learnable and stable.

**Tasks.**

1. **Implement the router.**
   - Linear 2×512 layer on the pre-attention hidden state.
   - Softmax with temperature.
   - Zero initialization.
   - Per-layer, shared across heads (main configuration).
2. **Implement soft routing.**
   - Compute both branches.
   - Blend with gates.
   - Verify gradients reach the router.
3. **Implement hard routing.**
   - Argmax branch.
   - Straight-through estimator.
   - Optional Gumbel-softmax with temperature annealing.
   - Verify the forward computation actually uses only the selected branch.
4. **Implement the balancing loss.**
   - Squared deviation from the target global fraction.
   - Count only tokens with \(t \ge 512\).
   - Log per-layer global fractions.
5. **Add routing diagnostics.**
   - Gate mean, standard deviation, entropy.
   - Global fraction per layer.
   - Collapse flags.
6. **Run a small pilot at home.**
   - Use a smaller model (for example 10–20M parameters) or a shorter context (512–1,024) to fit the GTX 1660.
   - Train for 20–50M tokens.
   - Check that the router does not collapse and that the loss is plausible.
   - Compare soft vs hard stability.
7. **Run a short 63M pilot on the lab GPU if possible.**
   - 20–50M tokens, 2,048 context.
   - Measure throughput and memory.
   - This is the most important input to the run-matrix decision.

**Deliverables.**

- Router implementation with tests.
- Soft and hard routing results from a small pilot.
- Balancing-loss behavior.
- Throughput and memory measurements at the target scale.
- A recommendation for the primary routing mode, balancing mechanism, and run matrix.

**Exit gate.** The router produces non-degenerate routing on the pilot, gradients are nonzero, and the measured throughput is enough to fit at least the four must-have main runs in the lab budget. If not, revise the scale or the run matrix before Phase 4.

---

### Phase 4 — Protocol freeze and lab preparation (Week 6)

**Objective.** Freeze the experimental protocol and prepare everything needed for the lab sprint so that lab time is used only for training.

**Tasks.**

1. **Freeze the configs.**
   - One config per run.
   - Exact model, data, optimizer, seed, and evaluation settings.
   - No changes during the lab sprint without a documented reason.
2. **Freeze the run matrix.**
   - Must-have, should-have, and nice-to-have runs.
   - Estimated hours under slow/base/fast throughput.
   - Cut order if time is short.
3. **Freeze the analysis plan.**
   - Primary contrasts.
   - Non-inferiority margin.
   - Category definitions.
   - Budget sweep values.
   - Length-generalization protocol.
4. **Prepare the lab package.**
   - Code commit.
   - Environment lock file.
   - Tokenized data and hash.
   - Configs.
   - Checkpoint/resume scripts.
   - A README with exact commands.
5. **Dry run the full pipeline.**
   - Start a run, checkpoint, kill, resume, evaluate.
   - Verify the logs and checkpoint metadata.
6. **Prepare the transfer plan.**
   - External drive or cloud storage.
   - Checksums.
   - A schedule for moving checkpoints home.
7. **Prepare a lab log.**
   - Date, time, run ID, start/end, GPU, throughput, issues, interventions.

**Deliverables.**

- Frozen protocol document.
- Frozen configs and run matrix.
- Lab package.
- Dry-run report.
- Transfer plan.

**Exit gate.** A complete run can be started from a clean checkout, checkpointed, resumed, and evaluated without manual intervention. If this fails, fix it before the lab sprint.

---

### Phase 5 — Lab training sprint (Weeks 7–10)

**Objective.** Run the main training runs and as many seeds/ablations as the budget allows.

**Assumptions.** 6–7 hours per day, 5 days per week, 4 weeks. Each 0.5B-token run takes about 11 hours at 5 TFLOPS effective throughput, so each run spans roughly two lab days with checkpoint/resume. The schedule below is a template, not a promise.

#### Week 1 — Setup and the first two runs

| Day | Morning | Afternoon | Notes |
|---|---|---|---|
| Mon | Verify GPU, environment, data, and code; run 100-step sanity check | Start **M1 Full**; train until the lab closes | Checkpoint at 30 min; verify loss |
| Tue | Resume M1; finish M1 | Start **M2 Local** if time; otherwise start Wed | Record throughput and memory |
| Wed | Resume M2 | Continue M2 | Compare early loss curves |
| Thu | Finish M2 | Start **M3 Fixed hybrid** | Check routing diagnostics |
| Fri | Resume M3 | Continue M3; checkpoint and transfer | Weekly review; update run log |

**Week 1 target:** M1 and M2 complete; M3 partly complete. If throughput is faster than expected, M3 may finish and M4 may start.

#### Week 2 — Primary model and soft routing

| Day | Morning | Afternoon | Notes |
|---|---|---|---|
| Mon | Finish M3 | Start **M4 Routed hard** | Gate 2: non-degenerate routing |
| Tue | Resume M4 | Continue M4 | Check routing diagnostics |
| Wed | Finish M4 | Start **M5 Routed soft** | Soft is optional; skip if throughput is slow |
| Thu | Resume M5 | Finish M5; start **M1-s2 Full** if time | Seed variance for the upper bound |
| Fri | Resume M1-s2 | Continue M1-s2; weekly review | Transfer checkpoints |

**Week 2 target:** M3 and M4 complete; M5 complete or nearly complete; M1-s2 started.

#### Week 3 — Seeds and first ablations

| Day | Morning | Afternoon | Notes |
|---|---|---|---|
| Mon | Finish M1-s2 | Start **M4-s2 Routed hard** | Seed variance for the primary contrast |
| Tue | Resume M4-s2 | Continue M4-s2 | Check routing diagnostics |
| Wed | Finish M4-s2 | Start **A1 No balancing** | Highest-priority ablation |
| Thu | Resume A1 | Finish A1; start **A2 Target 25%** if time | Second ablation |
| Fri | Resume A2 | Continue A2; weekly review | Gate 4: main runs complete |

**Week 3 target:** M1-s2, M4-s2, and A1 complete; A2 complete or nearly complete.

#### Week 4 — Buffer, optional runs, and cleanup

| Day | Morning | Afternoon | Notes |
|---|---|---|---|
| Mon | Finish A2 if needed | Start optional **A3 Window 128** or **A4 Per-head** | Only if budget allows |
| Tue | Resume optional run | Finish optional run | Do not start a run that cannot finish |
| Wed | Buffer / rerun a failed run | Buffer | Save all checkpoints |
| Thu | Final sanity evaluation on the lab GPU | Copy everything home | Verify checksums |
| Fri | Lab cleanup; write sprint report | — | No new runs |

**Week 4 target:** all must-have runs complete; optional runs finished or abandoned cleanly; all data transferred home.

#### Lab sprint rules

`[AI-SUGGESTION]`

- Do not debug code on lab time. If a bug appears, stop the run, preserve the checkpoint, and debug at home.
- Do not change the protocol mid-sprint without recording the change and its reason.
- Do not start a run that cannot finish before the lab access ends, unless it checkpoints and can be resumed elsewhere.
- Checkpoint every 30 minutes. Test resume on day 1.
- Transfer checkpoints home every day. Do not rely on the lab PC persisting.
- Keep a paper or spreadsheet log: run ID, start time, end time, throughput, loss, issues.
- If a run diverges, stop it, preserve the log, and move to the next run. Do not burn lab time on a single failure.

#### Three-week and two-week variants

`[AI-SUGGESTION]`

**Three weeks (about 100 GPU hours):**

- Week 1: M1, M2, M3.
- Week 2: M4, M1-s2, M4-s2.
- Week 3: A1, A2, buffer.
- Drop M5 (soft) and optional ablations.

**Two weeks (about 65 GPU hours):**

- Week 1: M1, M2, M3.
- Week 2: M4, buffer.
- Drop M5, extra seeds, and all ablations.
- RQ1 is answerable at one seed; RQ2–RQ4 are weaker.

**One week (about 32 GPU hours):**

- M1 and M4 only.
- Use the home GPU for M2/M3 at a smaller scale, clearly labeled as a pilot.
- The thesis becomes a pilot study; discuss with the supervisor before choosing this path.

---

### Phase 6 — Evaluation and analysis (Weeks 10–14)

**Objective.** Evaluate all checkpoints on the same protocol and produce the tables and figures for RQ1–RQ4.

**Tasks.**

1. **Set up the evaluation environment at home.**
   - Same code and tokenizer as training.
   - Evaluation scripts pinned and tested on a tiny checkpoint.
2. **Run the fast evaluations first.**
   - Held-out validation loss.
   - WikiText-103 and PG-19 perplexity.
   - Learning curves.
3. **Run the routing analysis.**
   - Gate statistics by layer, position, and category.
   - Attention-distance analysis.
   - Forced-routing interventions.
4. **Run the budget sweep.**
   - \(p \in \{0, 1, 5, 10, 16.7, 25, 50, 100\}\).
   - Compare with random and fixed hybrid.
5. **Run length generalization.**
   - 2K, 4K, 8K.
   - NIAH at each length.
6. **Run the zero-shot suite.**
   - Use the pinned harness.
   - Report confidence intervals.
7. **Measure efficiency.**
   - Training throughput and inference latency.
   - Analytical FLOPs and wall-clock.
8. **Freeze the analysis.**
   - No changes to the primary contrasts after seeing results.
   - Exploratory analyses labeled as exploratory.

**Deliverables.**

- Evaluation report with all tables.
- Figures for RQ1–RQ4.
- Routing analysis notebook/scripts.
- Efficiency measurements.
- A list of anomalies and failed runs.

**Exit gate.** Every primary research question has at least one table or figure, and every number can be traced to a script and a checkpoint.

---

### Phase 7 — Writing and figures (Weeks 12–18)

**Objective.** Write a thesis that is honest about the scale, the novelty, the limitations, and the null results.

**Suggested chapter structure.**

`[AI-SUGGESTION]`

1. **Introduction.** Problem, motivation, research questions, contributions, scope.
2. **Background.** Language models, attention, local/global attention, routing, MoE, evaluation metrics.
3. **Related work.** Static sparse attention, dynamic sparse attention, local–global hybrids, long-context systems, LoGo, surveys.
4. **Methodology.** Model, router, soft/hard routing, balancing loss, baselines, ablations.
5. **Experimental design.** Data, training, evaluation, hardware, reproducibility.
6. **Results.** RQ1 quality/compute, RQ2 routing, RQ3 budget, RQ4 length.
7. **Discussion.** Interpretation, limitations, threats to validity, what would change the conclusions.
8. **Conclusion and future work.**
9. **References.**
10. **Appendix.** Configs, additional tables, prompts, hyperparameters, compute log.

**Writing tasks.**

- Write the related-work chapter only after verifying the references.
- Write the methodology before the results, so the analysis plan is fixed.
- Write the results with the figures in front of you; do not write from memory.
- Write the limitations section early; it prevents overclaiming later.
- Keep a “claims ledger”: every claim in the thesis, its evidence, and its status.
- Ask the supervisor for feedback on the introduction, methodology, and results before polishing the prose.

**Deliverables.**

- Full draft.
- All figures and tables.
- Reference list with verified identifiers.
- Limitations and ethics section.
- Claims ledger.

**Exit gate.** The supervisor has read a full draft and the primary claims are supported by the results.

---

### Phase 8 — Revision and submission (Weeks 19–20)

**Objective.** Finalize the thesis and the reproducibility package.

**Tasks.**

1. **Revise** according to supervisor and reviewer feedback.
2. **Verify every citation** against the original source or a trusted database.
3. **Reproduce every figure** from a clean checkout.
4. **Check formatting** against the university template.
5. **Prepare the code and data archive.**
   - Code, configs, analysis scripts.
   - Checkpoints if permitted.
   - README with reproduction commands.
   - License and AI-assistance disclosure.
6. **Prepare for the viva.**
   - A short summary of the research questions and findings.
   - A list of likely questions: novelty vs LoGo, small scale, null results, compute matching, routing analysis.
   - A demo or slides if required.
7. **Submit.**

**Deliverables.**

- Final thesis.
- Reproducibility package.
- Viva slides/notes.

**Exit gate.** Submission and a reproducible archive.

---

## 5. Milestones and deliverables

| ID | Milestone | Target week | Evidence | Owner |
|---|---|---|---:|---|
| M0 | Supervisor approves topic and framing | Week 2 | Written approval or meeting notes | Researcher |
| M1 | Literature verification complete | Week 3 | Verified reference table | Researcher |
| M2 | Data tokenized and hashed | Week 4 | Data card, hash, loader test | Researcher |
| M3 | Baselines correct | Week 5 | Test suite, tiny overfit | Researcher |
| M4 | Router correct and pilot non-degenerate | Week 6 | Pilot logs, routing plots | Researcher |
| M5 | Protocol frozen | Week 6 | Frozen configs and run matrix | Researcher + supervisor |
| M6 | Lab sprint starts | Week 7 | Lab log | Researcher |
| M7 | Four must-have main runs complete | Week 9 | Checkpoints, logs | Researcher |
| M8 | Lab sprint ends; all data home | Week 10 | Checksums, sprint report | Researcher |
| M9 | Primary evaluation complete | Week 12 | RQ1 tables/figures | Researcher |
| M10 | Routing and budget analysis complete | Week 13 | RQ2/RQ3 tables/figures | Researcher |
| M11 | Length generalization complete | Week 14 | RQ4 tables/figures | Researcher |
| M12 | Full draft | Week 18 | Draft document | Researcher |
| M13 | Final submission | Week 20 | Submitted thesis, archive | Researcher |

`[UNRESOLVED]` The target weeks are relative to an assumed 20-week timeline. They must be shifted once the actual deadline is known.

---

## 6. Critical path and dependencies

`[AI-SUGGESTION]` The critical path is:

**Supervisor approval → data/tokenizer → correct baselines → router pilot → lab sprint → evaluation → writing → submission.**

- Literature verification can run in parallel with data preparation.
- Writing the background and related work can run in parallel with the lab sprint.
- Evaluation scripts can be written before the models are trained.
- The lab sprint cannot start until the router pilot and resume test pass.
- The writing cannot finish until the primary evaluations are complete.
- A delay in supervisor approval delays everything; it is the highest-leverage task.

**Dependencies.**

| Task | Depends on |
|---|---|
| Data tokenization | Corpus and tokenizer choice |
| Baseline implementation | Model config and positional encoding |
| Router implementation | Baseline attention working |
| Pilot | Router implementation and data loader |
| Protocol freeze | Pilot results and supervisor feedback |
| Lab sprint | Protocol freeze, lab access, data transfer |
| Evaluation | Trained checkpoints and evaluation code |
| Writing results | Evaluation complete |
| Submission | Supervisor feedback and formatting |

---

## 7. Risk register

| ID | Risk | Likelihood | Impact | Trigger | Mitigation | Contingency |
|---|---|---|---|---|---|---|
| R1 | Supervisor rejects the topic or the empirical-study framing | Medium | High | Meeting feedback | Present LoGo positioning and a clear contribution early | Revise scope or add a component |
| R2 | Thesis program requires a novel mechanism | Medium | High | Program rules | Ask in Week 1 | Add a small novel analysis/component, or change topic |
| R3 | Lab access is shorter than expected | Medium | High | Schedule change | Prioritize must-have runs; checkpoint often | Use 2-week or 1-week plan |
| R4 | Lab GPU is slower than assumed | Medium | High | Pilot throughput | Measure early; reduce tokens or model size | Cut soft routing and ablations |
| R5 | Router collapses to global | High | Medium | Global fraction >90% | Balancing loss, initialization, progressive masking | Report collapse and use fixed-budget inference |
| R6 | Router collapses to local | Medium | Medium | Global fraction <1% | Reduce \(\lambda\), increase target, check gradients | Use adaptive threshold |
| R7 | Hard routing unstable | Medium | Medium | Divergence or NaN | STE/Gumbel, lower LR, warmup | Use soft routing as primary |
| R8 | Hard routing shows no wall-clock speedup | High | Medium | Dense mask cost | Measure FLOPs and latency separately | Frame as quality/analysis study |
| R9 | Positional encoding confounds RQ4 | High | Medium | All models fail at 4K | Use RoPE; add positional ablation | Report RQ4 as inconclusive |
| R10 | Evaluation benchmarks are at chance | High | Medium | Zero-shot accuracy near random | Use perplexity, NIAH, synthetic tasks | Downplay zero-shot claims |
| R11 | Data contamination | Medium | Medium | High n-gram overlap | Deduplicate; report overlap | Exclude contaminated benchmarks |
| R12 | Implementation bug in attention mask | Medium | High | Future-token leakage or wrong window | Unit tests; tiny overfit; reference comparison | Stop and fix before training |
| R13 | Checkpoint resume fails | Medium | High | Loss discontinuity | Test before lab sprint | Restart the run; lose time |
| R14 | Lab PC crashes or data is lost | Low/medium | High | Missing files | Daily transfer; checksums; external drive | Restore from last checkpoint |
| R15 | Results are null | Medium | Medium | No significant differences | Pre-plan a null-result narrative | Emphasize controlled design and analysis |
| R16 | Newer paper subsumes the work | Medium | Medium | Literature search | Check before submission | Reposition; cite; do not ignore |
| R17 | Writing takes longer than planned | High | Medium | Draft incomplete | Start writing early; use templates | Cut optional analyses, not the core |
| R18 | Personal/health issues | Low/medium | High | — | Buffer time; communicate with supervisor | Extend deadline if allowed |
| R19 | AI-assistance policy violation | Low/medium | High | University rules | Ask in Week 1; disclose | Revise process |
| R20 | Data license issue | Low | High | License review | Check before download | Use a permissive corpus |

`[AI-SUGGESTION]` The top three risks are R1/R2 (approval and novelty), R3/R4 (lab budget), and R5 (router collapse). The plan should be judged mainly by how it handles those.

---

## 8. Decision gates

`[AI-SUGGESTION]` A gate is a stop-and-check point. Do not proceed automatically.

| Gate | When | Question | If no |
|---|---|---|---|
| **G0** | End of Phase 0 | Is the topic approved and is the empirical-study framing acceptable? | Revise scope; do not code |
| **G1** | End of Phase 2 | Do the baselines pass all correctness tests and the tiny overfit? | Fix the code; do not add the router |
| **G2** | End of Phase 3 | Does the router learn non-degenerate routing on the pilot? | Change balancing/initialization; do not start the lab sprint |
| **G3** | Before Phase 5 | Is the measured throughput enough for the must-have runs? | Cut runs or reduce scale |
| **G4** | Mid-sprint | Are the four must-have runs on track? | Cut soft routing and ablations |
| **G5** | End of Phase 5 | Are the main runs complete and transferred? | Use the remaining lab time for the most important missing run |
| **G6** | End of Phase 6 | Does every RQ have evidence? | Run the missing analysis or declare it out of scope |
| **G7** | Before submission | Are the claims supported and the references verified? | Fix or remove the claims |

---

## 9. Time and effort budget

`[AI-SUGGESTION]` Rough estimates, not commitments:

| Activity | Home hours | Lab hours | Notes |
|---|---:|---:|---|
| Reading and literature verification | 40–60 | 0 | Can overlap with other phases |
| Environment and data | 20–40 | 0 | Download time depends on internet |
| Baseline implementation | 40–80 | 0 | Beginner-friendly estimate; could be longer |
| Router implementation | 30–60 | 0 | Debugging discrete gradients takes time |
| Pilot | 20–40 | 5–10 | Home pilot plus lab throughput check |
| Lab training | 0 | 90–140 | The hard constraint |
| Evaluation | 40–80 | 0 | Long-context evaluation is slow |
| Analysis | 40–80 | 0 | Routing and budget analysis |
| Writing | 80–120 | 0 | Thesis drafting and revision |
| Buffer | 20% | 20% | Do not skip |

`[ESTABLISHED]` These estimates are uncertain. A beginner may need more time for implementation and debugging; an experienced researcher may need less. The lab hours are the binding constraint.

---

## 10. What not to do

`[AI-SUGGESTION]`

- Do not start implementation before supervisor approval.
- Do not add features that are not in the protocol.
- Do not chase state-of-the-art results at 63M parameters.
- Do not compare absolute numbers with LoGo or other large models.
- Do not run unplanned experiments during the lab sprint.
- Do not change the evaluation protocol after seeing results.
- Do not hide failed runs or null results.
- Do not claim wall-clock speedups that were not measured.
- Do not treat the AI-generated knowledge base as verified fact.
- Do not let the literature review become an endless reading project; set a verification deadline.

---

## 11. Progress tracking templates

### Weekly log

| Week | Planned | Completed | Blocked | Next | Hours |
|---|---|---|---|---|---:|
| 1 | | | | | |
| 2 | | | | | |

### Run log

| Run ID | Model | Seed | Start | End | Tokens | Throughput | Final loss | Issues |
|---|---|---|---:|---:|---:|---:|---:|---|
| M1 | Full | 1 | | | 0.5B | | | |

### Issue log

| ID | Date | Issue | Impact | Action | Status |
|---|---|---|---|---|---|
| I1 | | | | | |

### Claims ledger

| Claim | Evidence | Status | Location |
|---|---|---|---|
| “Routed hard matches full within X%” | RQ1 table | Planned | Results |
| “Router favors rare words” | RQ2 regression | Planned | Results |

---

## 12. What would change this roadmap

`[UNRESOLVED]`

- A confirmed deadline shorter or longer than 20 weeks.
- A different thesis level or novelty requirement.
- A lab GPU different from the assumed RTX 3060.
- A lab schedule different from 6–7 hours/day, 5 days/week.
- A supervisor instruction to change the research questions, scale, or datasets.
- A newer paper that changes the novelty positioning.
- A data license restriction.
- A decision to train at 4,096 instead of 2,048.

Any of these should trigger an update to this roadmap, `experimental_design.md`, and `decision_log.md`.

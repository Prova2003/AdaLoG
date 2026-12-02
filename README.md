# Dynamic Local-Global Attention Routing (Thesis Project)

> **Status:** Planning / early implementation setup. No results claimed.  
> **Last updated:** 2026-12-02 12:16:42 +06:00  
> **Workspace:** intended for use across **Home PC**, **Lab PC**, and **Current laptop**.

## 1. Project Summary

This project studies a **context-based dynamic router** for a small decoder-only Transformer language model. The router decides, per token and per layer, whether attention should use **local** context (sliding window) or **global** context (full causal attention), as requested by the supervisor.

**Core research direction (verified, user-reported):** build and evaluate a dynamic router that switches between local and global attention based on context.

**Current recommended design direction (verified, user-confirmed 2026-12-02):**
- **Main hypothesis:** Hard One-Branch Routing (HOBR) — each token uses *either* local-only *or* global-only attention output.
- **Mandatory baselines:** Full causal attention, Local-only sliding window, Fixed local/global hybrid, Fusion router (LoGo-style: local always available; selected tokens fuse local+global).
- **Deferred / not primary novelty claims:** "uncertainty estimator" and ambiguous "fixed computational budget" wording. These must be precisely defined and measured before being claimed.

## 2. Verified vs Not Verified

| Item | Status | Evidence |
|---|---|---|
| Supervisor goal: dynamic router switching local/global based on context | **Verified (user-reported)** | Conversation log C001 |
| Deadline: ~4 weeks total | **Verified (user-reported)** | Conversation log C001 |
| Lab access: 5 days/week, 6-7 hrs/day, no overnight | **Verified (user-reported)** | Conversation log C001 |
| Screenshot 5-point claim transcription accurate | **Verified (user-reported)** | Conversation log C001 |
| LoGo mechanism facts used in claim check | **Verified (local PDF extraction)** | `literature/papers/2608.29539v1.pdf`, `docs/logo_verification.md` |
| Current laptop hardware | **Verified (probed)** | `docs/hardware/laptop_current.md` |
| Lab GPU PC hardware | **Partially verified** | `docs/hardware/lab_pc.md` |
| Home PC hardware | **Partially verified** | `docs/hardware/home_pc.md` |
| Dataset choice | **To define** | `docs/dataset_selection.md` |
| Final model size / seq len / batch / run matrix | **To measure** | Throughput/VRAM smoke tests |
| Any novelty claim beyond controlled comparison | **To test / verify** | Implementation + results + literature verification |

## 3. Repository Structure

```text
thesis/
  README.md
  .gitignore
  configs/                  # Experiment/model/data/training configs
  data/                     # Raw/interim/processed/external data (large files ignored)
  docs/                     # All project documentation
    conversations/          # Conversation logs/summaries
    hardware/               # Hardware reports per machine
    legacy_kb/              # Preserved old knowledge_base files (read-only reference)
    notes/                  # Working notes
  experiments/              # Run outputs, logs, checkpoints (ignored by git)
  literature/
    papers/                 # PDF papers
    notes/                  # Paper reading notes
    summaries/              # Structured summaries
  logs/                     # General logs (ignored)
  models/                   # Saved/exported model artifacts (ignored)
  notebooks/                # Exploration/analysis notebooks
  reports/                  # Figures/tables/generated reports
  scripts/                  # Setup, data prep, train/eval, utility scripts
  src/                      # Source code
    data/                   # Dataset loading/preprocessing
    evaluation/             # Metrics, eval loops, analysis
    models/                 # Model/backbone/attention implementations
    routing/                # Router, gating, budget control
    training/               # Training loop, optimizer, scheduler
    utils/                  # Logging, seed, checkpoint, config utilities
  tests/                    # Unit/integration tests
```

## 4. Key Documents

- Project context: `docs/project_context.md`
- Novelty/design spec: `docs/novelty_and_design_spec.md`
- LoGo verification: `docs/logo_verification.md`
- Literature review: `docs/literature_review.md`
- Research gap: `docs/research_gap.md`
- Model details: `docs/model_details.md`
- Dataset selection: `docs/dataset_selection.md`
- Methodology plan: `docs/methodology_plan.md`
- Decision log: `docs/decision_log.md`
- Open questions: `docs/open_questions.md`
- Roadmap: `docs/roadmap.md`
- Work log: `docs/work_log.md`
- Conversation log: `docs/conversations/conversation_log.md`
- Hardware: `docs/hardware/`

## 5. 4-Week Plan (High Level)

| Week | Focus | Exit gate |
|---|---|---|
| Week 1 | Evidence verification, spec definition, env setup, data smoke test | Toy baseline trains + checkpoint/resume works |
| Week 2 | Implement baselines + fusion router + hard one-branch router + tests | All 5 configs run on tiny data; tests pass |
| Week 3 | Lab throughput measurement, freeze run matrix, minimum viable comparison | Core runs complete with checkpoints/logs |
| Week 4 | Evaluation, routing analysis, compute reporting, honest write-up | Tables/plots/report with limitations and evidence |

## 6. Working Rules (No-Assumption Policy)

- Do not claim novelty without literature verification and experimental evidence.
- Do not claim speedup without measured latency/FLOPs/memory reporting.
- Mark every decision as **Verified / To measure / To define / To test**.
- Log all work with date/time in `docs/work_log.md`.
- Record major decisions in `docs/decision_log.md`.
- Keep raw/large data and checkpoints out of git; track configs, code, docs, and small metadata.

## 7. Cross-PC Workflow

1. Pull latest repo before working: `git pull`
2. Record machine in work log.
3. Save hardware report in `docs/hardware/reports/` when environment changes.
4. Put datasets/checkpoints on lab D:/E: (C: has ~33 GB free). Track only metadata/configs in git.
5. Commit small, documented changes with clear messages.
6. Push at end of session: `git push`

## 8. Safety / Integrity

- No fabricated results.
- No plagiarism; cite papers and sources.
- Respect dataset licenses.
- Disclose AI assistance per university/supervisor policy (**To define**).

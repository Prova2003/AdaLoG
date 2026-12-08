# Dynamic Local-Global Attention Routing (AdaLoG) — Thesis Project

> **Status:** Main 15-day experiment matrix is running on Lab PC (daily, no-overnight). Pilot evidence is complete and documented; main-run results will be recorded as they arrive. No main-matrix results claimed yet.  
> **Last updated:** 2026-12-08 (documentation audit)  
> **Workspace:** **Laptop** = authoring/docs only (no project training). **Lab PC** = main GPU runs. **Home PC** = small smoke/verification only.

## 1. Project Summary

This project studies a **context-based dynamic router** for a small decoder-only Transformer language model. The router decides, per token and per layer, how much **global** (full causal) attention to use versus **local** (sliding-window) attention, as requested by the supervisor.

**Core research direction (verified, user-reported):** build and evaluate a dynamic router that switches between local and global attention based on context.

**Design (current, implemented):**
- **M0 Full** — full causal attention (upper baseline).
- **M1 Local** — sliding-window local attention only (window = 32 tokens).
- **M2 Fixed** — fixed hybrid: even layers local, odd layers full (no router).
- **M3 Fusion** — learned router; selected tokens fuse local+global (`(1-p)*local + p*global`), others local-only (LoGo-style baseline).
- **M4 HOBR (main hypothesis)** — learned router; each token takes local-only OR global-only via hard selection + straight-through estimator (STE).
- **Budget control:** deterministic **top-k** selection gives an exact global-token fraction `rho` (default 0.2 = 20%). Routers use **progressive budget annealing** (`rho_start=1.0 -> rho` over the first `rho_anneal_frac` of training) so the gate learns before the budget tightens (D020). The adaptive-threshold mechanism is kept in code as an ablation option but is not the main recipe.
- **Deferred / not claimed:** "uncertainty estimator"; any wall-clock speedup (the implementation computes global attention naively, not query-sparse); SOTA claims.

## 2. Verified vs Not Verified

| Item | Status | Evidence |
|---|---|---|
| Supervisor goal: dynamic router switching local/global based on context | **Verified (user-reported)** | `docs/conversations/conversation_log.md` C001 |
| Lab access: 5 days/week, 6-7 hrs/day, no overnight | **Verified (user-reported)** | C001 |
| LoGo mechanism facts used in claim check | **Verified (local PDF extraction)** | `literature/papers/2608.29539v1.pdf`, `docs/logo_verification.md` |
| Laptop / Lab PC / Home PC hardware + env | **Verified** | `docs/hardware/` (RTX 3060 12 GB lab; GTX 1660 6 GB home; clean Python 3.12 + torch 2.15.0+cu132 venvs) |
| M0-M4 implemented in one shared codebase; smoke + pilot runs complete | **Verified (measured)** | `src/models/gpt.py`, `scripts/train_model.py`, `reports/results_2026-12-07.md`, `docs/worklog/evidence/` |
| Routing recipe (top-k + budget annealing) stabilizes routers | **Verified on pilots** | D018/D020; MQAR full=1.0 local=0.08 hobr=0.999 fusion=0.82-0.98 (2 seeds, 20% budget) |
| Main 15-day matrix (WT103/PG19/seq1024/scale8) | **Running / not yet reported** | `docs/runbooks/main_run_lab.md`, D023 — results recorded as they arrive |
| Any novelty/speedup/SOTA claim | **Not claimed** | naive global branch (no query-sparse kernel); wall-clock slower than full/local |

## 3. Repository Structure

```text
AdaLoG/
  README.md
  configs/                  # YAML configs + run-matrix plans (the experiment definitions)
  data/                     # raw/interim/processed (gitignored; prepared on the run machine)
  docs/                     # source-of-truth documentation
    conversations/          # conversation log
    hardware/               # per-machine hardware/env reports
    runbooks/               # exact commands for Lab/Home sessions
    worklog/evidence/       # small committed JSON evidence from runs
    legacy_kb/              # preserved earlier notes (read-only reference)
  literature/               # papers/notes/summaries
  reports/                  # result tables/analysis (pilot_2026-12-05, results_2026-12-07)
  scripts/                  # data prep, training, matrix runner, env/smoke checks
  src/
    models/gpt.py           # shared GPT + M0-M4 attention/router (the core implementation)
    utils/                  # logging/seed/checkpoint/config helpers
  tests/                    # (placeholder; smoke/run scripts used so far)
```

Large artifacts are **not** in git: `data/`, run outputs, and checkpoints (`*.pt`) live on the run machine (`E:\AdaLoG\runs\...` / `H:\AdaLoG\runs\...`). Only small evidence JSON/text is committed under `docs/worklog/evidence/`.

## 4. Key Documents

- Project context: `docs/project_context.md`
- Novelty/design spec (claims vs evidence): `docs/novelty_and_design_spec.md`
- LoGo verification (closest prior work): `docs/logo_verification.md`
- Literature / gap: `docs/literature_review.md`, `docs/research_gap.md`
- Model + method (as implemented): `docs/model_details.md`, `docs/methodology_plan.md`
- Datasets & selection rationale: `docs/dataset_selection.md`
- Decisions / open questions / roadmap: `docs/decision_log.md`, `docs/open_questions.md`, `docs/roadmap.md`
- Dated work log: `docs/work_log.md`
- Runbooks (exact commands): `docs/runbooks/main_run_lab.md`, `docs/runbooks/home_session1_smoke.md`
- Results (pilot + consolidated): `reports/pilot_2026-12-05.md`, `reports/results_2026-12-07.md`
- Hardware/env: `docs/hardware/`

## 5. Current Status (2026-12-08)

- **Done (verified):** repo + envs on lab/home; shared M0-M4 implementation; smoke + pilot matrix; routing bug fixed (sign/top-k) and HOBR stabilized; budget annealing (D020) gives decisive MQAR result (HOBR 0.999 acc at 20% global, local 0.08, full 1.0). Evidence in `reports/results_2026-12-07.md`.
- **Running now:** 15-day main matrix on Lab PC (one-command-per-day, crash-safe). Schedule & exact commands: `docs/runbooks/main_run_lab.md`.
- **Pending:** record main-run evidence as it lands; Home PC smoke evidence (commands in `docs/runbooks/home_session1_smoke.md`); final write-up/plots after the matrix.

## 6. How the runs work (plain language)

- Each run trains one model variant on one dataset with one random seed and writes `result.json`, `metrics.jsonl`, a `run_meta.json`, and periodic checkpoints under `<out_dir>/checkpoints/` (atomic `last.pt` every 1000 steps, plus step checkpoints).
- The matrix runner (`scripts/run_matrix.py`) executes a YAML plan sequentially: it **skips** a run whose `result.json` already exists, and it **auto-resumes** a run that has `checkpoints/last.pt` (passes `--resume`). After a crash/shutdown, rerun the *same* command — finished runs are skipped and the interrupted one continues (at most ~1000 steps lost).
- This is why the lab day is one unattended command: start it, let it chain, and if the PC stops, rerun the same command.

## 7. Working Rules (No-Assumption Policy)

- Do not claim novelty/speedup without measured evidence; report negative/unstable results honestly.
- Mark decisions/claims as Verified / To measure / To define / To test (see `docs/decision_log.md`).
- Log work with date/time in `docs/work_log.md`; keep large data/checkpoints out of git.

## 8. Cross-PC Workflow

1. **Laptop (author):** edit code/docs/configs → `git commit` → `git push`.
2. **Lab/Home (run):** `git pull` → activate venv → run the exact command from the runbook → copy small evidence into `docs/worklog/evidence/` → commit/push evidence (never commit `*.pt` or data).
3. Datasets/checkpoints stay on the machine drive (`E:\AdaLoG\...` lab, `H:\AdaLoG\...` home).

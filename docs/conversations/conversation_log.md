# Conversation Log

**Purpose:** Preserve key project conversations, decisions, and context for continuity across machines/sessions.  
**Privacy note:** Keep sensitive personal information out of committed logs; summarize where needed.

## Index

| ID | Date | Machine/Session | Topic | Outcome | File |
|---|---|---|---|---|---|
| C001 | 2026-12-02 | Laptop / Command Code | Thesis analysis, LoGo claim check, hardware, repo organization, 4-week plan | Confirmed HOBR hypothesis + baselines; created repo scaffold/docs | This file (C001) |

---

## C001 — 2026-12-02 — Thesis analysis, novelty check, and project organization

### Context
- User asked to access `C:\Users\Prova\Desktop\thesis`, analyze files, understand scope/problem/gaps/details, and give verdict.
- Existing materials found: `knowledge_base/` docs, `literure/` PDFs, `literature_review_master.md`, `Related_Studies.docx`.
- Assistant reviewed project as planning-stage thesis on learned token-level local/global attention routing, close to LoGo.

### Key user inputs (verified as user-reported)
- Screenshot transcription confirmed accurate by user. 5 claims compared LoGo vs proposed idea:
  1. LoGo gives local attention to every token; proposed gives local only to local-routed tokens.
  2. LoGo selected tokens get global+local; proposed gives global only to global-routed tokens.
  3. LoGo uses global preference gate; proposed uses uncertainty estimator.
  4. LoGo selected token can use both outputs; proposed uses only one output type per token.
  5. LoGo budget decides how many get global; proposed uses fixed computational budget.
- Deadline: ~4 weeks total. No proposal deadline stated.
- Lab access: 5 days/week, 6-7 hrs/day, no overnight runs.
- Supervisor direction: build dynamic router that can switch between local and global attention based on context; research how to implement.
- User confirmed recommendation: HOBR main hypothesis; baselines Full/Local/Fixed/Fusion; defer uncertainty estimator and ambiguous fixed-budget claim.

### Verification performed
- LoGo PDF (`literature/papers/2608.29539v1.pdf`) checked by local extraction.
- Verdict summary:
  - Claim 1: accurate about LoGo; proposed difference real but risky.
  - Claim 2: partially accurate; LoGo selected tokens fuse local+global.
  - Claim 3: accurate about LoGo gate; "uncertainty estimator" undefined.
  - Claim 4: accurate about LoGo; proposed hard one-branch is clear difference.
  - Claim 5: unclear/not clear novelty as written; both budgeted.

### Hardware collected
- Current laptop probed: HP EliteBook 830 G5, Win11 Pro, i7-8650U, 7.85 GB RAM, Intel UHD 620, Python 3.11.9, torch 2.9.1+cpu, no CUDA.
- Lab PC user report: Z490 UD AC, Win10 Pro, i7-10700, 32 GB RAM, RTX 3060 12 GB, driver 610.88, CUDA UMD 13.3, C:33GB free D:98GB free E:209GB free, Python 3.8.5 conda, pip 25.0.1. Missing torch/cuda/nvcc.
- Home PC earlier report: H110M-DS2, Win10 Pro, i3-7100, 16 GB RAM, GTX 1660 6 GB, Python 3.15.2. Missing disk/torch/cuda/nvcc.

### Organization actions
- Created repo scaffold under `C:\Users\Prova\Desktop\thesis`.
- Moved PDFs to `literature/papers/`; copied legacy knowledge base to `docs/legacy_kb/`.
- Added `.gitignore`, git init, docs/hardware/decision/open questions/roadmap/work log/conversation log.

### Open next actions
- Collect missing hw_extra reports from lab and home PCs.
- Finalize design spec v0 and dataset selection.
- Create src/config/scripts/tests skeleton and GitHub remote.
- Start Week 1 evidence + smoke test tasks.

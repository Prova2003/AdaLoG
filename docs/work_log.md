# Work Log

**Rule:** Log every meaningful work session with date, time (+timezone), machine, task, commands/actions, outputs, and next step. This is required for cross-PC continuity.

## Entries

### 2026-12-02 12:16:42 +06:00 — Current Laptop (DESKTOP-C08D1PD / Prova)

- **Machine:** HP EliteBook 830 G5, Windows 11 Pro 10.0.26300, i7-8650U, 8 GB RAM, Intel UHD 620, Python 3.11.9, torch 2.9.1+cpu, no CUDA.
- **Role:** Planning/documentation/repo organization.
- **User confirmations captured:**
  - 5-point screenshot transcription is accurate.
  - Deadline ~4 weeks total.
  - Lab access 5 days/week, 6-7 hrs/day, no overnight.
  - Supervisor goal: build dynamic router switching local/global attention based on context.
  - Recommendation confirmed: HOBR main hypothesis; Full/Local/Fixed/Fusion baselines; uncertainty/fixed-budget claims deferred.
  - Wants organized GitHub-ready project structure, full documentation, and detailed work log.
- **Actions performed:**
  - Inspected `C:\Users\Prova\Desktop\thesis` contents and existing `knowledge_base/`, `literure/`, PDFs.
  - Collected current laptop hardware via PowerShell/CIM/python probes.
  - Initialized git repo in `C:\Users\Prova\Desktop\thesis`.
  - Created organized folder structure: `docs/`, `literature/`, `src/`, `configs/`, `scripts/`, `experiments/`, `data/`, `models/`, `notebooks/`, `reports/`, `tests/`, `logs/`.
  - Moved `literure/*.pdf` to `literature/papers/`.
  - Copied `knowledge_base/*` to `docs/legacy_kb/` for preservation.
  - Copied `literature_review_master.md` and `Related_Studies.docx` into `docs/`.
  - Added `.gitignore` and `.gitkeep` files.
  - Created initial docs: README, project context, LoGo verification, hardware reports, decision log, open questions, roadmap, work log.
- **Outputs/files created or modified:**
  - `.gitignore`, `.gitkeep` files
  - `docs/hardware/laptop_current.md`, `docs/hardware/lab_pc.md`, `docs/hardware/home_pc.md`
  - `docs/decision_log.md`, `docs/open_questions.md`, `docs/roadmap.md`, `docs/work_log.md`
  - `README.md`, `docs/project_context.md`, `docs/logo_verification.md` (in progress at log time)
- **Issues/notes:**
  - Lab PC report from user is partial: missing torch/cuda/nvcc and explicit hw_extra output.
  - Home PC report is partial: missing disk/torch/cuda/nvcc.
  - Lab PC C: drive has only ~33 GB free; D:/E: should be used for data/checkpoints.
- **Next step:**
  - Complete remaining docs (novelty/design spec, literature review, research gap, model details, dataset selection, methodology, conversation log).
  - Create initial config/script/src/test skeletons.
  - Run `git status`, add, commit initial scaffold.
  - Provide lab/home hw_extra commands and collect outputs.

## Template

```md
### YYYY-MM-DD HH:MM:SS +TZ — Machine (Name/User)
- **Machine:** ...
- **Role:** ...
- **Actions performed:** ...
- **Commands run:** ...
- **Outputs/files:** ...
- **Issues/notes:** ...
- **Next step:** ...
```

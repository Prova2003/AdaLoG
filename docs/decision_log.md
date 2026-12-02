# Decision Log

**Last updated:** 2026-12-02 12:16:42 +06:00  
**Rule:** Every decision must have date, status, evidence, rationale, and impact. No assumptions recorded as facts.

## Status Legend

| Status | Meaning |
|---|---|
| **Verified** | Supported by direct evidence (measurement, PDF, official doc, user-confirmed fact) |
| **User-confirmed** | User explicitly confirmed; still may need external verification |
| **Proposed** | Candidate decision; not final |
| **To define** | Needs precise definition/spec |
| **To measure** | Needs hardware/experiment measurement |
| **To test** | Needs experiment/ablation result |
| **Deferred** | Not making now; revisit after gate |
| **Superseded** | Replaced by later decision |

## Decisions

| ID | Date | Decision | Status | Rationale | Evidence | Impact | Owner |
|---|---|---|---|---|---|---|---|
| D001 | 2026-12-02 | Project goal: build dynamic router switching local/global attention based on context | User-confirmed | Supervisor direction as reported by user | User message 2026-12-02 | Defines project scope | User |
| D002 | 2026-12-02 | Deadline is ~4 weeks total; lab access 5 days/week, 6-7 hrs/day, no overnight | User-confirmed | Scheduling constraint | User message 2026-12-02 | Forces small-scale, checkpointable, minimum viable experiment design | User |
| D003 | 2026-12-02 | Use organized GitHub-ready repo with docs/configs/src/scripts/data/models/experiments/literature/tests | User-confirmed | Reproducibility and cross-PC workflow | User message 2026-12-02 | All work must follow repo structure and work log | User+Assistant |
| D004 | 2026-12-02 | Main hypothesis: Hard One-Branch Routing (HOBR) — token uses local-only OR global-only | User-confirmed recommendation | Matches user's screenshot idea; testable difference vs LoGo fusion | User confirmation 2026-12-02; LoGo verification in `docs/logo_verification.md` | Must implement hard router + compare to fusion/fixed/local/full | User+Assistant |
| D005 | 2026-12-02 | Mandatory baselines: Full, Local-only, Fixed hybrid, Fusion router, HOBR | Proposed/accepted for planning | Needed for defensible comparison; isolates claims 1/2/4 | Methodology best practice; LoGo comparison need | Run matrix must include all unless cut by measured time with justification | Assistant |
| D006 | 2026-12-02 | Defer "uncertainty estimator" as primary novelty | User-confirmed recommendation | Undefined; high risk in 4-week window | User confirmation 2026-12-02 | Can be added only as later ablation with precise definition | User+Assistant |
| D007 | 2026-12-02 | Defer ambiguous "fixed computational budget" claim; use precise target global ratio `ρ` initially | User-confirmed recommendation | LoGo already budget-controlled; ambiguity is not novelty | LoGo PDF; user confirmation | Budget must be defined as token ratio/top-k/FLOPs/latency before claim | User+Assistant |
| D008 | 2026-12-02 | Preserve old `knowledge_base/` as `docs/legacy_kb/` read-only reference | Proposed | Avoid losing prior context while moving to cleaner structure | Repo migration | Legacy docs retained; new docs become source of truth | Assistant |
| D009 | 2026-12-02 | Large data/checkpoints/logs ignored by git; keep configs/code/docs/small metadata tracked | Proposed | GitHub repo size and reproducibility | `.gitignore` | Need external/storage strategy for large artifacts | Assistant |
| D010 | 2026-12-02 | Use current laptop for docs/code editing/light CPU smoke; lab RTX 3060 for main GPU runs; home GTX 1660 secondary when measured | Proposed | Hardware constraints observed | Hardware reports | Run matrix must be sized by throughput measurement | Assistant |
| D011 | 2026-12-02 | No novelty/speedup claims without evidence | User-confirmed principle | User requested no-assumption, evidence-backed plan | User messages 2026-12-02 | All reports must include evidence and limitations | User |

## Decision Template

```md
| ID | Date | Decision | Status | Rationale | Evidence | Impact | Owner |
|---|YYYY-MM-DD HH:MM +TZ | ... | Verified/User-confirmed/Proposed/To define/To measure/To test/Deferred/Superseded | ... | file/link/measurement | ... | ... |
```

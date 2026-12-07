# Decision Log

**Last updated:** 2026-12-05 13:00:00 +06:00  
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
| D012 | 2026-12-03 | Use fresh Python 3.12 + venv (no conda) for all ML work | Verified | Lab conda base torch was broken (namespace import, mismatched torch/vision/audio, invalid distributions); repair in place is risky | `docs/hardware/reports/lab_pc_torch_followup_2026-12-03.txt`, env setup reports | Lab venv `E:\AdaLoG\.venv`; Home venv `H:\AdaLoG\.venv`; never use lab conda base | User+Assistant |
| D013 | 2026-12-03 | Install torch via official wheel selector: `pip3 install torch torchvision --index-url https://download.pytorch.org/whl/cu132` | Verified | Resolves to torch 2.15.0+cu132, works on both GPUs (RTX 3060, GTX 1660) | Lab + home env setup reports, CUDA smoke tests passed | All machines use identical torch/torchvision versions | User+Assistant |
| D014 | 2026-12-03 | Script-first workflow: all scripts/configs authored on laptop, pushed to GitHub, pulled and run on Lab/Home PC with provided commands | User-confirmed | Avoids human copy-paste errors; laptop has no dedicated GPU | User instruction 2026-12-03 | No project runs on laptop; laptop = control plane | User |
| D015 | 2026-12-05 | Single shared training script + model module for all M0-M4 variants (fair comparison) | Verified | Same loop/data/optimizer isolates the attention-variant effect | `src/models/gpt.py`, `scripts/train_model.py`, pilot results `reports/pilot_2026-12-05.md` | Superseded `scripts/train_m0.py`; one script trains every variant via config | Assistant |
| D016 | 2026-12-05 | Router budget control: adaptive threshold `b_th += gamma*sign(frac-rho)` with per-layer buffer | Verified | Keeps global-token fraction near target rho; initial sign bug fixed (v1 kept frac=1.0) | `src/models/gpt.py`; lab m3/m4 v2 results (frac 0.187 / 0.314) | Threshold init -1.0, gamma 0.02 for m3/m4 | Assistant |
| D017 | 2026-12-05 | Add gate budget regularization `lambda*(mean(p)-rho)^2` to counter gate saturation (HOBR layer-0 collapse) | To test | HOBR layer 0 saturated at frac_global=1.0 despite threshold control; aux loss gives direct gradient against saturation | `reports/pilot_2026-12-05.md` (layer-0 collapse), `src/models/gpt.py` | `gate_budget_weight` config for fusion/hobr; rerun m3/m4 on lab to verify | Assistant |
| D018 | 2026-12-05 | Replace adaptive-threshold selection with deterministic top-k selection for routed variants | Verified | v3 runs showed threshold ratchet instability: HOBR layers 0-1 gates collapsed to p≈0, threshold ratcheted negative, eval frac_global=1.0 (ppl 7.64 worse than v2). Top-k enforces budget exactly (frac = rho) and removes threshold dynamics | Lab m3/m4 v4 results (frac exactly 0.2/layer; HOBR ppl 5.601, fusion 5.403); CPU sanity | `selection: topk` in m3/m4 configs; threshold mode kept as ablation option; D016/D017 mechanisms superseded for main runs | Assistant |
| D019 | 2026-12-05 | Add associative-recall task (MQAR-style) as decisive router test; train with answer-only loss | Verified | Char WT2 seq 256 is too easy to differentiate routers. MQAR: local-only provably fails, full solves, router must select queries for global attention. Answer-only loss avoids noise from unlearnable random value positions | Lab: full 1.0, local 0.08 (chance 0.0625); routers recover with annealing (D020) | `scripts/prepare_assoc.py`, `scripts/train_assoc.py`, `configs/assoc_*.yaml` | Assistant |
| D020 | 2026-12-05 | Progressive budget annealing for top-k routers (rho_start=1.0 -> rho over first 50% of steps) | Verified | Fixed 20% budget from step 0 starves the gate of gradients (routers stayed at chance on MQAR while full reached 1.0). Annealing (LoGo-style progressive masking) lets the gate learn which tokens need global attention before the budget tightens | Lab assoc v3: fusion 0.982, hobr 0.9996 acc at 20% budget vs chance without annealing | `rho_start`/`rho_anneal_frac` config keys; `model(x, budget=...)`; enabled in assoc configs; WT2 m3/m4 unchanged (fixed budget) to keep series comparable | Assistant |
| D021 | 2026-12-07 | Upgrade main run: WikiText-103 word-level (30k vocab), 6L d=384 seq 512, 20000 steps | Superseded by D022 | User has ~1 week of lab time for the main run; char-level WT2 (10.8M chars) too small — model would memorize. WT103 (103M words) is the standard small LM benchmark with comparable literature numbers. Word-level tokenizer keeps pipeline dependency-free | User confirmation 2026-12-07; probe run to measure step/s + VRAM on lab | `scripts/prepare_wt103.py`, `configs/main_wt103_*.yaml`, `configs/plan_wt103_s{42,43,44}.yaml`; char-level WT2 results become pilot evidence | Assistant |
| D022 | 2026-12-07 | 10-day main run: WT103 seq 512 x 4 seeds x 5 models (d=256 body); PG19 books subset x 3 seeds x 5 models; WT103 seq 1024 x 1 seed x 4 models; assoc seed 44 | Superseded by D023 | User has ~10 lab days. d=384 measured 2.21 s/step (too slow); d=256 measured 5.1 step/s fits 4 seeds + 2 extra matrices. PG19 = long-range text (books), shared 30k vocab; seq 1024 tests context-length effect at same token budget (10k steps) | Lab probe 2026-12-07 (2.21 s/step d=384); seq-512 d=256 pilot speeds; PG19 GCS verified accessible | `scripts/prepare_pg19.py`, `configs/main_pg19_*.yaml`, `configs/main_wt103_fixed.yaml`, plans wt103_s42-45/pg19_s42-44/s1024/assoc_s44; `docs/runbooks/main_run_lab.md` 10-day schedule | Assistant |
| D023 | 2026-12-07 | 15-day main run: PG19-large (6000 books, 20k steps) + WT103 6 seeds + seq-1024 2 seeds + 8-layer scale check | Proposed (to run) | User has ~15 lab days; want solid thesis outcome. Analysis: OWT 3rd dataset has gated/heavy sources (skip); PG19-large gives 3x more unique long-range text (~300M words, each token seen ~1x at 20k steps) with no new code; d=384 too slow (66h/seed); 8-layer d=256 is a cheap depth check (~4.2h) | Plan `~/.commandcode/plans/adalog-15-day-main-run.md`; measured speeds; PG19 pipeline verified | prepare_pg19 default n-books 6000; main_pg19 steps 20000; new plans wt103_s46/47, wt103_s1024_s43, scale8 configs+plan; 15-day runbook | Assistant |

## Decision Template

```md
| ID | Date | Decision | Status | Rationale | Evidence | Impact | Owner |
|---|YYYY-MM-DD HH:MM +TZ | ... | Verified/User-confirmed/Proposed/To define/To measure/To test/Deferred/Superseded | ... | file/link/measurement | ... | ... |
```

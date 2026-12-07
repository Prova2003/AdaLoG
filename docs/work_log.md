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


### 2026-12-03 10:03:16 +06:00 — Home PC (H110M-DS2 / Lam)

- **Machine:** Gigabyte H110M-DS2, Windows 10 Pro 10.0.19045 (19045), Intel i3-7100 2C/4T @ 3.90GHz, 17,130,000,384 B (~15.95 GB) RAM, NVIDIA GeForce GTX 1660 6144 MiB (WMI 32.0.16.2140 / nvidia-smi 621.40, CUDA UMD 13.5), nvcc CUDA 13.3 V13.3.33.
- **Role:** Home development machine (potential secondary dev/tiny pilot/debug; not assumed for main training).
- **Actions performed:**
  - User ran individual PowerShell hardware/env commands on home PC and pasted outputs into Command Code session.
  - Saved raw report to `docs/hardware/reports/home_pc_hw_2026-12-03.txt`.
  - Updated `docs/hardware/home_pc.md` with verified values.
  - Updated `docs/hardware/README.md` machine status table.
- **Key findings:**
  - Disks: C: 118.59/14.29 GB, D: 131.84/53.18 GB, G: 122.07/8.72 GB (New Volume), H: 128.84/111.50 GB, I: 82.67/46.87 GB. C: and G: are low on free space.
  - Active Python: 3.15.2 (`C:\Python315\python.exe`), pip 26.2.2. Other installs present: Python 3.12, 3.11, 3.13, WindowsApps python.exe (package states unverified).
  - `import torch` in active Python 3.15: `ModuleNotFoundError: No module named 'torch'`.
- **Issues/risks:**
  - Python 3.15.2 is very new; PyTorch/tokenizer/data-package wheel compatibility must be verified before relying on it.
  - GTX 1660 6 GB and 2C/4T CPU limit training scale; main run matrix must be sized by measured throughput.
  - No ML-ready PyTorch environment confirmed on home PC yet.
- **Next step:**
  - Check whether torch/CUDA is installed in Python 3.11/3.12/3.13 on home PC (`py -3.12 -c "import torch; print(torch.__version__, torch.cuda.is_available())"` etc.).
  - If needed, create a dedicated supported Python env (likely 3.11/3.12) for ML work; avoid installing blindly into Python 3.15 without compatibility check.
  - Continue with lab PC torch follow-up (lab torch import gave `AttributeError: module 'torch' has no attribute '__version__'`).


### 2026-12-03 — Lab PC torch follow-up (user-pasted from lab PowerShell)

- **Machine:** Lab PC Z490 UD AC / RTX 3060 12 GB / i7-10700 / ~32 GB RAM / Win10 Pro (same machine as 2026-12-02 report).
- **Role:** Diagnose PyTorch environment for future GPU training.
- **Actions performed:**
  - User ran torch follow-up commands on lab PC and pasted outputs.
  - Saved raw follow-up to `docs/hardware/reports/lab_pc_torch_followup_2026-12-03.txt`.
  - Updated `docs/hardware/lab_pc.md` with diagnosis and cleanup recommendations.
  - Updated `docs/hardware/README.md` status.
- **Key findings (verified):**
  - `import torch` returns `<module 'torch' (namespace)>`; `dir(torch)` only shows namespace attrs (`__doc__`, `__file__`, `__loader__`, `__name__`, `__package__`, `__path__`, `__spec__`) — no `__version__`, no `cuda`, no normal torch API.
  - `pip show torch` reports torch 2.4.1 in `c:\users\user\anaconda3\lib\site-packages`.
  - `conda list torch` shows torch 2.4.1 (pypi), torchaudio 0.12.1+cu116, torchvision 0.13.1+cu116, plus efficientnet-pytorch/googlenet-pytorch/resnet-pytorch/torchsummary.
  - pip warnings: invalid distributions `-orch` and `-pencv-python`.
  - Active python: `C:\Users\User\anaconda3\python.exe` (Python 3.8.5 base); other pythons present (3.12, WindowsApps, Local\Python\bin).
- **Diagnosis:** PyTorch install is corrupted/broken (namespace-package import despite metadata present). Mismatched torch/vision/audio versions and invalid distributions indicate damaged environment. **Not usable for training.**
- **Issues/risks:**
  - Do not train in current conda base env.
  - Repairing base env in-place is risky; dedicated clean env (`adalog`) is recommended.
  - CUDA wheel selection must be verified against GPU/driver before install (template only, not verified command).
- **Next step:**
  - On lab PC, inspect `site-packages\torch*` and `-orch*`/`-pencv*` dirs.
  - Create a dedicated conda env for AdaLoG with a supported Python version and compatible PyTorch+CUDA wheel; verify `torch.cuda.is_available()` and GPU name.
  - Record exact install commands and verification output in hardware/work log before any training run.


### 2026-12-03 14:27:00 +06:00 (approx) — Lab PC fresh env setup (E:\AdaLoG)

- **Machine:** Lab PC Z490 UD AC / RTX 3060 12 GB / i7-10700 / ~32 GB RAM / Win10 Pro.
- **Role:** Create clean, isolated ML environment for AdaLoG project (no conda base).
- **Actions performed:**
  - Created `E:\AdaLoG` and cloned `https://github.com/Prova2003/AdaLoG.git`.
  - Created Python 3.12.10 venv at `E:\AdaLoG\.venv` (`py -3.12 -m venv .venv`).
  - Upgraded pip/setuptools/wheel (pip 26.3, setuptools 84.2.1, wheel 0.48.0).
  - Installed PyTorch CUDA wheel: `pip3 install torch torchvision --index-url https://download.pytorch.org/whl/cu132`.
  - Installed project tooling: numpy, pandas, matplotlib, tqdm, pyyaml, pytest.
  - Ran verification commands and froze environment.
- **Key findings (verified):**
  - Python 3.12.10 active in venv.
  - `torch==2.15.0+cu132`, `torchvision==0.29.2+cu132`, `torch.version.cuda==13.2`.
  - `torch.cuda.is_available()==True`, GPU `NVIDIA GeForce RTX 3060`.
  - CUDA smoke test: `torch.rand(2,3, device='cuda')` on `cuda:0`, sum `2.473562717437744`.
  - Tooling imports OK (`numpy, pandas, yaml, pytest, tqdm`).
- **Outputs/files:**
  - `docs/hardware/reports/lab_pc_env_setup_2026-12-03.txt`
  - `docs/hardware/reports/env_lab_venv_2026-12-03.txt`
  - Updated `docs/hardware/lab_pc.md`, `docs/hardware/README.md`
- **Issues/notes:**
  - Old conda base env remains broken; do not use for training.
  - Venv path is `E:\AdaLoG\.venv` (parent of cloned repo) — activate with correct relative path.
  - Repo clone on lab is at `E:\AdaLoG\AdaLoG`; keep it synced with GitHub (`git pull`) before work.
- **Next step:**
  - Add project `requirements.txt` / `pyproject.toml` (to define) and pin/record core deps.
  - Start Week 1 smoke test: tiny dataset, baseline model, checkpoint/resume on lab PC.
  - When at home PC, repeat clean Python 3.12 venv setup (no conda, avoid Python 3.15 for ML).


### 2026-12-05 09:22:00 +06:00 (approx) — Home PC fresh env setup (H:\AdaLoG)

- **Machine:** Home PC H110M-DS2 / GTX 1660 6 GB / i3-7100 2C/4T / ~16 GB RAM / Win10 Pro.
- **Role:** Create clean, isolated ML environment for AdaLoG project (no conda, no Python 3.15).
- **Actions performed:**
  - Created `H:\AdaLoG` and cloned `https://github.com/Prova2003/AdaLoG.git`.
  - Created Python 3.12.3 venv at `H:\AdaLoG\.venv` (`py -3.12 -m venv .venv`).
  - Upgraded pip/setuptools/wheel (pip 26.3, setuptools 84.2.1, wheel 0.48.0).
  - Installed PyTorch CUDA wheel: `pip3 install torch torchvision --index-url https://download.pytorch.org/whl/cu132`.
  - Installed project tooling: numpy, pandas, matplotlib, tqdm, pyyaml, pytest.
  - Ran verification commands.
- **Key findings (verified):**
  - Python 3.12.3 active in venv.
  - `torch==2.15.0+cu132`, `torchvision==0.29.2+cu132`.
  - CUDA smoke test passed: `torch.rand(2,3, device='cuda')` -> `cuda:0 3.668225049972534`.
  - Tooling imports OK (`numpy, pandas, yaml, pytest, tqdm`).
- **Follow-up verification (same day, user-pasted):**
  - `cuda_available True`, `torch_cuda 13.2`, `gpu NVIDIA GeForce GTX 1660` (clean rerun confirmed).
- **Issues/notes:**
  - Venv path is `H:\AdaLoG\.venv` (parent of cloned repo) — activate with correct relative path.
  - Home clone is at `H:\AdaLoG\AdaLoG`; keep synced with GitHub (`git pull`) before work.
  - Do not use Python 3.15 for ML on this machine.
  - `env_home_venv.txt` exists on home PC but not yet committed to repo.
- **Next step:**
  - On home PC, `git pull` in `H:\AdaLoG\AdaLoG` to sync docs.
  - Optionally commit `env_home_venv.txt` from home PC (or paste contents for laptop-side commit/push).
  - When ready, start Week 1 smoke-test work on Lab PC (primary) / Home PC (secondary) using the verified venvs.

### 2026-12-05 11:12:20 +06:00 — Laptop (docs/scripts creation for Lab/Home run)

- **Machine:** Laptop (HP EliteBook 830 G5; used for repo authoring only, no GPU runs here).
- **Role:** Create reproducible scripts/configs/runbooks; push to GitHub so Lab/Home PCs pull and run.
- **User-confirmed workflow:** all project scripts created on laptop, pushed to GitHub; user pulls on lab/home PC and runs them with provided commands. Session start: user states which PC is in use. Lab PC = main runs; Home PC = small verification only.
- **Actions performed:**
  - Created `requirements.txt` (torch installed separately via official selector; other deps listed).
  - Created `src/utils/common.py` (json/seed/checkpoint/meta helpers).
  - Created `scripts/env_check.py` (machine/torch/CUDA + pip freeze evidence).
  - Created `scripts/smoke_toy_train.py` (Week-1 gate: synthetic-data tiny causal LM; train/eval/checkpoint/resume, result.json).
  - Created `configs/smoke_toy.yaml` (synthetic smoke config).
  - Created `docs/runbooks/lab_session1_smoke.md` and `docs/runbooks/home_session1_smoke.md`.
  - Updated `.gitignore` (ignore runs/ outputs/), `scripts/README.md`.
- **Notes:** All smoke scripts use synthetic random tokens — plumbing verification only, no research claims. Scripts run only on lab/home PC.
- **Next step:** Push to GitHub; user runs lab runbook (`docs/runbooks/lab_session1_smoke.md`) on Lab PC and pastes outputs; record evidence in `docs/worklog/evidence/`.

### 2026-12-05 11:52:22 +06:00 — Lab PC session 1: env check + smoke test PASSED

- **Machine:** Lab PC (RTX 3060 12 GB), repo `E:\AdaLoG\AdaLoG`, venv `E:\AdaLoG\.venv`.
- **Commands run (user):** `git pull` (6d4e08b..5dd3d42); `scripts/env_check.py`; `scripts/smoke_toy_train.py`.
- **Verified results:**
  - env_check: Python 3.12.10, torch 2.15.0+cu132, CUDA available, torch_cuda 13.2, GPU NVIDIA GeForce RTX 3060, git 5dd3d42.
  - smoke_toy_train (synthetic random tokens, 60 steps): device cuda, first_loss 5.7123, last_loss 5.5775, loss_decreased true, checkpoint saved (3.908 MB), resume_forward_loss == eval_loss (matches true).
- **Meaning:** Week-1 plumbing gate (train + eval + checkpoint + resume) verified on main GPU machine. Synthetic data only — no research claims.
- **Evidence saved:** `docs/worklog/evidence/2026-12-05_lab_session1/` (smoke_result.json, env_check_summary.md).
- **Next step:** Implement real-data baseline (M0 full causal) with tiny real dataset; then M1-M4. Scripts to be created on laptop and pushed; run on lab PC.

### 2026-12-05 12:10:00 +06:00 (approx) — Laptop: implement M0-M4 shared model + training script

- **Machine:** Laptop (repo authoring + CPU-only sanity checks).
- **Actions performed:**
  - Created `src/models/gpt.py`: shared GPT backbone with variants full/local/fixed/fusion/hobr (M0-M4). Fusion = LoGo-style gate + fusion; HOBR = hard one-branch with STE; both use adaptive threshold toward rho; per-layer routing stats (frac_global, gate_mean, b_th).
  - Created `scripts/train_model.py`: single training loop for all variants (fair comparison); tqdm progress, eval ppl, routing stats in metrics, checkpoint/resume, throughput and peak-VRAM logging.
  - Created `configs/m1_local.yaml`, `configs/m2_fixed.yaml`, `configs/m3_fusion.yaml`, `configs/m4_hobr.yaml`; updated `configs/m0_full.yaml` (variant field); removed superseded `scripts/train_m0.py`.
  - CPU sanity check on laptop: all 5 variants ran (exit 0) with tiny synthetic data; checkpoint/resume ok; routing stats recorded; threshold updating confirmed (b_th moved from -5.0 toward -5.06 with frac_global=1.0 initially — progressive masking behavior as designed).
- **Notes:** Sanity check used synthetic random tokens only (no claims). Real runs happen on lab PC.
- **Next step:** User runs M1-M4 on Lab PC via `scripts/train_model.py`; collect results and routing stats; then Week 2/3 run matrix.

### 2026-12-05 12:17:52 +06:00 — Laptop: fix router threshold bug + verify routing converges

- **Machine:** Laptop (CPU sanity check only).
- **Bug found (from lab m3/m4 results):** adaptive threshold update sign was backwards, so `frac_global` stayed 1.0 and `b_th` decreased below 0 forever (threshold below 0 can never reduce selection since p in (0,1)).
- **Fix:** `b_th += gamma * sign(frac - rho)` (raise threshold when too many global tokens); configs m3/m4: `threshold_init: -1.0`, `threshold_gamma: 0.02`. Also averaged routing stats across all eval batches instead of last batch only.
- **CPU verification (synthetic data, 300 steps):** fusion `frac_global=0.220`, `b_th=0.66`; hobr `frac_global=0.209`, `b_th=0.66` — both near target rho=0.2. Loss decreasing, checkpoint/resume ok.
- **Next step:** User reruns m3/m4 on Lab PC; compare final ppl + routing stats across M0-M4.

### 2026-12-05 12:22:21 +06:00 — Lab PC: M0-M4 pilot results (500 steps)

- **Machine:** Lab PC, git 5145d40.
- **Results (eval ppl):** M0 full 6.227; M1 local 5.470; M2 fixed 5.515; M3 fusion 5.286 (frac_global 0.187, b_th 0.267); M4 hobr 6.114 (frac_global 0.314, b_th 0.573; layer-0 frac=1.0 collapse).
- **Throughput:** M1 ~103.5k tok/s, M2 ~103.1k, M3 ~44.7k, M4 ~64.9k (naive two-branch compute; no speedup claim).
- **Honest notes:** pilot scale (500 steps, 1 seed, char-level). Fusion best quality; HOBR ≈ full, needs tuning; HOBR layer-0 collapse flagged.
- **Evidence:** `docs/worklog/evidence/2026-12-05_lab_session1/m{1,2,3,4}_*.json`; report `reports/pilot_2026-12-05.md`.
- **Next step:** decide run matrix for longer runs (2000 steps, 2 seeds); diagnose HOBR layer-0; log per-layer gate_mean (added in this commit).

### 2026-12-05 13:00:00 +06:00 (approx) — Laptop: docs audit + gate budget regularization (D017)

- **Machine:** Laptop (CPU sanity check only).
- **Docs audit:** work log and evidence folder current; updated stale governance docs: `decision_log.md` (added D012-D017), `open_questions.md` (Q003/Q004/Q007/Q008/Q009/Q014 answered; added Q016 HOBR layer-0, Q017 dataset), `roadmap.md` (statuses/checkboxes); saved missing M0 v2 evidence (`docs/worklog/evidence/2026-12-05_lab_session1/m0_full_result_v2.json`).
- **Change (D017):** added gate budget regularization `lambda*(mean(p)-rho)^2` (`gate_budget_weight: 0.5` for m3/m4) to counter HOBR layer-0 gate saturation; `Block.forward` now returns gate aux tensor; training logs `gate_loss`.
- **CPU sanity (synthetic, 300 steps, 2 layers):** fusion frac_global 0.189, gate_mean 0.213; hobr frac_global 0.238, gate_mean 0.214; all 5 variants exit 0.
- **Next step:** User pulls and reruns m3/m4 on Lab PC; verify HOBR per-layer frac_global no longer collapses at layer 0.

### 2026-12-05 13:10:00 +06:00 (approx) — Laptop: switch routed models to top-k selection (D018)

- **Machine:** Laptop (CPU sanity check only).
- **Lab v3 results analyzed:** m3 fusion v3 ppl 5.288 (stable, per-layer frac ~0.13-0.20); m4 hobr v3 ppl 7.636 — WORSE than v2 (6.114), with layers 0-1 gate_mean ≈ 0.003-0.006 and frac_global 1.0 at eval. Root cause: threshold ratchet instability (gate collapse -> threshold ratchets negative -> eval selection flips to all-global).
- **Fix (D018):** `selection: topk` — select exactly k = round(rho*B*T) tokens by gate score per layer; frac == rho by construction; threshold mode kept as ablation option. b_th logged as the k-th largest gate score.
- **CPU sanity (synthetic, 300 steps):** all 5 variants exit 0; fusion/hobr frac_global exactly 0.203125 (=13/64); gate_mean ~0.47-0.54.
- **Next step:** User reruns m3/m4 on Lab PC; expect exact frac 0.2 per layer and stable ppl.

### 2026-12-05 13:15:00 +06:00 (approx) — Lab PC: top-k v4 results (stable routers)

- **Machine:** Lab PC, git 1390bda.
- **Results (eval ppl):** M3 fusion top-k 5.403 (frac exactly 0.2/layer; gate_mean layers [0.095,0.097,0.095,0.186,0.240,0.102]); M4 HOBR top-k 5.601 (frac exactly 0.2/layer; gate_mean [0.431,0.394,0.169,0.364,0.459,0.454]). Both stable, loss decreasing, checkpoints ok.
- **Meaning:** Top-k fixed the instability. HOBR improved 7.64 (v3) -> 5.60 (v4) and now beats full attention (6.23) at 20% global budget; fusion remains best (5.40). Early layers route less globally (low gate scores) in fusion.
- **Evidence:** `docs/worklog/evidence/2026-12-05_lab_session1/m{3,4}_*_v4.json`; `reports/pilot_2026-12-05.md` updated (v4 table + version history).
- **Next step:** Longer run matrix (2000 steps x 2 seeds, M0/M1/M3/M4) on Lab PC.

### 2026-12-05 13:40:00 +06:00 (approx) — Lab PC: 2000-step x 2-seed comparison

- **Machine:** Lab PC, git d391825.
- **Results (mean ppl over 2 seeds):** M0 full 3.584 (3.562/3.607); M1 local 3.477 (3.436/3.518); M3 fusion 3.476 (3.431/3.521); M4 hobr 3.536 (3.510/3.563). All frac=0.2 exact for routed models.
- **Routing patterns:** fusion gate means moderate ([0.07-0.17]); hobr layers 0-2 near-zero gate score (top-k picks 20% without learned signal there), layers 3-5 confident (0.38-0.82).
- **Honest read:** task (char WT2, seq 256) is too easy — all variants converge close; full is worst; routers match local-only; router value not yet demonstrated. No significance claims (n=2).
- **Evidence:** `docs/worklog/evidence/2026-12-05_lab_session1/long_matrix_2000x2.json`; `reports/pilot_2026-12-05.md` updated.
- **Next step:** harder/longer-range task where global attention matters: (a) seq 512/1024 runs, or (b) synthetic associative-recall task. Awaiting user decision.

### 2026-12-05 13:55:00 +06:00 (approx) — Laptop: assoc-recall task + seq-512 support (D019)

- **Machine:** Laptop (CPU sanity only).
- **Actions:** added `--seq-len`/`--batch-size` overrides to `train_model.py`; created `scripts/prepare_assoc.py` (MQAR-style data: n pairs + queries, unique keys, vocab/meta/pt files), `scripts/train_assoc.py` (answer-only CE loss, answer-position accuracy, tqdm, checkpoint, routing stats), `configs/assoc_{full,local,fusion,hobr}.yaml` (4 layers d=128, seq 160, window 32, rho 0.2 top-k, 2000 steps).
- **CPU sanity (8 pairs/4 queries, 4L d=128, 2000 steps, seed 1):** full acc 0.778; local acc 0.181 (chance 0.125 — fails); fusion acc 0.403; hobr acc 0.872. HOBR recovers recall best at 20% global budget. Sanity only — single seed, tiny task.
- **Next step:** Lab PC: (A) seq-512 WT2 matrix, (B) assoc-rec 4-model run with real task size (64 pairs/16 queries).

### 2026-12-05 14:30:00 +06:00 (approx) — Lab PC: seq-512 WT2 results + assoc-prep fix

- **Machine:** Lab PC, git 8f83261.
- **Seq-512 results (2000 steps, seed 42):** full 3.585; local 3.380; fusion 3.294; hobr 3.343. Routers (20% global) now BEAT local-only and full. HOBR gate pattern: layers 0-2 near-zero, layer 4 high (0.80). Peak VRAM: full/local 3.5GB, fusion 5.7GB, hobr 5.8GB.
- **Error found:** `prepare_assoc.py` default n_keys=8 with n_pairs=64 -> ValueError (unique keys required). Fixed defaults to n_keys=64, n_values=16 (chance acc 1/16).
- **Evidence:** `docs/worklog/evidence/2026-12-05_lab_session1/seq512_s42.json`.
- **Next step:** User reruns `prepare_assoc.py` and the 4 assoc training runs on Lab PC.

### 2026-12-05 14:45:00 +06:00 (approx) — Laptop: assoc task too hard at 2000 steps; scale up training

- **Lab assoc results (2000 steps, 64 keys/16 values):** ALL variants near chance (full 0.087, local 0.090, fusion 0.088, hobr 0.086; chance 0.0625). Train loss below chance but eval loss above chance (memorization, no generalization). Task needs more training/data.
- **Change:** assoc configs steps 2000 -> 8000, eval_every 500; prepare_assoc defaults n_train 20000 / n_valid 2000 / n_test 2000. Aggregation bug ruled out (4 layers -> 4 entries verified locally).
- **Fallback if still failing:** regenerate with `--n-pairs 32 --n-keys 32` (easier) or larger model.
- **Next step:** Lab rerun of prepare_assoc + 4 assoc runs (~4-7 min each).

### 2026-12-05 15:00:00 +06:00 (approx) — Laptop: routers fail MQAR at fixed budget; add progressive budget annealing

- **Lab assoc v2 results (8000 steps, fixed rho=0.2 from step 0):** full acc 1.0 (solves); local acc 0.079 (chance 0.0625, fails); fusion acc 0.087; hobr acc 0.089 — BOTH ROUTERS FAIL to recover recall. Honest negative result.
- **Root cause analysis:** with a hard 20% top-k budget from step 0, the gate gets gradients only for already-selected tokens (fusion: no gradient to unselected tokens; HOBR: weak/saturated signal). The router never discovers that queries need global attention. LoGo avoids this via progressive masking (start 100% global, tighten budget during training).
- **Fix (D020):** progressive budget annealing — `budget_at(step)` linear from `rho_start` (1.0) to `rho` (0.2) over `rho_anneal_frac` (0.5) of steps; `model(x, budget=...)`; eval always at final rho. Enabled in `assoc_fusion.yaml`/`assoc_hobr.yaml`; WT2 m3/m4 configs unchanged (default = fixed budget) to keep the WT2 series comparable.
- **CPU check:** code runs (32-pair task, fusion 1500 steps on CPU: still near chance — CPU run too short to be conclusive; not evidence either way).
- **Next step:** Lab rerun assoc fusion/hobr (v3) with annealing; full/local results stand (1.0 / 0.079).

### 2026-12-07 04:29:58 +06:00 — Lab PC: annealing works — routers solve MQAR at 20% budget

- **Machine:** Lab PC, git 074ddcc.
- **Assoc v3 results (8000 steps, annealing rho 1.0->0.2 over first 50%):** fusion acc 0.9824; hobr acc 0.9996. Baselines: full 1.0, local 0.079. HOBR matches full attention at 20% global budget; local-only fails. Decisive positive evidence for the routing hypothesis.
- **Gate patterns:** hobr per-layer gate_mean [0.57, 0.98, 0.95, 0.97] — confident routing in upper layers; fusion [0.48, 0.68, 0.48, ~0.77].
- **Code:** added full test-split evaluation to train_assoc.py (`final_test_acc` etc.) for the final matrix.
- **Evidence:** `docs/worklog/evidence/2026-12-07_lab_session2/assoc_{fusion,hobr}_s42_v3.json`.
- **Next step:** seed-43 assoc matrix (4 models) on Lab PC; then seq-512 WT2 seed 43.

### 2026-12-07 05:36:27 +06:00 — Lab PC: 2-seed matrices complete (assoc + seq-512)

- **Machine:** Lab PC, git f869d9e.
- **Assoc (8000 steps, test acc):** full 1.0/0.99997 (s42/s43); local 0.079/0.084 (chance 0.0625); fusion 0.982/0.822; hobr 0.9996/0.998. HOBR matches full at 20% budget. Fusion more seed-variant.
- **WT2 seq-512 (2000 steps, mean ppl over 2 seeds):** full 3.619; local 3.377; fusion 3.305; hobr 3.347. Consistent ordering fusion < hobr < local < full in both seeds.
- **Evidence:** `docs/worklog/evidence/2026-12-07_lab_session2/{assoc_s43,seq512_s43,assoc_*_s42_v3}.json`; consolidated report `reports/results_2026-12-07.md`.
- **Next step:** optional 3rd seed; home PC smoke (pending); per-layer budget ablation; final write-up.

### 2026-12-07 06:00:00 +06:00 (approx) — Laptop: prepare main-run package

- **Machine:** Laptop (authoring + CPU sanity only).
- **Actions:** added full test-split evaluation to `train_model.py` (`final_test_loss`/`final_test_ppl`, CPU-verified); created `configs/main_wt2_{full,local,fusion,hobr}.yaml` (seq 512, 20000 steps, eval_every 500; fusion/hobr with top-k + annealing rho 1.0->0.2 over first 25% of steps); created `docs/runbooks/main_run_lab.md` (3-day plan: WT2 3 seeds x 4 models ~5.9 hrs/seed; assoc 3 seeds x 4 models ~22 min/seed).
- **Next step:** User runs Day 1 on Lab PC (WT2 seed 42 x 4 models + assoc seed 42 x 4 if time).

### 2026-12-07 12:00:00 +06:00 (approx) — Laptop: one-command matrix runner + crash-safe checkpoints

- **Machine:** Laptop (authoring + CPU verification only).
- **Added (user request):** `scripts/run_matrix.py` (chains a YAML plan's runs sequentially; skips finished result.json; auto-appends `--resume` when `checkpoints/last.pt` exists; streams + saves `console.log`; writes `FAILED.txt` and continues on failure; prints OK/SKIPPED/FAILED summary). Plans: `configs/plan_day{1,2,3}.yaml` (seeds 42/43/44 x 8 runs).
- **Crash failsafe:** both training scripts now save an atomic checkpoint `checkpoints/last.pt` every `ckpt_every` (1000) steps and support `--resume` (restores model+optimizer+losses+first_loss; tqdm starts at resume step). Atomic via temp-file + replace so a crash mid-save never corrupts a checkpoint.
- **Verified on CPU:** resume test (10 steps -> resume -> 20 steps, first_loss preserved); matrix runner SKIP/OK/FAILED logic.
- **Next step:** User runs `python scripts\run_matrix.py --plan configs\plan_day1.yaml --machine-id lab_pc` on Lab PC.

### 2026-12-07 12:30:00 +06:00 (approx) — Laptop: WT103 word-level upgrade package (D021)

- **Machine:** Laptop (authoring + CPU verification only).
- **User decision:** ~1 week of lab time for the main run; upgrade dataset/model.
- **Added:** `scripts/prepare_wt103.py` (downloads wikitext-103-v1.zip 181MB, top-30k word vocab from train, 0=<unk>, writes train/valid/test.pt + vocab.json + meta.json); `configs/main_wt103_{full,local,fusion,hobr}.yaml` (6L d=384 n_heads 6 d_ff 1536, seq 512 batch 32, 20000 steps, routers top-k 0.2 + annealing 25%); `configs/plan_wt103_s{42,43,44}.yaml`; `make_batches` guard for too-small data.
- **Verified on CPU:** full pipeline (download-skip -> vocab -> tokenize -> train with test eval) on tiny fake data, exit 0.
- **Next step:** Lab PC: pull, run `prepare_wt103.py`, then 100-step probe of full and fusion configs to measure step/s + VRAM before starting `plan_wt103_s42`.

### 2026-12-07 13:00:00 +06:00 (approx) — Laptop: fix WT103 mirror + CSV parsing

- **Issues found:** original S3 URL returns 301 (no Location); fast.ai mirror tgz contains single-column CSVs (title header + paragraph in one field), long fields exceed csv limit, no valid split.
- **Fixes:** URL -> `https://s3.amazonaws.com/fast-ai-nlp/wikitext-103.tgz`; parse with csv module + `field_size_limit(2**31-1)`; strip `= Title =` lines; carve valid split (1.5% of train paragraphs, seeded); added `--max-paragraphs` for testing.
- **Verified on laptop with real archive subset (2000 paragraphs):** vocab/tokenize/splits/unk-rate all correct.
- **Next step:** Lab PC: pull, `prepare_wt103.py`, probe, then `plan_wt103_s42`.

### 2026-12-07 13:30:00 +06:00 (approx) — Laptop: fix <unk> vocab bug + size main config from measured speed

- **Lab probe findings:** (1) vocab bug — literal `<unk>` is among top words in the archive, overwrote id 0 in vocab.json, shrinking vocab to 30000 keys while token ids reach 30000 -> CUDA device-side assert (embedding index OOB). Fix: `counter.pop("<unk>")` before most_common. (2) d=384 measured 2.21 s/step (~12 h per 20000-step run) — too slow for the week.
- **Fix:** main_wt103 configs switched to the measured-fast body: d_model 256 / 4 heads / d_ff 1024 (5.1 step/s full, 3.0 fusion at seq 512) — ~67 min full / ~113 min fusion per 20000 steps; 3 seeds fit ~3 days. Also `tar.extractall(filter="data")`.
- **Next step:** Lab: pull, RERUN prepare_wt103.py (regenerates fixed vocab), then `plan_wt103_s42` (no probe needed — speeds already measured).

### 2026-12-07 14:00:00 +06:00 (approx) — Laptop: 10-day main-run package (D022)

- **Machine:** Laptop (authoring + verification only).
- **User:** has ~10 lab days.
- **Added:** `scripts/prepare_pg19.py` (list books via anonymous GCS XML API, download first N, strip Gutenberg headers, tokenize with SHARED WT103 vocab, disjoint book-level splits; verified end-to-end with 4 books); `configs/main_wt103_fixed.yaml` (M2); `configs/main_pg19_{full,local,fixed,fusion,hobr}.yaml` (10k steps); plans: wt103_s42-45 (5 models), pg19_s42-44 (5 models), wt103_s1024 (4 models, 10k steps, seq 1024), assoc_s44; runbook `docs/runbooks/main_run_lab.md` rewritten with the 10-day schedule.
- **Schedule:** ~4.5 days WT103 (4 seeds), ~1.7 days PG19 (3 seeds), ~1 day seq-1024, ~20 min assoc s44, ~2 days buffer.
- **Next step:** Lab PC Day 1: pull, rerun `prepare_wt103.py`, then `run_matrix.py --plan plan_wt103_s42`.

### 2026-12-07 14:30:00 +06:00 (approx) — Laptop: 15-day plan implemented (D023)

- **Machine:** Laptop (authoring + verification only).
- **Plan approved:** `~/.commandcode/plans/adalog-15-day-main-run.md`.
- **Changes:** `prepare_pg19.py` default n-books 6000 (PG19-large ~300M words); `main_pg19_*` steps 20000 (parity with WT103); new plans `plan_wt103_s46/s47`, `plan_wt103_s1024_s43`, scale8 configs + `plan_scale8_s42`; runbook rewritten for 15 days.
- **Verified on laptop:** all 16 plan YAMLs parse; 8-layer HOBR CPU smoke trains (status ok, frac 0.203125).
- **Next step:** Lab PC Day 1: pull, `prepare_wt103.py`, `run_matrix.py --plan plan_wt103_s42`.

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

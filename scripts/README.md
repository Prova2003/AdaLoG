# Scripts

Reproducible command-line scripts for AdaLoG.

## Run only on lab/home PC (never the CPU-only laptop for GPU work)

## Current scripts

- `env_check.py` — record machine/torch/CUDA info + pip freeze (`--machine-id`, `--out-dir`)
- `prepare_data.py` — download WikiText-2 and build char-level tokenized tensors
- `train_model.py` — train any M0-M4 variant (`--config configs/mX_*.yaml`); tqdm progress, eval ppl, routing stats, checkpoint/resume, throughput/VRAM logging
- `smoke_toy_train.py` — Week-1 gate: tiny causal LM on synthetic tokens; train, eval, checkpoint, resume
- `collect_hardware.ps1` — hardware/software report (PowerShell)

## Planned

- `eval.py` — separate evaluation entrypoint
- `analyze_routing.py` — routing metrics/plots

## Model variants (configs)

- `configs/m0_full.yaml` — M0 full causal (baseline)
- `configs/m1_local.yaml` — M1 sliding window (baseline)
- `configs/m2_fixed.yaml` — M2 fixed local/global pattern (baseline)
- `configs/m3_fusion.yaml` — M3 LoGo-style fusion router
- `configs/m4_hobr.yaml` — M4 hard one-branch routing (main hypothesis)

All scripts should log config, seed, git commit, and output paths. See `docs/runbooks/` for per-PC instructions.

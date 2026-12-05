# Scripts

Reproducible command-line scripts for AdaLoG.

## Run only on lab/home PC (never the CPU-only laptop for GPU work)

## Current scripts

- `env_check.py` — record machine/torch/CUDA info + pip freeze (`--machine-id`, `--out-dir`)
- `smoke_toy_train.py` — Week-1 gate: tiny causal LM on synthetic tokens; train, eval, checkpoint, resume
- `collect_hardware.ps1` — hardware/software report (PowerShell)

## Planned

- `prepare_data.py` — download/preprocess/split dataset
- `train.py` — training entrypoint
- `eval.py` — evaluation entrypoint
- `analyze_routing.py` — routing metrics/plots

All scripts should log config, seed, git commit, and output paths. See `docs/runbooks/` for per-PC instructions.

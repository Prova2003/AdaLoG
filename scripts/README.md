# Scripts

Reproducible command-line scripts. Run project/training scripts on **Lab/Home PC** (laptop is authoring only).

## Core

- `env_check.py` - record machine/torch/CUDA + pip freeze (`--machine-id`, `--out-dir`).
- `smoke_toy_train.py` - tiny end-to-end gate: train, eval, checkpoint, resume.
- `prepare_data.py` - download WikiText-2 raw and build char-level tensors (`data/processed/wikitext2-char/`).
- `prepare_wt103.py` - download/tokenize WikiText-103 word-level (30k vocab) to `data/processed/wikitext-103-word/` (fast.ai mirror; robust CSV/tar parsing).
- `prepare_pg19.py` - download a PG19 book subset from the deepmind-gutenberg GCS bucket and tokenize with the shared WT103 vocab to `data/processed/pg19-word/` (`--n-books`, default 6000).
- `prepare_assoc.py` - generate synthetic associative-recall (MQAR-style) dataset to `data/processed/assoc-rec/`.
- `train_model.py` - train any M0-M4 LM variant (`--config`, `--out-dir`, `--machine-id`; supports `--resume`, `--seed/--steps/--seq-len/--batch-size` overrides). Logs tqdm, eval/test ppl, routing stats, throughput/VRAM; saves atomic `checkpoints/last.pt` every `ckpt_every` + result.json.
- `train_assoc.py` - same for the associative-recall task (reports answer-position accuracy + test metrics).
- `run_matrix.py` - sequentially runs a YAML plan (`--plan configs/plan_*.yaml --machine-id ...`): skips runs with existing result, auto-resumes runs with `checkpoints/last.pt`, streams console to `console.log`, writes FAILED.txt on error, prints a summary. **Crash-safe / resumable** - rerun the same command.

## Typical usage

```powershell
python scripts/prepare_wt103.py
python scripts/run_matrix.py --plan configs/plan_wt103_s42.yaml --machine-id lab_pc
```

All scripts log config, seed, git commit, and output paths. See `docs/runbooks/` for per-machine commands.

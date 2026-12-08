# Configs

YAML experiment configs + run-matrix plans. Configs are the reproducible definition of every run.

## Naming

- `m0_full.yaml` .. `m4_hobr.yaml` - pilot (WikiText-2 char, seq 256).
- `main_wt103_{full,local,fixed,fusion,hobr}.yaml` - main WT103 word-level (seq 512, 20k steps).
- `main_pg19_{full,local,fixed,fusion,hobr}.yaml` - PG19-large books (shared WT103 vocab, seq 512, 20k steps).
- `main_scale8_{full,local,fusion,hobr}.yaml` - 8-layer depth check (seq 512, 10k steps).
- `assoc_{full,local,fusion,hobr}.yaml` - associative-recall (MQAR-style, seq 160, 8k steps).
- `plan_*.yaml` - matrix plans consumed by `scripts/run_matrix.py` (list of runs with script/config/out_dir/args).

## Key fields

- `experiment`: name, seed, notes.
- `model`: variant (full/local/fixed/fusion/hobr), d_model/n_heads/n_layers/d_ff/max_len/window/dropout; router: rho, rho_start, rho_anneal_frac, selection=topk.
- `training`: seq_len, batch_size, steps, eval_every, ckpt_every, lr, weight_decay, device.
- `data`: processed_dir (points at `data/processed/<dataset>/`).

Plans (`plan_*.yaml`) set `--seed`/overrides via `args` and pin the Lab out_dir (`E:/AdaLoG/runs/...`).

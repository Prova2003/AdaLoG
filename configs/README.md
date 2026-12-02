# Configs

Store experiment configuration files here (YAML/JSON/TOML).

## Naming

`<date>_<model>_<dataset>_<seq>_<seed>.yaml`

Example: `2026-12-05_m4-hobr_tinystories_seq512_seed42.yaml`

## Required fields

- experiment id, date, git commit
- machine id
- dataset name/version/split
- tokenizer
- model variant and architecture params
- router/budget params
- training params (lr, batch, steps, optimizer, scheduler)
- eval params
- checkpoint/log paths
- seed

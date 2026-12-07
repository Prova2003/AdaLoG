# Main Run — Lab PC Runbook

**Machine:** Lab PC (RTX 3060 12 GB), venv `E:\AdaLoG\.venv`, repo `E:\AdaLoG\AdaLoG`.
**Constraint:** no overnight runs. Run each command, watch the tqdm bar, paste the `TRAIN RESULT` / `ASSOC RESULT` block.

## Start of session

```powershell
cd E:\AdaLoG\AdaLoG
```
```powershell
E:\AdaLoG\.venv\Scripts\Activate.ps1
```
```powershell
git pull
```

## Matrix overview

| Task | Configs | Steps | Seeds | Models | Est. time |
|---|---|---|---|---|---|
| WT2 seq 512 (main) | `configs/main_wt2_*.yaml` | 20000 | 42, 43, 44 | full, local, fusion, hobr | ~65-113 min per run |
| Assoc recall | `configs/assoc_*.yaml` | 8000 | 42, 43, 44 | full, local, fusion, hobr | ~4-8 min per run |

WT2 per-seed total ≈ 5.9 hrs (full 65m, local 65m, fusion 113m, hobr 110m).
Assoc per-seed total ≈ 22 min.

## Day 1 — WT2 seed 42 + assoc seed 42

```powershell
python scripts\train_model.py --machine-id lab_pc --config configs\main_wt2_full.yaml --out-dir E:\AdaLoG\runs\main\wt2_full_s42 --seed 42
```
```powershell
python scripts\train_model.py --machine-id lab_pc --config configs\main_wt2_local.yaml --out-dir E:\AdaLoG\runs\main\wt2_local_s42 --seed 42
```
```powershell
python scripts\train_model.py --machine-id lab_pc --config configs\main_wt2_fusion.yaml --out-dir E:\AdaLoG\runs\main\wt2_fusion_s42 --seed 42
```
```powershell
python scripts\train_model.py --machine-id lab_pc --config configs\main_wt2_hobr.yaml --out-dir E:\AdaLoG\runs\main\wt2_hobr_s42 --seed 42
```
If time remains:
```powershell
python scripts\train_assoc.py --machine-id lab_pc --config configs\assoc_full.yaml --out-dir E:\AdaLoG\runs\main\assoc_full_s42 --seed 42
```
```powershell
python scripts\train_assoc.py --machine-id lab_pc --config configs\assoc_local.yaml --out-dir E:\AdaLoG\runs\main\assoc_local_s42 --seed 42
```
```powershell
python scripts\train_assoc.py --machine-id lab_pc --config configs\assoc_fusion.yaml --out-dir E:\AdaLoG\runs\main\assoc_fusion_s42 --seed 42
```
```powershell
python scripts\train_assoc.py --machine-id lab_pc --config configs\assoc_hobr.yaml --out-dir E:\AdaLoG\runs\main\assoc_hobr_s42 --seed 42
```

## Day 2 — WT2 seed 43 + assoc seed 43

```powershell
python scripts\train_model.py --machine-id lab_pc --config configs\main_wt2_full.yaml --out-dir E:\AdaLoG\runs\main\wt2_full_s43 --seed 43
```
```powershell
python scripts\train_model.py --machine-id lab_pc --config configs\main_wt2_local.yaml --out-dir E:\AdaLoG\runs\main\wt2_local_s43 --seed 43
```
```powershell
python scripts\train_model.py --machine-id lab_pc --config configs\main_wt2_fusion.yaml --out-dir E:\AdaLoG\runs\main\wt2_fusion_s43 --seed 43
```
```powershell
python scripts\train_model.py --machine-id lab_pc --config configs\main_wt2_hobr.yaml --out-dir E:\AdaLoG\runs\main\wt2_hobr_s43 --seed 43
```
```powershell
python scripts\train_assoc.py --machine-id lab_pc --config configs\assoc_full.yaml --out-dir E:\AdaLoG\runs\main\assoc_full_s43 --seed 43
```
```powershell
python scripts\train_assoc.py --machine-id lab_pc --config configs\assoc_local.yaml --out-dir E:\AdaLoG\runs\main\assoc_local_s43 --seed 43
```
```powershell
python scripts\train_assoc.py --machine-id lab_pc --config configs\assoc_fusion.yaml --out-dir E:\AdaLoG\runs\main\assoc_fusion_s43 --seed 43
```
```powershell
python scripts\train_assoc.py --machine-id lab_pc --config configs\assoc_hobr.yaml --out-dir E:\AdaLoG\runs\main\assoc_hobr_s43 --seed 43
```

## Day 3 — WT2 seed 44 + assoc seed 44

Same commands as Day 2 with `--seed 44` and `s44` in out-dir names.

## Expected outcomes (from pilot, 2000-step scale)

- WT2 seq 512 ordering per seed: fusion < hobr < local < full (ppl).
- Assoc: full ~1.0, local ~0.08 (chance 0.0625), fusion 0.82-0.98, hobr ~0.999 at 20% budget.
- `frac_global` must be exactly 0.2 per layer for routed models.
- New: `final_test_ppl` (WT2) and `final_test_acc` (assoc) reported.

## After each day

Paste the RESULT blocks; assistant records evidence in `docs/worklog/evidence/` and updates `reports/results_2026-12-07.md`.

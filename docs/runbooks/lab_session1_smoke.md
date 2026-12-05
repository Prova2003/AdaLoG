# Runbook: Lab PC Session 1 — env check + smoke test

**Machine:** Lab PC (`E:\AdaLoG\AdaLoG` repo, venv `E:\AdaLoG\.venv`, RTX 3060 12 GB)
**Purpose:** Verify Week-1 gate (train + checkpoint + resume plumbing) on the main GPU machine.

## 1. Sync repo

```powershell
cd E:\AdaLoG\AdaLoG
git pull
```

## 2. Activate venv

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
E:\AdaLoG\.venv\Scripts\Activate.ps1
python -c "import sys; print(sys.executable)"
```

## 3. Environment check (writes evidence to runs dir)

```powershell
cd E:\AdaLoG\AdaLoG
python scripts/env_check.py --machine-id lab_pc --out-dir E:\AdaLoG\runs\env_check_2026-12-05
```

## 4. Smoke test (synthetic data)

```powershell
python scripts/smoke_toy_train.py --machine-id lab_pc --config configs\smoke_toy.yaml --out-dir E:\AdaLoG\runs\smoke_2026-12-05
```

Check output: `result.json` in the out-dir should show `status: ok`, `checkpoint_exists: true`, `resume_loss_matches: true`.

## 5. Copy small evidence into repo and push

```powershell
New-Item -ItemType Directory -Force docs\worklog\evidence\2026-12-05_lab_session1 | Out-Null
Copy-Item E:\AdaLoG\runs\env_check_2026-12-05\env_check.json docs\worklog\evidence\2026-12-05_lab_session1\env_check.json
Copy-Item E:\AdaLoG\runs\env_check_2026-12-05\pip_freeze.txt docs\worklog\evidence\2026-12-05_lab_session1\pip_freeze.txt
Copy-Item E:\AdaLoG\runs\smoke_2026-12-05\result.json docs\worklog\evidence\2026-12-05_lab_session1\smoke_result.json
git add docs\worklog\evidence\2026-12-05_lab_session1
git commit -m "Add lab session 1 smoke-test evidence"
git push
```

Do NOT commit checkpoints (`*.pt`) or large run outputs — only the small JSON/txt evidence.

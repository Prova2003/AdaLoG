# Runbook: Home PC Session 1 — env check + smoke test (small-verify only)

**Machine:** Home PC (`H:\AdaLoG\AdaLoG` repo, venv `H:\AdaLoG\.venv`, GTX 1660 6 GB)
**Purpose:** Confirm the same plumbing works on the secondary machine. No main runs here.

## 1. Sync repo

```powershell
cd H:\AdaLoG\AdaLoG
git pull
```

## 2. Activate venv

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
H:\AdaLoG\.venv\Scripts\Activate.ps1
python -c "import sys; print(sys.executable)"
```

## 3. Environment check

```powershell
cd H:\AdaLoG\AdaLoG
python scripts/env_check.py --machine-id home_pc --out-dir H:\AdaLoG\runs\env_check_2026-12-05
```

## 4. Smoke test (synthetic data)

```powershell
python scripts/smoke_toy_train.py --machine-id home_pc --config configs\smoke_toy.yaml --out-dir H:\AdaLoG\runs\smoke_2026-12-05
```

## 5. Copy small evidence into repo and push

```powershell
New-Item -ItemType Directory -Force docs\worklog\evidence\2026-12-05_home_session1 | Out-Null
Copy-Item H:\AdaLoG\runs\env_check_2026-12-05\env_check.json docs\worklog\evidence\2026-12-05_home_session1\env_check.json
Copy-Item H:\AdaLoG\runs\env_check_2026-12-05\pip_freeze.txt docs\worklog\evidence\2026-12-05_home_session1\pip_freeze.txt
Copy-Item H:\AdaLoG\runs\smoke_2026-12-05\result.json docs\worklog\evidence\2026-12-05_home_session1\smoke_result.json
git add docs\worklog\evidence\2026-12-05_home_session1
git commit -m "Add home session 1 smoke-test evidence"
git push
```

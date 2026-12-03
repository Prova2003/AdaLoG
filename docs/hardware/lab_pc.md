# Hardware Report — Lab PC

**Collected:** 2026-12-02 12:06:19 +06:00 (user-reported, run on lab PC)  
**Updated:** 2026-12-03 (torch follow-up + clean venv setup)  
**Collection method:** Individual PowerShell commands run manually on lab PC by user; raw reports saved in `docs/hardware/reports/`  
**Status:** **Verified (core hardware/software)**; **clean Python 3.12 + PyTorch CUDA venv VERIFIED on E:\AdaLoG** (ready for dev/training after project deps are installed)

## System

| Field | Value | Status |
|---|---|---|
| OS | Microsoft Windows 10 Pro | Verified |
| OS version | 10.0.19045 | Verified |
| Build | 19045 | Verified |
| Manufacturer | Gigabyte Technology Co., Ltd. | Verified |
| Model | Z490 UD AC | Verified |
| Total RAM | 34,274,004,992 bytes (~31.92 GB) | Verified |
| CPU | Intel(R) Core(TM) i7-10700 CPU @ 2.90GHz | Verified |
| CPU cores / logical processors | 8 / 16 | Verified |
| Max clock | 2904 MHz | Verified |

## GPU

| Field | Value | Status |
|---|---|---|
| GPU | NVIDIA GeForce RTX 3060 | Verified |
| VRAM | 12288 MiB (12 GB, per nvidia-smi) | Verified |
| WDDM driver model | WDDM (per nvidia-smi) | Verified |
| NVIDIA display driver | 32.0.16.1088 (WMI) / 610.88 (nvidia-smi) | Verified (different reporting formats) |
| CUDA UMD version (nvidia-smi) | 13.3 | Verified |
| GPU temp/power at capture | 40C, P8, 12W / 170W, 444 MiB used | Verified (snapshot) |

## Storage

| Drive | Total | Free | Status |
|---|---:|---:|---|
| C: | 200.04 GB | 31.30 GB | Verified |
| D: | 251.07 GB | 91.17 GB | Verified |
| E: | 251.07 GB | 194.74 GB | Verified |

**Important:** C: has only ~31 GB free. Datasets, checkpoints, and experiment outputs should default to **D:** or **E:**.

## Active Project Environment (VERIFIED 2026-12-03)

**Location:** `E:\AdaLoG\AdaLoG` (repo clone) with venv at `E:\AdaLoG\.venv`  
**Setup method:** clean `venv` (no conda). Raw log: `docs/hardware/reports/lab_pc_env_setup_2026-12-03.txt`; freeze: `docs/hardware/reports/env_lab_venv_2026-12-03.txt`.

| Field | Value | Status |
|---|---|---|
| Python | 3.12.10 (`py -3.12 -m venv .venv`) | Verified |
| pip / setuptools / wheel | pip 26.3, setuptools 84.2.1, wheel 0.48.0 | Verified |
| PyTorch install command | `pip3 install torch torchvision --index-url https://download.pytorch.org/whl/cu132` | Verified (user-run) |
| torch | 2.15.0+cu132 | Verified |
| torchvision | 0.29.2+cu132 | Verified |
| torch CUDA build | 13.2 | Verified |
| CUDA available | True | Verified |
| GPU detected by torch | NVIDIA GeForce RTX 3060 | Verified |
| CUDA tensor smoke test | `x=torch.rand(2,3, device='cuda'); print(x.device, x.sum().item())` -> `cuda:0 2.473562717437744` | Verified |
| Project tooling | numpy 2.5.4, pandas 3.1.2, matplotlib 3.11.2, tqdm 4.70.1, PyYAML 6.0.4, pytest 9.2.0 | Verified (`import ... ok`) |

### Activation (lab PC)

```powershell
cd E:\AdaLoG\AdaLoG
..\.\.venv\Scripts\Activate.ps1
# if needed: Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
python --version
```

> **Note:** The venv was created at `E:\AdaLoG\.venv` (parent of cloned repo) based on the commands run. Activate it with the correct relative path from wherever you work; confirm with `python -c "import sys; print(sys.executable)"`.

## Old/Broken Environment (DO NOT USE)

| Field | Value | Status |
|---|---|---|
| Old active Python | 3.8.5, `C:\Users\User\anaconda3\python.exe` (conda base) | Verified (old) |
| torch (old) | **BROKEN** namespace package import; metadata torch 2.4.1 pypi, torchaudio 0.12.1+cu116, torchvision 0.13.1+cu116; invalid `-orch`/`-pencv-python` distributions | Verified broken |
| Diagnosis | `import torch` gave `<module 'torch' (namespace)>`, `dir(torch)` only namespace attrs; no `__version__`/`cuda` API | Verified |

**Do not train in conda base.** Use `E:\AdaLoG\.venv`.

## Access Constraints (User-reported)

| Constraint | Value | Status |
|---|---|---|
| Available days | 5 days/week | Verified (user-reported) |
| Available hours | 6-7 hours/day | Verified (user-reported) |
| Overnight runs | **Not allowed / not possible** | Verified (user-reported) |
| Lab PC currently accessible | Yes | Verified (user-reported) |

## Role in Project

- **Primary use:** main GPU training runs, throughput measurements, CUDA smoke tests.
- **Constraints:** no overnight runs; checkpoint/resume required every 15-30 minutes.
- **Storage rule:** use D: or E: for datasets/checkpoints; keep C: for OS/env only where possible.
- **Before training:** activate clean venv, confirm `torch.cuda.is_available()`, set checkpoint/output paths to D:/E:, record run config + git commit + seed.

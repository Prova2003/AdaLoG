# Hardware Report — Lab PC

**Collected:** 2026-12-02 12:06:19 +06:00 (user-reported, run on lab PC)  
**Updated:** 2026-12-03 (torch follow-up pasted by user)  
**Collection method:** Individual PowerShell commands run manually on lab PC by user; raw reports saved at `docs/hardware/reports/lab_pc_hw_2026-12-02.txt` and `docs/hardware/reports/lab_pc_torch_followup_2026-12-03.txt`  
**Status:** **Verified (core hardware/software)**; **torch install BROKEN — namespace package only, not usable for training**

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

## Python / ML Environment

| Field | Value | Status |
|---|---|---|
| Active Python | 3.8.5, `C:\Users\User\anaconda3\python.exe` (conda base) | Verified |
| pip | 25.0.1 from `c:\users\user\anaconda3\lib\site-packages\pip` (python 3.8) | Verified |
| Conda base env | Active (`(base)` prompt) | Verified |
| Other Python installs | Python 3.12 (`C:\Users\User\AppData\Local\Programs\Python\Python312\python.exe`), WindowsApps python.exe, `C:\Users\User\AppData\Local\Python\bin\python.exe` | Verified (`where.exe python`) |
| nvcc | CUDA 11.7, V11.7.64, Build cuda_11.7.r11.7/compiler.31294372_0 | Verified |
| torch (metadata) | `pip show torch`: Version 2.4.1, BSD-3, Location `c:\users\user\anaconda3\lib\site-packages`, Requires filelock/fsspec/jinja2/networkx/sympy/typing-extensions | Verified (metadata only) |
| torch (import) | **BROKEN** — `import torch` resolves to namespace module; `dir(torch)` only `['__doc__','__file__','__loader__','__name__','__package__','__path__','__spec__']`; no `__version__`, no CUDA API | Verified broken |
| torchaudio (conda list) | 0.12.1+cu116 (pypi) | Metadata present; runtime unverified |
| torchvision (conda list) | 0.13.1+cu116 (pypi) | Metadata present; runtime unverified |
| pip warnings | `Ignoring invalid distribution -orch`; `Ignoring invalid distribution -pencv-python` in site-packages | Verified |

## Torch Diagnosis (2026-12-03 follow-up)

Commands/results:

```powershell
python -c "import torch; print(torch)"
# <module 'torch' (namespace)>

python -c "import torch; print(getattr(torch,'__file__',None))"
# (user previously ran with NONE typo; namespace-module dir indicates __file__ is None)

python -c "import torch; print(dir(torch)[:40])"
# ['__doc__', '__file__', '__loader__', '__name__', '__package__', '__path__', '__spec__']

pip show torch
# Name: torch, Version: 2.4.1, Location: c:\users\user\anaconda3\lib\site-packages
# WARNING: Ignoring invalid distribution -orch ...
# WARNING: Ignoring invalid distribution -pencv-python ...

conda list torch
# torch 2.4.1 pypi_0 pypi
# torchaudio 0.12.1+cu116 pypi_0 pypi
# torchvision 0.13.1+cu116 pypi_0 pypi
# efficientnet-pytorch 0.7.1, googlenet-pytorch 0.3.0, resnet-pytorch 0.2.0, torchsummary 1.5.1
```

**Diagnosis (evidence-based):** PyTorch package metadata exists (pip reports torch 2.4.1 installed in conda base site-packages), but the imported `torch` module is a **namespace package** with no normal attributes (`__version__`, `cuda`, `nn`, `tensor`, etc.). This means the installation is corrupted/incomplete or shadowed in a way that leaves a namespace package import. The environment also has invalid distributions (`-orch`, `-pencv-python`) suggesting interrupted pip uninstall/install operations.

**Implication:** **Do not use this environment for training.** CUDA readiness is unknown/broken. The presence of `torchvision 0.13.1+cu116` and `torchaudio 0.12.1+cu116` alongside `torch 2.4.1` also indicates a mismatched/fragile package set.

## Recommended Cleanup (to run manually on lab PC, one command at a time)

> **Do not blindly run all at once.** This is the base conda env; be careful. Prefer creating a dedicated project env after backup/confirmation.

1. Inspect the torch package directory:
```powershell
dir C:\Users\User\anaconda3\Lib\site-packages\torch* 
```
```powershell
dir C:\Users\User\anaconda3\Lib\site-packages\*orch* 
```

2. Check for invalid distribution folders:
```powershell
dir C:\Users\User\anaconda3\Lib\site-packages\-orch* 
```
```powershell
dir C:\Users\User\anaconda3\Lib\site-packages\-pencv* 
```

3. After inspection, clean broken distributions and reinstall in a **dedicated env** (recommended) rather than repairing base in-place. Example (adjust versions after deciding):
```powershell
conda create -n adalog python=3.10 -y
```
```powershell
conda activate adalog
```
```powershell
python -m pip install --upgrade pip
```
```powershell
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
```
```powershell
python -c "import torch; print(torch.__version__); print(torch.cuda.is_available()); print(torch.cuda.get_device_name(0))"
```

**Note:** The exact PyTorch/CUDA wheel should be chosen based on compatibility; the command above is a template, not a verified install for this machine. Verify on PyTorch official install selector before running.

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
- **Before training:** repair/recreate ML environment; verify `torch.cuda.is_available()` and a small CUDA tensor op; do not train in current broken base env.

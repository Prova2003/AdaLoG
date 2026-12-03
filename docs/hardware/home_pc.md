# Hardware Report — Home PC

**Collected:** 2026-12-03 10:03:16 +06:00 (user-reported, run on home PC)  
**Collection method:** Individual PowerShell commands run manually on home PC by user; raw report saved at `docs/hardware/reports/home_pc_hw_2026-12-03.txt`  
**Status:** **Verified (core hardware/software)**; **torch not installed in active Python 3.15 environment** (needs setup)

## System

| Field | Value | Status |
|---|---|---|
| OS | Microsoft Windows 10 Pro | Verified |
| OS version | 10.0.19045 | Verified |
| Build | 19045 | Verified |
| Manufacturer | Gigabyte Technology Co., Ltd. | Verified |
| Model | H110M-DS2 | Verified |
| Total RAM | 17,130,000,384 bytes (~15.95 GB) | Verified |
| CPU | Intel(R) Core(TM) i3-7100 CPU @ 3.90GHz | Verified |
| CPU cores / logical processors | 2 / 4 | Verified |
| Max clock | 3900 MHz | Verified |

## GPU

| Field | Value | Status |
|---|---|---|
| GPU | NVIDIA GeForce GTX 1660 | Verified |
| VRAM | 6144 MiB (6 GB, per nvidia-smi) | Verified |
| WDDM driver model | WDDM (per nvidia-smi) | Verified |
| NVIDIA display driver | 32.0.16.2140 (WMI) / 621.40 (nvidia-smi) | Verified (different reporting formats) |
| CUDA UMD version (nvidia-smi) | 13.5 | Verified |
| GPU temp/power at capture | 41C, P0, 22W / 120W, 497 MiB used | Verified (snapshot) |

## Storage

| Drive | Volume | Total | Free | Status |
|---|---|---:|---:|---|
| C: | | 118.59 GB | 14.29 GB | Verified |
| D: | | 131.84 GB | 53.18 GB | Verified |
| G: | New Volume | 122.07 GB | 8.72 GB | Verified |
| H: | | 128.84 GB | 111.50 GB | Verified |
| I: | | 82.67 GB | 46.87 GB | Verified |

**Important:** C: has only ~14 GB free; G: has only ~8.7 GB free. Use a drive with sufficient space for datasets/checkpoints (D:/H:/I: look better candidates, to confirm).

## Python / ML Environment

| Field | Value | Status |
|---|---|---|
| Active Python | 3.15.2 (`C:\Python315\python.exe`) | Verified |
| pip | 26.2.2 from `C:\Python315\Lib\site-packages\pip` (python 3.15) | Verified |
| Other Python installs found | Python 3.12, 3.11, 3.13, WindowsApps python.exe | Verified (`where.exe python`) |
| nvcc | CUDA 13.3, V13.3.33, Build cuda_13.3.r13.3/compiler.37862127_0 | Verified |
| torch (active Python 3.15) | **Not installed** (`ModuleNotFoundError: No module named 'torch'`) | Verified |

## Torch / CUDA Check (active Python 3.15)

Command run:

```powershell
python -c "import torch; print('torch', torch.__version__); print('cuda_available', torch.cuda.is_available()); print('torch_cuda', torch.version.cuda); print('gpu', torch.cuda.get_device_name(0) if torch.cuda.is_available() else None); print('gpu_count', torch.cuda.device_count() if torch.cuda.is_available() else 0)"
```

Result:

```text
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import torch; ...
    ^^^^^^^^^^^^
ModuleNotFoundError: No module named 'torch'
```

**Interpretation:** PyTorch is not installed in the active Python 3.15 environment. Also, Python 3.15 is very new; compatible PyTorch wheels may be unavailable. Before using this PC for ML runs, verify PyTorch support for Python 3.15 or use a supported Python version (3.11/3.12/3.13 are present on the machine but their package state is unverified).

## Known Risks / Notes

- **Python 3.15.2 compatibility risk:** PyTorch/tokenizers/datasets/sentencepiece wheels may not be available for Python 3.15 yet. Verify before depending on this environment.
- **GTX 1660 (6 GB VRAM):** suitable for dev, tiny pilots, debugging, and analysis; main training may be limited by VRAM and speed.
- **2C/4T CPU / ~16 GB RAM:** limits heavy preprocessing and large dataloader workers.
- **Low free space on C: (14.29 GB) and G: (8.72 GB):** avoid storing datasets/checkpoints there.

## Role in Project

- **Primary use:** secondary development, tiny pilots, debugging, evaluation/analysis, writing.
- **Possible use:** small training runs if measured feasible and compatible Python/PyTorch env is set up.
- **Not assumed:** ability to run main experiment matrix until throughput/VRAM measured.

## Follow-up Checks (when setting up ML env)

```powershell
py -3.12 -c "import torch; print(torch.__version__, torch.cuda.is_available())"
```
```powershell
py -3.11 -c "import torch; print(torch.__version__, torch.cuda.is_available())"
```
```powershell
py -3.13 -c "import torch; print(torch.__version__, torch.cuda.is_available())"
```
```powershell
python -c "import sys; print(sys.executable)"
```

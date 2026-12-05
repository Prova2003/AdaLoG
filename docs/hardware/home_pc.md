# Hardware Report — Home PC

**Collected:** 2026-12-03 10:03:16 +06:00 (user-reported, run on home PC)  
**Updated:** 2026-12-05 (clean venv setup reported by user)  
**Collection method:** Individual PowerShell commands run manually on home PC by user; raw reports saved in `docs/hardware/reports/`  
**Status:** **Verified (core hardware/software)**; **clean Python 3.12 + PyTorch CUDA venv VERIFIED on H:\AdaLoG** (CUDA tensor smoke test passed; one info command needs clean rerun)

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

**Important:** C: has only ~14 GB free; G: has only ~8.7 GB free. Use a drive with sufficient space for datasets/checkpoints (H: has ~111 GB free and is the current project location).

## Active Project Environment (VERIFIED 2026-12-05)

**Location:** `H:\AdaLoG\AdaLoG` (repo clone) with venv at `H:\AdaLoG\.venv`  
**Setup method:** clean `venv` (no conda). Raw log: `docs/hardware/reports/home_pc_env_setup_2026-12-05.txt`.

| Field | Value | Status |
|---|---|---|
| Python | 3.12.3 (`py -3.12 -m venv .venv`) | Verified |
| pip / setuptools / wheel | pip 26.3, setuptools 84.2.1, wheel 0.48.0 | Verified |
| PyTorch install command | `pip3 install torch torchvision --index-url https://download.pytorch.org/whl/cu132` | Verified (user-run) |
| torch | 2.15.0+cu132 | Verified |
| torchvision | 0.29.2+cu132 | Verified |
| torch CUDA build | 13.2 | Expected from wheel; confirm with rerun command below |
| CUDA available | **To re-confirm** (command pasted with indentation error) | Needs clean rerun |
| GPU detected by torch | **To re-confirm** (same command) | Needs clean rerun |
| CUDA tensor smoke test | `x=torch.rand(2,3, device='cuda'); print(x.device, x.sum().item())` -> `cuda:0 3.668225049972534` | Verified |
| Project tooling | numpy 2.5.4, pandas 3.1.2, matplotlib 3.11.2, tqdm 4.70.1, PyYAML 6.0.4, pytest 9.2.0 | Verified (`import ... ok`) |

### Activation (home PC)

```powershell
cd H:\AdaLoG\AdaLoG
..\.\.venv\Scripts\Activate.ps1
python -c "import sys; print(sys.executable)"
```

> **Note:** Venv is at `H:\AdaLoG\.venv` (parent of cloned repo). Activate with correct relative path.

### One clean rerun needed (paste output)

The previous info command failed due to a pasted line break/indentation. Run this as one line:

```powershell
python -c "import torch; print('cuda_available', torch.cuda.is_available()); print('torch_cuda', torch.version.cuda); print('gpu', torch.cuda.get_device_name(0) if torch.cuda.is_available() else None)"
```

## Old/Unused Python Environment (not project env)

| Field | Value | Status |
|---|---|---|
| Previous active Python | 3.15.2 (`C:\Python315\python.exe`) | Verified (old) |
| torch in Python 3.15 | Not installed (`ModuleNotFoundError: No module named 'torch'`) | Verified |
| Other Python installs | Python 3.12, 3.11, 3.13, WindowsApps python.exe | Present; package state unverified |

**Do not use Python 3.15 for this project.** Use `H:\AdaLoG\.venv`.

## Known Risks / Notes

- **GTX 1660 (6 GB VRAM):** suitable for dev, tiny pilots, debugging, and analysis; main training may be limited by VRAM and speed.
- **2C/4T CPU / ~16 GB RAM:** limits heavy preprocessing and large dataloader workers.
- **Low free space on C: (14.29 GB) and G: (8.72 GB):** avoid storing datasets/checkpoints there.
- **H: has 111.50 GB free** and currently hosts the project — good default for local project files/checkpoints.

## Role in Project

- **Primary use:** secondary development, tiny pilots, debugging, evaluation/analysis, writing.
- **Possible use:** small training runs if measured feasible.
- **Not assumed:** ability to run main experiment matrix until throughput/VRAM measured.

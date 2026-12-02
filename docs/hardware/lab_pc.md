# Hardware Report — Lab PC

**Collected:** 2026-12-02 12:06:19 +06:00 (user-reported, run on lab PC)  
**Collection method:** Individual PowerShell commands run manually on lab PC by user; raw report saved at `docs/hardware/reports/lab_pc_hw_2026-12-02.txt`  
**Status:** **Verified (core hardware/software)**; **torch install broken/unclear** (needs follow-up)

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
| Python | 3.8.5 | Verified |
| pip | 25.0.1 from `c:\users\user\anaconda3\lib\site-packages\pip` (python 3.8) | Verified |
| Conda base env | Active (`(base)` prompt) | Verified |
| nvcc | CUDA 11.7, V11.7.64, Build cuda_11.7.r11.7/compiler.31294372_0 | Verified |
| torch | **Broken/unclear install** | Needs follow-up |

## Torch Check Result (needs follow-up)

Command run:

```powershell
python -c "import torch; print('torch', torch.__version__); print('cuda_available', torch.cuda.is_available()); print('torch_cuda', torch.version.cuda); print('gpu', torch.cuda.get_device_name(0) if torch.cuda.is_available() else None); print('gpu_count', torch.cuda.device_count() if torch.cuda.is_available() else 0)"
```

Result:

```text
Traceback (most recent call last):
  File "<string>", line 1, in <module>
AttributeError: module 'torch' has no attribute '__version__'
```

**Interpretation:** `import torch` did not immediately fail, but `torch.__version__` is missing. This can indicate a broken/incomplete torch install, a local `torch.py`/`torch` folder shadowing the package, or an unusual environment state. **Do not assume PyTorch CUDA is ready for training.**

### Follow-up commands to run on lab PC

```powershell
python -c "import torch; print(torch); print(getattr(torch,'__file__',None)); print(dir(torch)[:30])"
```
```powershell
python -c "import torch; print(torch.__version__)"
```
```powershell
pip show torch
```
```powershell
conda list torch
```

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
- **Before training:** fix/verify PyTorch CUDA install and run a CUDA smoke test.

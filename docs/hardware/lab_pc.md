# Hardware Report — Lab PC

**Collected:** 2026-12-02 (user-provided report) + partial checks pending  
**Collection method:** User ran `nvidia-smi`, `systeminfo`, `wmic`, `python --version`, `pip --version` on lab PC and pasted output  
**Status:** **Partially verified** (missing torch/cuda/nvcc/disk detail command output)

## System

| Field | Value | Status |
|---|---|---|
| OS | Microsoft Windows 10 Pro | Verified (user report) |
| OS version | 10.0.19045 N/A Build 19045 | Verified (user report) |
| System model | Z490 UD AC | Verified (user report) |
| Total RAM | 32,686 MB (~32 GB) | Verified (user report) |
| CPU | Intel(R) Core(TM) i7-10700 CPU @ 2.90GHz | Verified (user report) |
| CPU cores / logical processors | 8 / 16 | Verified (user report) |
| Max clock | 2904 MHz | Verified (user report) |

## GPU

| Field | Value | Status |
|---|---|---|
| GPU | NVIDIA GeForce RTX 3060 | Verified (user report) |
| VRAM | 12288 MiB (12 GB) | Verified (user report) |
| Driver model | WDDM | Verified (user report) |
| NVIDIA driver | 610.88 | Verified (user report) |
| CUDA UMD version (nvidia-smi) | 13.3 | Verified (user report) |
| Utilization at report time | 1%, 243 MiB used | Verified (user report) |

## Storage

| Drive | Total | Free | Status |
|---|---:|---:|---|
| C: | 214,788,268,032 bytes (~214.8 GB) | 33,272,483,840 bytes (~33.3 GB) | Verified (user report) |
| D: | 269,587,836,928 bytes (~269.6 GB) | 97,893,376,000 bytes (~97.9 GB) | Verified (user report) |
| E: | 269,587,836,928 bytes (~269.6 GB) | 209,099,665,408 bytes (~209.1 GB) | Verified (user report) |

**Important:** C: has only ~33 GB free. Datasets, checkpoints, and experiment outputs should default to D: or E: unless verified otherwise.

## Python / ML Environment

| Field | Value | Status |
|---|---|---|
| Python | 3.8.5 | Verified (user report) |
| pip | 25.0.1 from c:\users\user\anaconda3\lib\site-packages\pip (python 3.8) | Verified (user report) |
| Conda base env active | Yes (`(base)` prompt seen) | Verified (user report) |
| torch installed | **Unknown** | To measure |
| CUDA available in torch | **Unknown** | To measure |
| torch CUDA build | **Unknown** | To measure |
| cuDNN | **Unknown** | To measure |
| nvcc | **Unknown** | To measure |

## Access Constraints (User-reported)

| Constraint | Value | Status |
|---|---|---|
| Available days | 5 days/week | Verified (user-reported) |
| Available hours | 6-7 hours/day | Verified (user-reported) |
| Overnight runs | **Not allowed / not possible** | Verified (user-reported) |
| Physical access | Lab PC is with user currently | Verified (user-reported) |

## Role in Project

- **Primary use:** main GPU training runs, throughput measurements, CUDA smoke tests.
- **Constraints:** no overnight runs; checkpoint/resume required every 15-30 minutes.
- **Storage rule:** use D: or E: for datasets/checkpoints; keep C: for OS/env only where possible.

## Missing Checks (run on lab PC)

```powershell
$out = "$env:USERPROFILE\Desktop\hw_extra.txt"
"=== DISK ===" | Out-File $out
Get-CimInstance Win32_LogicalDisk -Filter "DriveType=3" | Select-Object DeviceID,@{N='SizeGB';E={[math]::Round($_.Size/1GB,2)}},@{N='FreeGB';E={[math]::Round($_.FreeSpace/1GB,2)}} | Format-Table -AutoSize | Out-File $out -Append -Width 4096
"`n=== PYTHON ===" | Out-File $out -Append
python -c "import sys; print(sys.executable); print(sys.version)" 2>&1 | Out-File $out -Append
pip --version 2>&1 | Out-File $out -Append
"`n=== TORCH/CUDA ===" | Out-File $out -Append
python -c "import torch,platform; print('torch',torch.__version__); print('cuda_available',torch.cuda.is_available()); print('torch_cuda',torch.version.cuda); print('cudnn',torch.backends.cudnn.version() if torch.cuda.is_available() else None); print('gpu',torch.cuda.get_device_name(0) if torch.cuda.is_available() else None); print('cap',torch.cuda.get_device_capability(0) if torch.cuda.is_available() else None)" 2>&1 | Out-File $out -Append
"`n=== NVCC ===" | Out-File $out -Append
nvcc --version 2>&1 | Out-File $out -Append
Get-Content $out
```

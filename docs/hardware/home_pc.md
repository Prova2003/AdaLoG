# Hardware Report — Home PC

**Collected:** 2026-12-02 (user-provided earlier report, summarized from conversation)  
**Collection method:** User-pasted command output in chat  
**Status:** **Partially verified** — full `hw_extra.txt` recommended when user is home

## System

| Field | Value | Status |
|---|---|---|
| OS | Microsoft Windows 10 Pro | Verified (user report) |
| OS version | 10.0.19045 N/A Build 19045 | Verified (user report) |
| System model | H110M-DS2 | Verified (user report) |
| Total RAM | 16,336 MB (~16 GB) | Verified (user report) |
| CPU | Intel(R) Core(TM) i3-7100 CPU @ 3.90GHz, 2 cores / 4 threads | Verified (user report) |
| Max clock | 3900 MHz | Verified (user report) |

## GPU

| Field | Value | Status |
|---|---|---|
| GPU | NVIDIA GeForce GTX 1660 | Verified (user report) |
| VRAM | 6144 MiB (6 GB) | Verified (user report) |
| Driver model | WDDM | Verified (user report) |
| NVIDIA driver | 621.40 | Verified (user report) |
| CUDA UMD version (nvidia-smi) | 13.5 | Verified (user report) |

## Storage

| Field | Value | Status |
|---|---|---|
| Disks | **Not yet reported** | To measure |

## Python / ML Environment

| Field | Value | Status |
|---|---|---|
| Python | 3.15.2 | Verified (user report) |
| pip | 26.2.2 from C:\Python315\Lib\site-packages\pip (python 3.15) | Verified (user report) |
| torch installed | **Unknown** | To measure |
| CUDA available in torch | **Unknown** | To measure |
| nvcc | **Unknown** | To measure |

## Known Risks / Notes

- **Python 3.15.2 is very new.** Some ML packages (PyTorch wheels, tokenizers, datasets, etc.) may not have compatible builds. Verify package compatibility before depending on it.
- **GTX 1660 (6 GB)** is suitable for dev, tiny pilots, debugging, and analysis; main training may be limited by VRAM and speed.
- Collect full `hw_extra.txt` when at home.

## Role in Project

- **Primary use:** secondary development, tiny pilots, debugging, evaluation/analysis, writing.
- **Possible use:** small training runs if measured feasible.
- **Not assumed:** ability to run main experiment matrix until throughput/VRAM measured.

## Missing Checks (run at home)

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

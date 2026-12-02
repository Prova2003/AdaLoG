# Hardware Report — Current Laptop (Working Machine)

**Collected:** 2026-12-02 12:16:42 +06:00  
**Collection method:** PowerShell CIM/nvidia-smi/python probes run in this session  
**Status:** Verified (probed)

## System

| Field | Value |
|---|---|
| Computer name | DESKTOP-C08D1PD |
| User | Prova |
| OS | Microsoft Windows 11 Pro |
| OS version | 10.0.26300 |
| Build | 26300 |
| Manufacturer | HP |
| Model | HP EliteBook 830 G5 |
| Total RAM | 7.85 GB |
| CPU | Intel(R) Core(TM) i7-8650U CPU @ 1.90GHz |
| Cores / Logical processors | 4 / 8 |
| Max clock | 2112 MHz |

## GPU

| Field | Value |
|---|---|
| GPU | Intel(R) UHD Graphics 620 |
| Adapter RAM (reported) | 1073741824 bytes (~1 GB, shared/integrated reporting) |
| Driver | 31.0.101.2130 |
| NVIDIA CUDA GPU | **None detected** (`nvidia-smi` not found) |

## Storage

| Drive | Size GB | Free GB |
|---:|---:|---:|
| C: | 135.5 | 33.38 |
| D: | 101.75 | 16.58 |

## Python / ML Environment

| Field | Value |
|---|---|
| Python executable | `C:\Users\Prova\AppData\Local\Programs\Python\Python311\python.exe` |
| Python version | 3.11.9 (tags/v3.11.9:de54cf5, Apr 2 2024, MSC v.1938 64-bit) |
| pip | 24.0 |
| torch | 2.9.1+cpu |
| CUDA available | False |
| torch CUDA | None |
| cuDNN | None |
| nvcc | Not found |

## Role in Project

- **Primary use:** documentation, planning, repo organization, code editing, light CPU smoke tests.
- **Not suitable for:** CUDA/GPU training runs.
- **Notes:** This is the laptop currently used for Command Code session. It can access lab PC files/tasks if the lab PC is available.

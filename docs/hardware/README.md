# Hardware Documentation

This folder records hardware/software environments used for the project. Every run must reference a machine report.

## Machines

| Machine | File | Status |
|---|---|---|
| Current laptop (this session) | `laptop_current.md` | Verified (probed 2026-12-02) |
| Lab PC (RTX 3060) | `lab_pc.md` | Verified core HW/SW + **clean Python 3.12 venv with torch 2.15.0+cu132 CUDA verified** (2026-12-03) |
| Home PC (GTX 1660) | `home_pc.md` | Verified core HW/SW + **clean Python 3.12 venv with torch 2.15.0+cu132 CUDA smoke test passed** (2026-12-05); one info rerun pending |

## Collection Command (Windows PowerShell)

```powershell
$out = "$env:USERPROFILE\Desktop\hw_extra.txt"
"=== DATE ===" | Out-File $out
Get-Date -Format "yyyy-MM-dd HH:mm:ss zzz" | Out-File $out -Append
"`n=== SYSTEM ===" | Out-File $out -Append
$cs=Get-CimInstance Win32_ComputerSystem; $os=Get-CimInstance Win32_OperatingSystem; $cpu=Get-CimInstance Win32_Processor | Select-Object -First 1
[pscustomobject]@{
  ComputerName=$env:COMPUTERNAME; User=$env:USERNAME; OS=$os.Caption; OSVersion=$os.Version; Build=$os.BuildNumber;
  Manufacturer=$cs.Manufacturer; Model=$cs.Model; TotalRAM_GB=[math]::Round($cs.TotalPhysicalMemory/1GB,2);
  CPU=$cpu.Name; Cores=$cpu.NumberOfCores; LogicalProcessors=$cpu.NumberOfLogicalProcessors; MaxClockMHz=$cpu.MaxClockSpeed
} | Format-List | Out-File $out -Append -Width 4096
"`n=== GPU ===" | Out-File $out -Append
Get-CimInstance Win32_VideoController | Select-Object Name,AdapterRAM,DriverVersion | Format-List | Out-File $out -Append -Width 4096
"`n=== DISK ===" | Out-File $out -Append
Get-CimInstance Win32_LogicalDisk -Filter "DriveType=3" | Select-Object DeviceID,@{N='SizeGB';E={[math]::Round($_.Size/1GB,2)}},@{N='FreeGB';E={[math]::Round($_.FreeSpace/1GB,2)}} | Format-Table -AutoSize | Out-File $out -Append -Width 4096
"`n=== NVIDIA-SMI ===" | Out-File $out -Append
try { nvidia-smi 2>&1 | Out-File $out -Append -Width 4096 } catch { "nvidia-smi not found" | Out-File $out -Append }
"`n=== PYTHON ===" | Out-File $out -Append
python -c "import sys; print(sys.executable); print(sys.version)" 2>&1 | Out-File $out -Append
pip --version 2>&1 | Out-File $out -Append
"`n=== TORCH/CUDA ===" | Out-File $out -Append
python -c "import torch; print('torch',torch.__version__); print('cuda_available',torch.cuda.is_available()); print('torch_cuda',torch.version.cuda); print('cudnn',torch.backends.cudnn.version() if torch.cuda.is_available() else None); print('gpu',torch.cuda.get_device_name(0) if torch.cuda.is_available() else None); print('cap',torch.cuda.get_device_capability(0) if torch.cuda.is_available() else None)" 2>&1 | Out-File $out -Append
"`n=== NVCC ===" | Out-File $out -Append
nvcc --version 2>&1 | Out-File $out -Append
Get-Content $out
```

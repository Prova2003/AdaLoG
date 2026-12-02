# Collect hardware/software report for thesis project
# Usage: powershell -ExecutionPolicy Bypass -File scripts\collect_hardware.ps1
$ErrorActionPreference = "Continue"
$outDir = Join-Path $PSScriptRoot "..\docs\hardware\reports"
New-Item -ItemType Directory -Force -Path $outDir | Out-Null
$ts = Get-Date -Format "yyyy-MM-dd_HHmmss"
$out = Join-Path $outDir "$env:COMPUTERNAME`_$ts.txt"

"=== DATE ===" | Out-File $out -Encoding UTF8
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
try { python -c "import sys; print(sys.executable); print(sys.version)" 2>&1 | Out-File $out -Append } catch { "python failed" | Out-File $out -Append }
try { pip --version 2>&1 | Out-File $out -Append } catch { "pip failed" | Out-File $out -Append }
"`n=== TORCH/CUDA ===" | Out-File $out -Append
try { python -c "import torch; print('torch',torch.__version__); print('cuda_available',torch.cuda.is_available()); print('torch_cuda',torch.version.cuda); print('cudnn',torch.backends.cudnn.version() if torch.cuda.is_available() else None); print('gpu',torch.cuda.get_device_name(0) if torch.cuda.is_available() else None); print('cap',torch.cuda.get_device_capability(0) if torch.cuda.is_available() else None)" 2>&1 | Out-File $out -Append } catch { "torch check failed: $($_.Exception.Message)" | Out-File $out -Append }
"`n=== NVCC ===" | Out-File $out -Append
try { nvcc --version 2>&1 | Out-File $out -Append } catch { "nvcc not found" | Out-File $out -Append }
Write-Host "Saved report to $out"
Get-Content $out

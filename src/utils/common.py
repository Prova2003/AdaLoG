"""Common utilities for AdaLoG scripts (runs on lab/home PCs, not the laptop)."""

from __future__ import annotations

import json
import platform
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def utc_now() -> str:
    return datetime.now(timezone.utc).astimezone().isoformat()


def ensure_dir(path: str | Path) -> Path:
    p = Path(path)
    p.mkdir(parents=True, exist_ok=True)
    return p


def write_json(path: str | Path, data: Any) -> None:
    p = Path(path)
    ensure_dir(p.parent)
    p.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def read_json(path: str | Path) -> Any:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def git_commit_short(repo_root: str | Path | None = None) -> str:
    cwd = str(repo_root) if repo_root else None
    try:
        out = subprocess.check_output(
            ["git", "rev-parse", "--short", "HEAD"], cwd=cwd, text=True, stderr=subprocess.DEVNULL
        )
        return out.strip()
    except Exception:
        return "unknown"


def machine_info() -> dict[str, Any]:
    return {
        "timestamp": utc_now(),
        "platform": platform.platform(),
        "machine": platform.machine(),
        "processor": platform.processor(),
        "hostname": platform.node(),
        "python": sys.version,
        "python_exe": sys.executable,
    }


def torch_info() -> dict[str, Any]:
    info: dict[str, Any] = {"available": False}
    try:
        import torch

        info["available"] = True
        info["version"] = torch.__version__
        info["cuda_available"] = torch.cuda.is_available()
        info["cuda_version"] = torch.version.cuda
        if torch.cuda.is_available():
            info["device_count"] = torch.cuda.device_count()
            info["device_name_0"] = torch.cuda.get_device_name(0)
            props = torch.cuda.get_device_properties(0)
            info["total_memory_gb_0"] = round(props.total_memory / (1024**3), 2)
    except Exception as e:
        info["error"] = f"{type(e).__name__}: {e}"
    return info


def seed_all(seed: int) -> None:
    import random

    random.seed(seed)
    try:
        import numpy as np

        np.random.seed(seed)
    except Exception:
        pass
    try:
        import torch

        torch.manual_seed(seed)
        if torch.cuda.is_available():
            torch.cuda.manual_seed_all(seed)
    except Exception:
        pass


def write_run_meta(
    out_dir: str | Path,
    machine_id: str,
    extra: dict[str, Any] | None = None,
    repo_root: str | Path | None = None,
) -> dict[str, Any]:
    meta: dict[str, Any] = {
        "timestamp": utc_now(),
        "machine_id": machine_id,
        "git_commit": git_commit_short(repo_root),
        "machine": machine_info(),
        "torch": torch_info(),
        "extra": extra or {},
    }
    write_json(ensure_dir(out_dir) / "run_meta.json", meta)
    return meta


def save_checkpoint(
    path: str | Path, model: Any, optimizer: Any = None, extra: dict[str, Any] | None = None
) -> None:
    import torch

    payload = {"model_state": model.state_dict()}
    if optimizer is not None:
        payload["optimizer_state"] = optimizer.state_dict()
    payload["extra"] = extra or {}
    ensure_dir(Path(path).parent)
    torch.save(payload, path)


def load_checkpoint(path: str | Path, model: Any, optimizer: Any = None, map_location: str = "cpu") -> dict[str, Any]:
    import torch

    payload = torch.load(Path(path), map_location=map_location, weights_only=False)
    model.load_state_dict(payload["model_state"])
    if optimizer is not None and "optimizer_state" in payload:
        optimizer.load_state_dict(payload["optimizer_state"])
    return payload

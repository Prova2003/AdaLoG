"""Record environment info on lab/home PC before running project scripts.

Usage (run on lab/home PC, not laptop):
  python scripts/env_check.py --machine-id lab_pc --out-dir E:/AdaLoG/runs/env_check_2026-12-05
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.utils.common import ensure_dir, git_commit_short, machine_info, torch_info, utc_now, write_json


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Record AdaLoG environment info.")
    p.add_argument("--machine-id", required=True, help="e.g. lab_pc / home_pc")
    p.add_argument("--out-dir", required=True, help="Output directory")
    p.add_argument("--repo-root", default=str(Path(__file__).resolve().parents[1]))
    return p.parse_args()


def main() -> None:
    args = parse_args()
    out = ensure_dir(args.out_dir)
    data = {
        "timestamp": utc_now(),
        "machine_id": args.machine_id,
        "git_commit": git_commit_short(args.repo_root),
        "machine": machine_info(),
        "torch": torch_info(),
    }
    write_json(out / "env_check.json", data)

    try:
        import subprocess
        import sys

        freeze = subprocess.check_output(
            [sys.executable, "-m", "pip", "freeze"], text=True, stderr=subprocess.STDOUT
        )
        (out / "pip_freeze.txt").write_text(freeze, encoding="utf-8")
    except Exception as e:
        (out / "pip_freeze.txt").write_text(f"pip freeze failed: {type(e).__name__}: {e}\n", encoding="utf-8")

    print("=== AdaLoG env_check ===")
    print(f"machine_id : {data['machine_id']}")
    print(f"git_commit : {data['git_commit']}")
    print(f"platform   : {data['machine']['platform']}")
    print(f"python     : {data['machine']['python'].splitlines()[0]}")
    t = data["torch"]
    print(f"torch      : {t.get('version')} (available={t.get('available')})")
    print(f"cuda       : available={t.get('cuda_available')}, torch_cuda={t.get('cuda_version')}, gpu={t.get('device_name_0')}")
    print(f"wrote      : {out / 'env_check.json'}")
    print(f"wrote      : {out / 'pip_freeze.txt'}")


if __name__ == "__main__":
    main()

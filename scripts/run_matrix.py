"""Sequential matrix runner: chains all runs in a plan, skips finished ones, auto-resumes.

Usage:
  python scripts/run_matrix.py --plan configs/plan_day1.yaml --machine-id lab_pc

For each run in the plan:
  - if {out_dir}/result.json exists -> SKIP (already done)
  - else run `python {script} --machine-id {id} --config {config} --out-dir {out_dir} {args}`,
    adding --resume automatically if {out_dir}/checkpoints/last.pt exists (crash recovery).
  - console output is streamed live and saved to {out_dir}/console.log
  - on nonzero exit, {out_dir}/FAILED.txt is written and the next run starts anyway.

Re-run the same command after a crash/shutdown: finished runs are skipped and
unfinished runs continue from their last saved checkpoint.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("--plan", required=True)
    p.add_argument("--machine-id", required=True)
    return p.parse_args()


def main() -> None:
    args = parse_args()
    plan = yaml.safe_load(Path(args.plan).read_text(encoding="utf-8"))
    runs = plan["runs"]
    statuses: list[tuple[str, str]] = []

    for i, run in enumerate(runs, 1):
        out = Path(run["out_dir"])
        name = run.get("name", out.name)
        print(f"\n[{i}/{len(runs)}] {name}")
        if (out / "result.json").exists():
            print(f"  SKIP (already done): {out}")
            statuses.append((name, "SKIPPED"))
            continue
        out.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, run["script"], "--machine-id", args.machine_id,
               "--config", run["config"], "--out-dir", str(out)] + list(run.get("args", []))
        if (out / "checkpoints" / "last.pt").exists():
            cmd.append("--resume")
            print("  (resuming from checkpoints/last.pt)")
        print("  CMD: " + " ".join(cmd))
        console = out / "console.log"
        proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1)
        with console.open("w", encoding="utf-8") as log:
            assert proc.stdout is not None
            for line in proc.stdout:
                log.write(line)
                log.flush()
                sys.stdout.write(line)
                sys.stdout.flush()
        rc = proc.wait()
        if rc == 0:
            print(f"  OK: {out}")
            statuses.append((name, "OK"))
        else:
            (out / "FAILED.txt").write_text(f"exit code {rc}\ncmd: {' '.join(cmd)}\n", encoding="utf-8")
            print(f"  FAILED (exit {rc}): {out} — see FAILED.txt and console.log")
            statuses.append((name, "FAILED"))

    print("\n=== MATRIX SUMMARY ===")
    for name, status in statuses:
        print(f"  {status:8s} {name}")
    n_ok = sum(1 for _, s in statuses if s == "OK")
    n_skip = sum(1 for _, s in statuses if s == "SKIPPED")
    n_fail = sum(1 for _, s in statuses if s == "FAILED")
    print(f"OK={n_ok} SKIPPED={n_skip} FAILED={n_fail}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Run the explicit ORCA jobs listed in the Diels–Alder manifest."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PROJECT = ROOT / "data" / "diels-alder" / "thf"
NORMAL_TERMINATION = "****ORCA TERMINATED NORMALLY****"


def read_manifest(project_dir: Path) -> dict:
    return json.loads((project_dir / "manifest.json").read_text(encoding="utf-8"))


def run_job(executable: Path, phase: str, key: str, input_path: Path, work_dir: Path) -> None:
    job_dir = work_dir / phase / key
    if job_dir.exists() and any(job_dir.iterdir()):
        raise RuntimeError(
            f"Refusing to reuse non-empty job directory: {job_dir}. "
            "Choose a new --work-dir to preserve the previous run."
        )

    job_dir.mkdir(parents=True, exist_ok=True)
    local_input = job_dir / "job.inp"
    shutil.copy2(input_path, local_input)
    output_path = job_dir / "job.out"

    try:
        display_path = input_path.relative_to(ROOT)
    except ValueError:
        display_path = input_path
    print(f"[{phase}] {key}: {display_path}")
    with output_path.open("w", encoding="utf-8") as output_file:
        completed = subprocess.run(
            [str(executable), local_input.name],
            cwd=job_dir,
            stdout=output_file,
            stderr=subprocess.STDOUT,
            check=False,
        )

    output_text = output_path.read_text(encoding="utf-8", errors="replace")
    if completed.returncode != 0 or NORMAL_TERMINATION not in output_text:
        raise RuntimeError(
            f"ORCA did not complete normally for {key} ({phase}). "
            f"Inspect {output_path} before continuing."
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--orca",
        required=True,
        type=Path,
        help="Path to an ORCA executable installed under its own license.",
    )
    parser.add_argument(
        "--phase",
        choices=("b3lyp", "dlpno", "all"),
        default="all",
        help="Run geometry/frequency jobs, single points, or both in that order.",
    )
    parser.add_argument(
        "--project-dir",
        type=Path,
        default=DEFAULT_PROJECT,
        help="Directory containing a manifest.json and its input files.",
    )
    parser.add_argument(
        "--work-dir",
        type=Path,
        default=None,
        help="New or empty directory for ORCA outputs (default: work/orca_runs/<project-name>).",
    )
    args = parser.parse_args()

    executable = args.orca.expanduser().resolve()
    if not executable.is_file():
        parser.error(f"ORCA executable not found: {executable}")

    project_dir = args.project_dir.expanduser()
    if not project_dir.is_absolute():
        project_dir = ROOT / project_dir
    project_dir = project_dir.resolve()
    manifest_path = project_dir / "manifest.json"
    if not manifest_path.is_file():
        parser.error(f"Project manifest not found: {manifest_path}")

    work_dir = args.work_dir.expanduser() if args.work_dir else ROOT / "work" / "orca_runs" / project_dir.name
    if not work_dir.is_absolute():
        work_dir = ROOT / work_dir
    work_dir = work_dir.resolve()
    manifest = read_manifest(project_dir)
    phases = ("b3lyp", "dlpno") if args.phase == "all" else (args.phase,)

    for phase in phases:
        input_key = f"{phase}_input"
        for key, species in manifest["species"].items():
            input_path = (project_dir / species[input_key]).resolve()
            if not input_path.is_file():
                raise FileNotFoundError(input_path)
            run_job(executable, phase, key, input_path, work_dir)

    print(f"All requested calculations finished. Logs are in {work_dir}")


if __name__ == "__main__":
    main()

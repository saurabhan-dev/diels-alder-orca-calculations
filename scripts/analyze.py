#!/usr/bin/env python3
"""Extract thermochemistry from completed ORCA logs and make a profile plot."""

from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PROJECT = ROOT / "data" / "diels-alder" / "thf"
NORMAL_TERMINATION = "****ORCA TERMINATED NORMALLY****"
HARTREE_TO_KCAL_MOL = 627.509

NUMBER = r"([-+]?(?:\d+\.?\d*|\.\d+)(?:[Ee][-+]?\d+)?)"
ELECTRONIC_RE = re.compile(r"^\s*Electronic energy\s+\.\.\.\s+" + NUMBER + r"\s+Eh\s*$", re.M)
GIBBS_RE = re.compile(r"^\s*Final Gibbs free energy\s+\.\.\.\s+" + NUMBER + r"\s+Eh\s*$", re.M)
DLPNO_RE = re.compile(r"FINAL SINGLE POINT ENERGY\s+" + NUMBER)
IMAGINARY_RE = re.compile(
    r"^\s*\d+:\s*([-+]?\d+(?:\.\d+)?)\s+cm\*\*-1\s+\*\*\*imaginary mode\*\*\*",
    re.M,
)


def last_float(pattern: re.Pattern[str], text: str, description: str, path: Path) -> float:
    matches = pattern.findall(text)
    if not matches:
        raise ValueError(f"Could not find {description} in {path}")
    value = matches[-1]
    if isinstance(value, tuple):
        value = value[0]
    return float(value)


def read_complete_log(path: Path) -> str:
    if not path.is_file():
        raise FileNotFoundError(f"Missing ORCA output: {path}")
    text = path.read_text(encoding="utf-8", errors="replace")
    if NORMAL_TERMINATION not in text:
        raise ValueError(f"ORCA did not terminate normally: {path}")
    return text


def analyze(logs_dir: Path, output_dir: Path, project_dir: Path) -> list[dict[str, str]]:
    manifest = json.loads((project_dir / "manifest.json").read_text(encoding="utf-8"))
    raw: list[dict] = []

    for key, species in manifest["species"].items():
        b3lyp_path = logs_dir / "b3lyp" / key / "job.out"
        dlpno_path = logs_dir / "dlpno" / key / "job.out"
        b3lyp_text = read_complete_log(b3lyp_path)
        dlpno_text = read_complete_log(dlpno_path)

        dft_electronic = last_float(ELECTRONIC_RE, b3lyp_text, "B3LYP electronic energy", b3lyp_path)
        dft_gibbs = last_float(GIBBS_RE, b3lyp_text, "B3LYP Gibbs free energy", b3lyp_path)
        dlpno_electronic = last_float(DLPNO_RE, dlpno_text, "DLPNO single-point energy", dlpno_path)
        imaginary = [float(value) for value in IMAGINARY_RE.findall(b3lyp_text)]
        if species["role"] == "transition_state" and len(imaginary) != 1:
            raise ValueError(
                f"Expected one imaginary frequency for the transition state, found {len(imaginary)} in {b3lyp_path}"
            )
        if species["role"] in {"reactant", "product"} and imaginary:
            raise ValueError(
                f"Expected no imaginary frequencies for {species['role']}, found {imaginary} in {b3lyp_path}"
            )

        raw.append(
            {
                "key": key,
                "label": species["label"],
                "role": species["role"],
                "b3lyp_electronic": dft_electronic,
                "b3lyp_gibbs": dft_gibbs,
                "thermal_correction": dft_gibbs - dft_electronic,
                "dlpno_electronic": dlpno_electronic,
                "dlpno_corrected_gibbs": dlpno_electronic + dft_gibbs - dft_electronic,
                "imaginary": imaginary,
            }
        )

    reactants = [item for item in raw if item["role"] == "reactant"]
    if len(reactants) != 2:
        raise ValueError("The manifest must identify exactly two reactants for this profile.")
    b3lyp_reference = sum(item["b3lyp_gibbs"] for item in reactants)
    dlpno_reference = sum(item["dlpno_corrected_gibbs"] for item in reactants)

    for item in raw:
        if item["role"] == "reactant":
            item["relative_b3lyp"] = 0.0
            item["relative_dlpno"] = 0.0
        else:
            item["relative_b3lyp"] = (
                item["b3lyp_gibbs"] - b3lyp_reference
            ) * HARTREE_TO_KCAL_MOL
            item["relative_dlpno"] = (
                item["dlpno_corrected_gibbs"] - dlpno_reference
            ) * HARTREE_TO_KCAL_MOL

    output_dir.mkdir(parents=True, exist_ok=True)
    csv_path = output_dir / "reaction_profile.csv"
    fields = [
        "species",
        "role",
        "b3lyp_electronic_hartree",
        "b3lyp_gibbs_hartree",
        "thermal_correction_hartree",
        "dlpno_electronic_hartree",
        "dlpno_corrected_gibbs_hartree",
        "relative_b3lyp_kcal_mol",
        "relative_dlpno_corrected_kcal_mol",
        "imaginary_frequencies_cm-1",
    ]
    with csv_path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fields)
        writer.writeheader()
        for item in raw:
            writer.writerow(
                {
                    "species": item["label"],
                    "role": item["role"],
                    "b3lyp_electronic_hartree": f"{item['b3lyp_electronic']:.11f}",
                    "b3lyp_gibbs_hartree": f"{item['b3lyp_gibbs']:.11f}",
                    "thermal_correction_hartree": f"{item['thermal_correction']:.11f}",
                    "dlpno_electronic_hartree": f"{item['dlpno_electronic']:.11f}",
                    "dlpno_corrected_gibbs_hartree": f"{item['dlpno_corrected_gibbs']:.11f}",
                    "relative_b3lyp_kcal_mol": f"{item['relative_b3lyp']:.3f}",
                    "relative_dlpno_corrected_kcal_mol": f"{item['relative_dlpno']:.3f}",
                    "imaginary_frequencies_cm-1": ";".join(f"{value:.2f}" for value in item["imaginary"]),
                }
            )

    make_plot(raw, output_dir / "reaction_profile.png")
    print(f"Wrote {csv_path}")
    print(f"Wrote {output_dir / 'reaction_profile.png'}")
    return raw


def make_plot(rows: list[dict], destination: Path) -> None:
    try:
        import matplotlib.pyplot as plt
    except ImportError as exc:
        raise RuntimeError("Plotting requires matplotlib. Install requirements.txt first.") from exc

    order = ["reactant", "transition_state", "product"]
    grouped = {role: [row for row in rows if row["role"] == role] for role in order}
    labels = ["Reactants", "Transition state", "Cycloadduct"]
    b3lyp = [0.0, grouped["transition_state"][0]["relative_b3lyp"], grouped["product"][0]["relative_b3lyp"]]
    dlpno = [0.0, grouped["transition_state"][0]["relative_dlpno"], grouped["product"][0]["relative_dlpno"]]
    positions = [0, 1, 2]

    fig, ax = plt.subplots(figsize=(8.5, 5.5), constrained_layout=True)
    ax.plot(positions, b3lyp, marker="o", linewidth=2, color="#9c3d32", label="B3LYP Gibbs energy")
    ax.plot(positions, dlpno, marker="o", linewidth=2, color="#245b78", label="DLPNO-CCSD(T) + B3LYP correction")
    ax.axhline(0, color="#444444", linewidth=0.8)
    ax.set_xticks(positions, labels)
    ax.set_ylabel("Relative Gibbs free energy (kcal mol$^{-1}$)")
    ax.set_title("Furan + ethene Diels–Alder reaction")
    ax.grid(axis="y", linestyle=":", alpha=0.45)
    ax.legend(frameon=False)
    fig.savefig(destination, dpi=220)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--project-dir",
        type=Path,
        default=DEFAULT_PROJECT,
        help="Directory containing a manifest.json (default: the THF data set).",
    )
    parser.add_argument(
        "--logs-dir",
        type=Path,
        default=None,
        help="Directory created by run_orca.py (default: work/orca_runs/<project-name>).",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=None,
        help="Directory for the extracted table and figure.",
    )
    args = parser.parse_args()
    project_dir = args.project_dir.expanduser()
    if not project_dir.is_absolute():
        project_dir = ROOT / project_dir
    project_dir = project_dir.resolve()
    if not (project_dir / "manifest.json").is_file():
        parser.error(f"Project manifest not found: {project_dir / 'manifest.json'}")

    logs_dir = args.logs_dir.expanduser() if args.logs_dir else ROOT / "work" / "orca_runs" / project_dir.name
    if not logs_dir.is_absolute():
        logs_dir = ROOT / logs_dir
    output_dir = args.output_dir.expanduser() if args.output_dir else project_dir / "results"
    if not output_dir.is_absolute():
        output_dir = ROOT / output_dir
    analyze(logs_dir.resolve(), output_dir.resolve(), project_dir)


if __name__ == "__main__":
    main()

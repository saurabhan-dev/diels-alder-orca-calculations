# Diels–Alder reaction calculations

This repository contains the curated Diels–Alder calculations from a larger computational chemistry workspace. It preserves two matched reaction-profile sets, a separate water-solvated B3LYP set, the supplied profile images, reproducible analysis scripts, and calculation provenance. Electrochemical and transition-state-search materials are outside this repository’s scope.

## Matched reaction profiles

The two principal data sets use B3LYP-D4/def2-SVP optimizations and frequency calculations, followed by DLPNO-CCSD(T)/cc-pVTZ single points on the corresponding optimized structures.

| Calculation set | B3LYP barrier | B3LYP reaction free energy | Corrected DLPNO barrier | Corrected DLPNO reaction free energy | TS imaginary frequency |
| --- | ---: | ---: | ---: | ---: | ---: |
| No solvent specified | 32.95 kcal mol⁻¹ | +5.16 kcal mol⁻¹ | 36.79 kcal mol⁻¹ | +2.00 kcal mol⁻¹ | −533.38 cm⁻¹ |
| SMD(CPCM) THF | 32.47 kcal mol⁻¹ | +3.36 kcal mol⁻¹ | 36.36 kcal mol⁻¹ | +0.39 kcal mol⁻¹ | −535.44 cm⁻¹ |

The corrected DLPNO free energies add B3LYP thermal corrections to DLPNO single-point energies; they are not standalone DLPNO thermochemistry. Each transition state has one imaginary mode, but no IRC calculation is available to establish connectivity. Lines between the plotted stationary points are visual guides, not calculated reaction paths.

The supplied `with_solvation.png` mixes the THF B3LYP results with DLPNO values that do not match the saved THF outputs. Both supplied plots are preserved for reference, and matched profiles regenerated from the saved outputs are included below. See [the plot provenance notes](data/diels-alder/source-plots/README.md) and [the report comparison](docs/REPORT_COMPARISON.md).

### No solvent specified

![No-solvent Diels–Alder profile](data/diels-alder/gas-phase/results/reaction_profile.png)

### SMD(CPCM) THF

![THF-solvated Diels–Alder profile](data/diels-alder/thf/results/reaction_profile.png)

A separate SMD(CPCM) water B3LYP set gives a 31.18 kcal mol⁻¹ barrier and +0.69 kcal mol⁻¹ reaction free energy. No water DLPNO outputs were found; the inputs and result record are under `data/diels-alder/water-b3lyp/`.

## Reproduce the matched calculations

Install Python 3.10 or newer and the plotting dependency:

```bash
python -m pip install -r requirements.txt
```

Install ORCA separately and review its license and installation requirements. To run the THF set:

```bash
python scripts/run_orca.py --orca /path/to/orca --project-dir data/diels-alder/thf --phase all
python scripts/analyze.py --project-dir data/diels-alder/thf
```

For the no-solvent set, use `data/diels-alder/gas-phase` as the project directory. Each calculation writes to a separate directory under `work/orca_runs/<project-name>/`. The runner refuses to reuse a non-empty job directory; pass a new `--work-dir` to start another run.

The DLPNO inputs use the optimized B3LYP coordinates saved with the original calculations. The runner preserves those coordinates and does not substitute geometries from a new optimization. The analysis script checks for normal termination before extracting energies.

## Scope and provenance

The source workspace also held electrochemical and transition-state-search branches. They are not included here because their saved material does not support a complete, reproducible result set. The internship reports and presentation are omitted because they contain personal information and other material outside this project’s scope. See [the workspace audit](docs/WORKSPACE_AUDIT.md) for repository contents and [the calculation record](docs/RESULTS.md) for methods and equations.

Complete ORCA logs are not included because they contain a local machine name and absolute filesystem paths. Selected input decks and compact result tables are included. Add a suitable license before inviting reuse or contributions.

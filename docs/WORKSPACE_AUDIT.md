# Source workspace audit

This note records the source and scope of the Diels–Alder materials included in this repository.

## Reaction-profile figures

| Figure | Calculation source | Conditions and values |
| --- | --- | --- |
| Source no-solvent profile | `B3LYP:DLPNO/B3LYP/` and `B3LYP:DLPNO/DL-PNO/` | B3LYP ΔG‡ 32.95, ΔGr +5.16; corrected DLPNO ΔG‡ 36.79, ΔGr +2.00 kcal mol⁻¹. |
| Source THF profile | `B3LYP:DLPNO+Solvent/Comnined results/` | B3LYP ΔG‡ 32.47, ΔGr +3.36; corrected DLPNO ΔG‡ 36.36, ΔGr +0.39 kcal mol⁻¹. |
| Supplied `without_solvation.png` | Same no-solvent logs as first row | Values match the no-solvent output set. |
| Supplied `with_solvation.png` | B3LYP from THF logs; DLPNO values untraced | B3LYP labels match THF. DLPNO labels 35.44/−2.66 do not match either complete output set; they are reproduced by manually entered values in the old plotting script. |

The supplied curves interpolate between stationary points and are not IRC paths. The source-workspace figures are regenerated under the matched result directories; supplied images remain in `data/diels-alder/source-plots/`.

## Separate water calculation

`B3LYP:DLPNO+Solvent/result for B3LYP/` contains four completed SMD(CPCM) water B3LYP outputs. The barrier is 31.18 kcal mol⁻¹, reaction free energy +0.69 kcal mol⁻¹, and TS mode −543.42 cm⁻¹. The THF TS mode is −535.44 cm⁻¹. No water DLPNO output logs were found. Inputs, a compact energy table, and mode frames are retained in `data/diels-alder/water-b3lyp/`.

## Excluded source material

The original workspace also contains electrochemical calculations, magnesium/no-magnesium TS guesses, scripts and scratch data for those branches. They are excluded from this repository because the available results are incomplete or internally inconsistent and do not establish a reproducible reaction profile. The report also describes a SOAP–FPS workflow and ZnO dataset, but no implementation or `.cfg` dataset was present in the workspace.

The original reports and presentation are not included: they contain personal identifiers and material outside this repository’s scope. See [the report comparison](REPORT_COMPARISON.md) for a check of the summer report’s Diels–Alder claims.

## Files omitted from release

The source workspace contains about 1.6 GB, much of it ORCA scratch, temporary files, wavefunctions, and partial outputs. These machine- and run-specific files are not needed to understand the retained calculations. Full ORCA logs are also omitted because they record a local hostname and absolute working-directory paths. Selected input decks, extracted values, analysis scripts, and generated figures are retained.

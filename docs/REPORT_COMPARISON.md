# Check against the summer internship report

The workspace contains a PDF (`SUMMER INTERNSHIP REPORT.pdf`) and a separate DOCX (`Saurabha_Summer_Internship_Report.docx`). They are not identical versions. The comparison below checks their Diels–Alder claims against the archived ORCA outputs represented in this repository.

## PDF

The PDF’s Diels–Alder table lists the no-solvent values: B3LYP barrier/product energy 32.95/+5.16 and corrected DLPNO values 36.79/+2.00 kcal mol⁻¹. These match the corresponding saved no-solvent outputs. Its prose activation barriers (32.95 and 36.79) also match that set.

The PDF also gives a TS frequency of −543.42 cm⁻¹. That value is present in the separate water-solvated B3LYP calculation, not in the no-solvent run (−533.38 cm⁻¹) or THF run (−535.44 cm⁻¹). The report does not identify the frequency as belonging to the water calculation, so its association with the no-solvent table is unsupported. The report’s later solvent-related material should be read separately from that no-solvent table.

## DOCX

The DOCX table combines values from different sources. Its B3LYP entries (32.47 barrier, +3.36 product energy) match the THF outputs. Its DLPNO entries (35.44 barrier, −2.66 product energy) do not match the saved THF outputs (36.36, +0.39) or no-solvent outputs (36.79, +2.00). Those DOCX values are reproduced by manual values in the old plotting script, but corresponding ORCA output logs were not found. The DOCX prose then gives 32.95 and 36.79, which are the no-solvent barriers, inconsistent with its table.

The DOCX also reports −543.42 cm⁻¹ without specifying that it belongs to the water-only calculation.

## Summary

| Claim | Report | Output comparison |
| --- | --- | --- |
| No-solvent profile | PDF table and prose: 32.95/36.79 barriers, +5.16/+2.00 reaction energies | Matches saved no-solvent outputs. |
| THF B3LYP profile | DOCX table: 32.47/+3.36 | Matches saved THF B3LYP results. |
| THF DLPNO profile | DOCX table: 35.44/−2.66 | Does not match saved THF results; matched values are 36.36/+0.39. |
| TS frequency −543.42 cm⁻¹ | Both report versions assign it generically to the Diels–Alder TS | Matches the separate water B3LYP run; not the no-solvent or THF profile. |

For a consistent presentation, keep no-solvent and THF results in separate tables or plots, use the output-derived THF DLPNO values, and label the −543.42 cm⁻¹ frequency as belonging to the water calculation. These are findings about consistency with the archived outputs; they do not independently validate the computational method or chemical interpretation.

# Diels–Alder calculation record

## Two matched profile sets

The workspace has two complete sets of Diels–Alder outputs, with and without an explicit solvent model. Each set includes a B3LYP-D4/def2-SVP optimization and harmonic frequency calculation for ethene, furan, the transition state, and the cycloadduct, followed by DLPNO-CCSD(T)/cc-pVTZ single points on the optimized B3LYP structures.

The no-solvent inputs have no CPCM/SMD block. The THF inputs specify SMD through CPCM. Both DLPNO input sets use the same solvent condition as their corresponding B3LYP set.

The saved outputs identify ORCA 6.1.1. The input decks do not explicitly set a thermochemistry temperature or pressure; consult each output before comparing these values with a calculation that uses different conditions.

| Calculation set | Reactant reference, B3LYP G (Eh) | B3LYP ΔG‡ | B3LYP ΔGr | Reactant reference, corrected DLPNO G (Eh) | Corrected DLPNO ΔG‡ | Corrected DLPNO ΔGr | TS imaginary frequency |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| No solvent specified | −308.13608684 | 32.95 kcal mol⁻¹ | +5.16 kcal mol⁻¹ | −307.99501213 | 36.79 kcal mol⁻¹ | +2.00 kcal mol⁻¹ | −533.38 cm⁻¹ |
| SMD(CPCM) THF | −308.14235575 | 32.47 kcal mol⁻¹ | +3.36 kcal mol⁻¹ | −308.00229971 | 36.36 kcal mol⁻¹ | +0.39 kcal mol⁻¹ | −535.44 cm⁻¹ |

The corrected DLPNO values are formed by adding the B3LYP thermal correction to each DLPNO single-point energy. For each species:

```text
Gcorr = G(B3LYP) - E(B3LYP)
G(DLPNO corrected) = E(DLPNO-CCSD(T)) + Gcorr
```

The reference is the sum of the separate ethene and furan energies. Relative energies use 627.509 kcal mol⁻¹ per Hartree. The complete species-level values for each run are in `data/diels-alder/gas-phase/results/reaction_profile.csv` and `data/diels-alder/thf/results/reaction_profile.csv`.

## Separate water-solvated B3LYP run

A third B3LYP-D4/def2-SVP set specifies SMD(CPCM) water. Its four saved outputs terminated normally. The relative barrier is 31.18 kcal mol⁻¹, the reaction free energy is +0.69 kcal mol⁻¹, and the TS has one imaginary mode at −543.42 cm⁻¹. No matching DLPNO outputs were found for this water set. Its energy table and inputs are in `data/diels-alder/water-b3lyp/`.

## Source of the two supplied plots

The original plot at `B3LYP:DLPNO/diels_alder_comparison_profile.png` matches the no-solvent outputs under `B3LYP:DLPNO/B3LYP/` and `B3LYP:DLPNO/DL-PNO/`. Its values are 32.95/5.16 kcal mol⁻¹ at B3LYP and 36.79/2.00 kcal mol⁻¹ with the DLPNO correction.

The original plot at `B3LYP:DLPNO+Solvent/diels_alder_theory_comparison.png` matches the THF outputs in `B3LYP:DLPNO+Solvent/Comnined results/`. Its values are 32.47/3.36 kcal mol⁻¹ at B3LYP and 36.36/0.39 kcal mol⁻¹ with the DLPNO correction.

The separate water-only B3LYP job set is in `B3LYP:DLPNO+Solvent/result for B3LYP/`. This is where the −543.42 cm⁻¹ frequency occurs. The corresponding THF transition-state output in `Comnined results/` reports −535.44 cm⁻¹. The water-only folder has no DLPNO output logs.

The separately supplied `data/diels-alder/source-plots/with_solvation.png` uses the correct THF B3LYP points but labels the DLPNO points 35.44/−2.66 kcal mol⁻¹. Those two DLPNO values do not match the saved THF output set. They are reproduced by the separate hard-coded energies in the old `plot.py`, for which no corresponding ORCA logs were found. The supplied `without_solvation.png` matches the no-solvent output set.

## Interpretation and limits

The two profiles show how the reported energies change between the no-solvent and THF calculations. They are based on separate optimized geometries and thermal corrections for each condition. They should be read as results for these specific computational setups.

Each TS frequency output contains one imaginary mode, consistent with a first-order saddle point. Neither set includes an IRC calculation to verify that the saddle connects the intended endpoints. The smooth curves in the supplied figures are illustrative interpolation between stationary points; no continuous reaction path was calculated.

The original report combines values from the two conditions in one table and gives additional values that do not match either full data set. In particular, its no-solvent activation values in the prose match the no-solvent profile, while some table entries use THF values or values from a separate manual plotting script. The tables in this repository keep the two conditions separate.

The archived ORCA logs are not redistributed because they contain a local hostname and absolute working-directory path. The selected input decks, extracted values, and analysis script are retained so the calculations can be rerun and the result tables rebuilt.

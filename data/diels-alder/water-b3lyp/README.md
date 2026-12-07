# Water-solvated B3LYP calculations

This is a separate B3LYP-D4/def2-SVP, SMD(CPCM) water calculation set. All four saved jobs terminated normally. Its transition state has one imaginary frequency at −543.42 cm⁻¹.

The free-energy profile in `results.csv` uses the sum of the water-phase ethene and furan Gibbs energies as its reference. It gives a B3LYP barrier of 31.18 kcal mol⁻¹ and a reaction free energy of +0.69 kcal mol⁻¹. No matching water-phase DLPNO output logs were found, so this set does not support a B3LYP/DLPNO comparison.

The `ts-mode-frames/` directory preserves the 21 PNG frames saved for the transition-state mode animation. The corresponding B3LYP inputs are in `inputs/`.

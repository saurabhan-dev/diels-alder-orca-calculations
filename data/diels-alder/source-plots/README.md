# Supplied profile plots

These are the two profile images supplied with the project. They are preserved unchanged for reference. The reproducible profiles generated from the saved ORCA outputs are in `../gas-phase/results/` and `../thf/results/`.

`without_solvation.png` matches the no-solvent ORCA set: B3LYP 32.95/+5.16 and corrected DLPNO 36.79/+2.00 kcal mol⁻¹.

`with_solvation.png` is internally mixed. Its B3LYP values, 32.47/+3.36 kcal mol⁻¹, match the THF outputs. Its DLPNO values, 35.44/−2.66 kcal mol⁻¹, do not match the saved THF DLPNO outputs (36.36/+0.39) or the no-solvent outputs (36.79/+2.00). The 35.44/−2.66 pair is reproduced by the manually entered energies in the old `plot.py`, but no corresponding ORCA output logs were found.

Use the generated THF figure under `../thf/results/` for a profile whose B3LYP and DLPNO points come from the same saved THF calculation set.

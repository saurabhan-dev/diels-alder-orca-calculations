# Diels–Alder data sets

- `gas-phase/` contains the no-solvent B3LYP and DLPNO inputs and their matched profile values.
- `thf/` contains the corresponding SMD(CPCM) THF set.
- `water-b3lyp/` contains a separate SMD(CPCM) water B3LYP set. No paired DLPNO outputs were found for water.

The B3LYP inputs start from the saved trial geometries. Each DLPNO input contains the optimized B3LYP geometry used for its single-point calculation. The profile CSV files were extracted from normally terminated archived ORCA outputs. The full output logs are not included because they contain local machine information.

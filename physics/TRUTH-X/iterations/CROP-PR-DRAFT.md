# Add Focus Center crop, recovery, and optical readout pilots

## What this adds

- An English research workplan and bench protocol for a wide acquisition field with a compact science crop.
- Reproducible CPU references for finite detector crops, opposite defocus, pointing and brightness fitting, pupil mismatch, finite bandwidth, and ideal optical mode readout.
- An astrometric rank and error-budget control for the separate geometric-baseline branch.

## Review decisions

For the original ±0.125-wave setting, keep 10 × 10 Nyquist pixels as the compact broadband control, 9 × 9 as the narrow point-source experiment, and 16 × 16 as the wider reference. A stronger diversity setting raises absolute information but can increase the benefit of the larger crop. The matched-lattice paired simulation observed that interaction.

Use balanced imaging as the initial baseline. Keep the three-port mode comparator and fixed hybrid as experiments. The tested telemetry switch to three-port mode-only underperformed balanced imaging. Do not equate ideal local mode information with a physically realized readout.

## Evidence and limits

The findings and review handoff link run records, note which scripts were matched by hash, and distinguish optimizer success from interval coverage. The matched-model recovery test and hidden-pupil mismatch test are separate. No formal gate is closed. No instrument, CUDA, or astronomical observation is validated.

## Publication state

Draft body prepared locally. Set the target repository and integration path before opening the PR. Include only artifacts with reviewed scope and current provenance.

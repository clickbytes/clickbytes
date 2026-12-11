# TRUTH-CROP iteration 001

**Date:** 2026-12-11 UTC  
**Status:** partial development evidence; no formal gate closed  
**Program progress:** 0/16 gates closed; independent physical validation: none

## Work completed

- Extended the C03 point-source CPU model with a detector-grid registration sensitivity check. At Nyquist pitch, the detector-bin origin is shifted by zero or one fine focal-plane sample (half a detector pitch) in x and/or y.
- Updated the C03 draft protocol and workplan to record the registration experiment and its scope.
- Re-ran the C03 model and refreshed the C02, Focus Center budget, and C03 MLE run manifests against the current draft protocol hash.
- Added the exact 550 nm, f/15 Nyquist pitch (`4.125 µm`) to the Focus Center calculator and regenerated its manifest.
- Swept the C03 Fisher probability cutoff from `1e-16` to `1e-12` and regenerated the C03 run manifest.
- Tightened the foveated-sensor comparison to match total readout channels, angular coverage, photon budget, readout/compute/power envelope, and calibration cost.
- Kept the large survey sensor plus a hardware-addressable ~2 Mpx Focus Center as the lead architecture hypothesis, while retaining separate survey/science sensors and foveated layouts as comparators. This is a research priority, not an accepted performance result.

## Results

The centered, rotationally symmetric point-source model produced no measurable change in Nyquist-pixel Fisher information under the tested half-pixel x/y registration offsets at 64², 128², and 256² pupil grids. The largest relative difference in the printed point-source values is below `3e-16`. The probability mass on the outermost fine-sample boundary is `5.42e-5`, `1.35e-5`, and `3.38e-6` at these grids; this bounds the mass affected by a one-sample periodic wrap in the current diagnostic. This is a symmetry control. It does not show registration is unimportant for off-axis targets, asymmetric aberrations, detector defects, finite crops, or centering jitter. Arbitrary subpixel offsets still need explicit checks.

For point-source and tested uniform-disk cases, the Nyquist-pixel Fisher values are identical at printed precision when changing the low-probability inclusion cutoff across `1e-16`, `1e-14`, and `1e-12`. The cutoff does not explain the reported result over this range, but the result still depends on pupil/FFT convergence and idealized detector assumptions.

The synthetic high-signal Poisson-MLE run remains a software-plumbing control: injected edge-path signal `0.0123 λ`, 200 replicates, 200,000 photons total, RMSE `7.439e-10 m`, local CRLB `7.528e-10 m`, and RMSE/CRLB `0.988`. It is not representative of the stellar-curvature signal in the 10 m / 1000 ly scenario and does not establish coverage or robustness.

The Focus Center arithmetic remains a geometry/readout model. For 31,623² pixels at 16 bits and 100 FPS it estimates 200.003 GB/s; a 1440² ROI at the same rate is 414.72 MB/s. These values omit sensor implementation, framing, power, electronics, and switching limits. A low-rate peripheral survey plus high-rate central ROI can reduce modeled raw throughput, but only if the hardware can independently skip peripheral conversion and readout.

At the exact 550 nm, f/15 Nyquist pitch (`4.125 µm`), the ideal 31,623² array is about `130.4 mm` wide with `179.4 arcsec` field; the 1440² ROI is about `5.94 mm` wide with `8.17 arcsec` field. The Airy diameter is `20.13 µm` (`4.88` pixels). These calculations quantify sampling and packaging geometry only.

## Reproducibility

All commands were run from `D:\Git\physics\TRUTH-X` through the RTK wrapper:

```text
rtk proxy python analysis/record_c03_run.py
rtk proxy python analysis/record_c02_run.py
rtk proxy python analysis/record_focus_center_run.py
rtk proxy python analysis/record_c03_mle_run.py
```

The C03 model ran with Python 3.14.7 and NumPy 2.5.4. Current protocol SHA-256: `7f3f07c6cf1280d52d1a96a20c81f9ce7b53f7cd996e2e5d93184370a8894607`. The corresponding manifests report `simulated` or `reproduced` according to the type of evidence and all carry this protocol hash. There is no asserted repository revision for this isolated workspace. No CUDA, Gaia archive, laboratory sensor, or independent observational replay was used.

A local provenance audit confirmed that all four run manifests (C02, Focus Center budget, C03 point/disk, and C03 MLE) match the current protocol hash and the SHA-256 of their declared model input. The Focus Center result and run manifest were refreshed after adding the exact Nyquist-pitch row. No commit was created. A parent-level status listing contains many paths outside this workspace, so those unrelated working-tree states are not attributed to this iteration.

## Gaps and next actions

1. Replace the periodic-roll approximation with an explicit detector-bin integral under continuous subpixel offsets; quantify probability mass at focal-array boundaries.
2. Add off-axis sources, asymmetric pupil aberrations, finite science crops, nearby sources, and centering jitter before interpreting registration performance.
3. Compare one high-resolution sensor with separate survey/science sensors and a foveated layout at equal collecting aperture, photons, exposure, field coverage, and calibration budget.
4. Compute the appropriate mixed-state information bound for an extended incoherent source; do not compare a disk camera result to the pure point-source QFI as if they were the same input state.
5. Continue toward a calibrated C03 reconstruction and broader wavelength model. CUDA remains deferred until the CPU model has stable tests and measured hot spots.

**Decision:** retain Focus Center as the main architecture hypothesis, but do not claim a detector advantage or close C03. Continue with finite-crop and asymmetric-scene registration controls.

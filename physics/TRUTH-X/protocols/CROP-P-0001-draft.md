# CROP-P-0001 — Focus-Center Depth-Reconstruction Pilot

**Status:** draft for review; not preregistered or frozen.  
**Evidence class:** analytical and simulated until independent replay.  
**Scope:** C00–C03 pilot planning and acceptance criteria. No claim of instrument validation.

## 1. Research question

Under a declared photon, aperture, exposure, sensor, and calibration budget, can a forward model and blind estimator recover inverse distance `q=1/r` from optical wavefront curvature? Does a large survey sensor with a hardware-addressable ~2 Mpx Focus Center improve survey/readout efficiency compared with the same sensor read in full, without being misrepresented as adding physical depth information?

The pilot does not claim that a 2 Mpx crop can measure stellar distances at 1000 ly. The ideal point-source calculation is used as an upper-bound check, not as a performance prediction for a camera.

## 2. Hypotheses and falsifiers

| ID | Hypothesis | Control | Falsifier / negative outcome |
|---|---|---|---|
| P01 | The stable spherical-path implementation agrees with a high-precision direct-distance reference in its declared domain. | Independent Decimal calculation, on-axis and off-axis | Disagreement above preregistered tolerance, wrong `q→0` limit, or invalid-domain acceptance |
| P02 | The ideal point-source information calculation reproduces the stated analytical aperture table. | Independent equation implementation and dimensional check | Table mismatch beyond rounding or unexplained unit inconsistency |
| P03 | Without independent focus calibration, source curvature and instrument defocus are not separately identifiable in the declared additive-offset model. | Rank/SVD and profile likelihood | Estimator returns finite, calibrated-looking precision despite exact rank deficiency |
| P04 | Independent calibration constrains `q` according to its declared uncertainty. | Linear Gaussian control, then C03 forward-model calibration | Reported uncertainty fails coverage or does not respond to calibration precision |
| P05 | Hardware ROI reduces readout/data movement under a mixed survey/science cadence. | Full-frame readout at the same science cadence; digital crop | Claimed gain ignores survey cadence, conversion activity, data loss, or switching overhead |
| P06 | A 1440² science crop is sufficient for specified modeled scenes and margins. | Crop-size ablation including PSF, defocus, neighbors, jitter | Flux/information loss or bias exceeds frozen tolerance at the chosen crop size |

## 3. Frozen pilot grid (proposed)

These values become frozen only after review and a dated protocol revision.

| Dimension | Pilot values |
|---|---|
| Distance | 10, 100, 300, 1000 ly nominal; 1200 and 1500 ly stress margins; `q=0` plane-wave control |
| AB magnitude | 0, 5, 10, 15, 20 |
| Source morphology | point; uniform disk; limb-darkened disk in C03 extension |
| Wavelength/flux model | flat AB Fν over 500–600 nm; 550 nm representative wavelength only for the monochromatic check |
| Pupil | unobstructed circular aperture for analytical checks; later add obstruction/segments |
| Aperture | 10 m worked case plus analytical inverse-design diameters; do not imply a built telescope |
| Exposure/throughput | 3600 s and 0.5 for §5 reproduction; vary only in separately declared sensitivity runs |
| Sensor | 1440×1440 science ROI; survey plane up to 31,623×31,623 samples only as geometry/data-rate scenario |
| Calibration | known focus; unknown additive defocus; independent Gaussian calibration control |
| Margins | report 1200/1500 ly separately from nominal-range outcomes |

## 4. Data separation and blind-evaluation rule

The estimator input may contain simulated counts/fields, declared instrument settings, and independently generated calibration observations. It may not read source distance, synthetic truth labels, Gaia/reference posterior, hidden source IDs that encode distance, truth-dependent PSF/cache keys, or evaluator labels. Evaluation labels are opened only after estimator and thresholds are frozen. Development/validation/holdout splits are grouped by source system and sky scene, never by individual photons.

Catalog distances are reference estimates, not exact truth. Any later catalog-assisted estimator must be reported separately from curvature-only reconstruction.

## 5. Primary endpoint and reporting

Primary estimator target: `q=1/r`, with units and scale declared for every run. Report bias, RMSE, interval coverage, uncertainty calibration, fraction of non-identifiable/abstained results, and elapsed observation time including survey, centering, switching, and calibration overhead. Convert to `r` only when the uncertainty distribution supports that transformation; do not invert noisy `q` estimates without reporting the induced bias and interval behavior.

For every candidate, report marginal information after nuisance parameters, photon throughput, detector/readout costs, and calibration information separately. If the Fisher matrix is singular or ill-conditioned, report rank/singular values and profile likelihood; do not force a matrix inverse or silently apply a prior.

## 6. C00–C03 execution gates

| Gate | Required evidence before proceeding |
|---|---|
| C00 | Review this draft; freeze protocol version, tolerances, parameter grid, split policy, command/environment manifest |
| C01 | Host-grouped seed identity roster plus leakage-safe observation/reference schemas; actual scene inputs, uncertainties, and population extension remain separate requirements |
| C02 | Stable geometry, Decimal agreement, `q=0`, on/off-axis residual checks, §5 reproduction, calibration rank/profile control, equivalent path budget |
| C03 | CPU pupil/propagation model for point and incoherent uniform disk; pixel integration/pitch and half-pixel registration sweeps, energy accounting, derivative checks, pupil/disk quadrature convergence, high-signal MLE plumbing control; low-SNR, off-axis registration, finite-crop, and mismatch validation remain open |

No gate passes from a plotted image alone. Record unsuccessful runs, null information, and blocked items with reasons.

## 7. Numerical tolerances to propose at freeze

Initial candidates for preregistration, subject to a reviewed numerical study:

- Stable geometry vs high-precision reference: relative error ≤ `1e-12` where reference magnitude is nonzero, plus an absolute tolerance scaled to aperture geometry near nulls.
- Analytical table: aperture values within 0.01 m after rounding; photon-flux reproduction relative error ≤ `1e-9` for the specified constants and band convention.
- `q=0`: transverse curvature exactly zero in the implementation; plane-wave path difference equals `-n·x` to floating-point tolerance.
- Calibration control: rank changes as expected; marginalized uncertainty agrees with the analytic Gaussian result to relative error ≤ `1e-12`.
- Wave-optics tolerances must be frozen only after independent convergence studies; do not reuse these geometry tolerances as PSF/estimator acceptance thresholds.

## 8. Resource and claim boundaries

The reference scripts are CPU analytical tools. No CUDA execution, Gaia ingestion, optical bench work, or material solver is implied by this protocol draft. Full-sensor and ROI data rates are raw decimal calculations; actual conversion rate, link overhead, power, and detector feasibility require measured component data.

Any claim must carry one status: `proposed`, `implemented`, `reproduced`, `independently_validated`, `failed`, or `blocked`. Analytical reproduction is not physical validation.

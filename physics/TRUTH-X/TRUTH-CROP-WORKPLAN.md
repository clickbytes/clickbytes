# TRUTH-CROP — Iteration and Gate Plan

Status: working plan; not a frozen protocol or validation result.  
Nominal range: 10–1000 light-years (ly). The 1200 and 1500 ly cases are stress-test margins outside the nominal range.

Gate status: **0/16 formally closed**. C00–C02 have draft artifacts and analytical reproductions, and C01 now has a host-level identity roster; review/freeze and full exit criteria remain incomplete. Independent physical validation: none.

## Focus Center architecture

The main design hypothesis is now a **large survey sensor plus a small, hardware-addressable high-precision Focus Center**. The full sensor may have 100–1000 Mpx or more; one target's precision measurement uses a programmable ROI around 1440×1440 (2.0736 Mpx). The peripheral area supports target discovery, orientation, tracking, centering, and selection of the next crop. It is not automatically part of the depth estimator.

Treat this as two functions: a **survey channel** and a **science channel**. Compare at least three implementations: (A) one sensor with low-rate survey and high-rate hardware ROI; (B) a separate survey sensor and small science detector with optical target routing; (C) a foveated or radial sensor with nonuniform sampling. A curved or hyperbolic detector surface is a separate physical design variable; it does not follow from ROI selection.

The supplement's geometry is consistent for square pixels and width `N·p`: 31,623² ≈ 1,000,014,129 pixels; at 5 µm pitch this is 158.1 mm across, while a 1440-pixel ROI is 7.2 mm. The pixel-count ratio is about 482:1 and the side-length ratio about 22:1. At 16 bits, the stated data volumes are correct in decimal units: 2 GB/frame and 200 GB/s for the full sensor at 100 FPS, versus 4.1472 MB/frame and 414.72 MB/s for the ROI. Record GiB units too where relevant because computer memory is often reported in powers of 1024.

A large sensor increases potential **image field**, not **collecting area**. Telescope aperture, focal length, field, étendue, focal-plane size/mass, and photons from the target remain separate variables. Hardware ROI can reduce readout, transfer, power, and compute costs; it does not add target photons or increase the fundamental depth information at fixed input state.

### Focus Center requirements and controls

1. Separate scheduling for survey (lower rate; binning/compression may be allowed) and science ROI (high rate, full-fidelity data). Include synchronization, dead pixels, rolling/global shutter behavior, ROI switching time, jitter, slew, centering, and post-routing calibration.
2. Set ROI margins from the PSF, intentional defocus, nearby sources, pointing jitter, and centering error. Do not treat 1440² as a fixed requirement until this budget is known. Clarify whether 2.0736 Mpx means active measurement area or the complete sensor/electronics region.
3. Compare hardware ROI, full-frame readout plus digital crop, separate science detector, and optical target routing at equal photon, observing-time, throughput, and calibration budgets. Report readout/compute savings separately from information gain.
4. A foveated/radial design needs a mapping from sky angle to sensor position, local pixel area, QE, and PSF. Higher center density does not imply more independent modes; compare against uniform layouts at matched total readout channels, angular coverage, photon budget, readout/compute/power envelope, and calibration cost.
5. Large sensor formats and very small pitches carry costs in routing, read noise, power, heat, fabrication yield, tiling, crosstalk, fill factor, flatness/curvature, and field calibration. “1000 Mpx” is a parameter to investigate, not an available component specification.
6. Verify that hardware ROI skips peripheral pixel readout/ADC, rather than only suppressing transfer to the host. Measure line time, active ADC/column count, sensor power, read noise, and lag after ROI switching. Scanning every row does not become a readout saving merely because data are discarded.
7. Separate target selection from focusing. ROI selection does not focus the telescope. Pointing, tip-tilt, or a relay moves the target image to the center; a focus actuator or phase diversity encodes depth. Each actuator has its own calibration, jitter, and overhead.

| Variant | What it tests | Main costs/risks | Condition to remain a finalist |
|---|---|---|---|
| A. One sensor, sparse survey + hardware ROI | Whether ROI reduces transfer/power while preserving pointing | ROI routing, dead time, rolling shutter, shared pitch/QE constraints, large focal plane | Measured system-level gain after electronics and switching overhead |
| B. Separate survey and science sensors | Whether task separation simplifies optimization and calibration | Additional optical path, photon routing/splitting, axis registration, thermal drift | Lower total cost or higher sensitivity without hidden science-photon loss |
| C. Foveated/radial sensor | Whether nonuniform sampling reduces cost while retaining Fisher information | Variable pixel response, reconstruction, harder geometric calibration | Better Pareto result at the same aperture, exposure, and nuisance model |
| D. Full readout + digital crop | Reference for compute and information | Full readout/data movement, full-frame read noise and power | Baseline; do not attribute hardware-ROI savings to it |

Do not select an architecture by MB/s alone. Track full-frame readout rate, science ROI rate, energy/frame, time from target command to first valid frame, photon loss in routing, science throughput, crop-position uncertainty, and total information after nuisance marginalization. If component data are unavailable, keep them as explicit simulation ranges rather than product claims.

### Sampling check: 10 m, f/15 example

At λ=550 nm, the simple image-plane Nyquist condition is approximately `p ≤ λ(f/D)/2 = 4.125 µm`. A 5 µm pitch is slightly undersampled by this criterion; 2 µm is oversampled. The Airy diameter is about 20.13 µm, so 560 nm pitch gives roughly 36 samples across it. Such oversampling may help a particular estimator but does not imply 36 times more independent information. For 100/50/10 nm pitches, first model a realizable photodiode and readout architecture instead of treating pitch as a practical detector specification.

The supplement's f/15 fields agree with `FOV ≈ Np/f` at small angles. The omitted 10 nm case is about 0.435 arcsec for the full sensor and 0.0198 arcsec for the 1440-pixel ROI. These are ideal focal-plane fields; relay optics, distortion, curvature, and vignetting need their own model.

The [Focus Center calculator](analysis/focus_center_budget.py) reproduces these dimensions and data rates. It uses 31,623² = 1,000,014,129 full-sensor pixels and 2,073,600 ROI pixels. At 16 bits and 100 FPS it returns 200.003 GB/s for the full array and 414.72 MB/s for the ROI. These are raw decimal rates and exclude framing, error correction, and link multiplexing. At f/15, 5 µm slightly exceeds the Nyquist pitch; 2 µm yields about 10 pixels per Airy diameter, and 560 nm yields about 36.

The calculator now includes the exact 550 nm, f/15 Nyquist pitch, `4.125 µm`, as a reference row. At that pitch, a 31,623² array spans about `130.4 mm`, covers `179.4 arcsec` at a 150 m focal length, and the 1440² center covers `8.17 arcsec`; the ideal Airy diameter is `20.13 µm` or `4.88` pixels. This confirms the field/size trade-off in the supplement at the sampling threshold. It does not show that a 1 Gpx format of this physical size, pitch, readout rate, and optical quality is manufacturable or available. Smaller pixels can narrow the field unless the focal length or relay changes, and a relay cannot remove étendue, distortion, or calibration constraints.

| Pitch | Full 31,623² field | 1440² center field | Interpretation |
|---:|---:|---:|---|
| 4.125 µm | 179.4 arcsec | 8.168 arcsec | Nyquist reference at 550 nm and f/15 |
| 560 nm | 24.35 arcsec | 1.109 arcsec | Strongly oversampled relative to that reference |
| 100 nm | 4.35 arcsec | 0.198 arcsec | Very narrow acquisition field |
| 10 nm | 0.435 arcsec | 0.0198 arcsec | A megapixel count alone does not make this a wide-field survey detector |

The table makes the architecture trade explicit: a uniform ultra-fine-pitch array can have a smaller angular survey field than the central measurement needs. Foveated sampling or separate survey optics may therefore be necessary for acquisition; they still need to be compared at equal photon, throughput, and calibration budgets.

The 482:1 pixel-count ratio applies only when comparing full-frame and ROI readout at the same FPS. For a mixed schedule with a 100 FPS science ROI and non-overlapping survey reads of the peripheral pixels, the calculator gives aggregate raw rates of 0.614, 2.411, and 20.374 GB/s for full-sensor survey at 0.1, 1, and 10 FPS respectively. Relative to full-array readout at 100 FPS, these are about 326×, 83.0×, and 9.82× reductions. The real system benefit depends on survey cadence, ROI duty cycle, and whether the sensor truly skips peripheral conversion.

## Five-level dependency graph

```mermaid
flowchart TD
  G0[Program decision: recover q=1/r within a declared budget]
  G1A[C00: protocol, hypotheses, metrics, scope, margin]
  G1B[Audit repository, sources, licenses, and resources]
  G2A[C01: frozen scenes and leakage-safe splits]
  G2B[C02: stable geometry and information bound]
  G2C[Run contracts, units, hashes, seeds]
  G3A[C03: independent CPU forward model]
  G3B[C04-C05: survey/crop scheduler and optical families]
  G3C[C06/C08: sensor, photons, noise, and nuisance]
  G3D[C09-C10: material requirements and candidates]
  G4A[T00-T06: geometry, PSF, calibration, identifiability]
  G4B[C07/T17: CUDA after profiling and CPU parity]
  G4C[C11: local Maxwell model and independent solver]
  G4D[C12: blind estimation, bias, RMSE, coverage, abstentions]
  G4E[C13: Pareto optimization]
  G5A[C14: independent laboratory/archive replay]
  G5B[C15: engineering dossier or no-go map]
  G5C[Report nominal 10-1000 ly and separate 1200/1500 ly margins]
  G0 --> G1A
  G0 --> G1B
  G1A --> G2A
  G1A --> G2B
  G1B --> G2C
  G2A --> G3B
  G2B --> G3A
  G2B --> G3D
  G2C --> G3A
  G3A --> G3B
  G3A --> G3C
  G3B --> G3C
  G3D --> G4C
  G3A --> G4A
  G3C --> G4A
  G3A --> G4B
  G3C --> G4D
  G4A --> G4D
  G4B --> G4E
  G4C --> G4E
  G4D --> G4E
  G4E --> G5A --> G5B --> G5C
```

Levels describe dependency layers, not a calendar. A verified negative result may close a gate; missing data or missing implementation is `blocked`, not `failed`.

## Gate cards

| Gate | Scope | Closure evidence | Does not count |
|---|---|---|---|
| C00 | Charter, source versions, resources, preregistration | Frozen protocol with hypotheses, metrics, splits, budgets, and falsifiers | Program description alone |
| C01 | Small scene set and separation of reference, synthetic truth, observations | Manifest with units, provenance, hashes, group/sky splits, leakage check | Reference catalog exposed to blind estimator |
| C02 | Stable spherical geometry and ideal information bound | Independent reproduction of selected §5 values, `r→∞`, edge cases, calibration-rank test | Matching the table without independent check or null test |
| C03 | CPU pupil/propagation/defocus for point and disk | Controls, energy accounting, grid and derivative convergence | Image that merely looks plausible |
| C04 | Survey-to-Focus-Center scheduler and crop cost | Time/light budget, hardware-vs-digital ROI, fixed/random/adaptive baselines, selection audit | Gain computed only on successful crops or omitted centering overhead |
| C05 | A0–A8 optical families | Geometric/wave model of finalists, throughput and envelope | Treating baseline as collecting area |
| C06 | Survey sensor + Focus Center, sensor geometries and mode readout | T07–T09 at equal photons, time, loss, calibration, channel/readout budget, and required angular coverage; hardware/digital/foveated ROI comparison | Assuming pixels/channels are independent without evidence |
| C07 | CUDA backend | T17: CPU/GPU correctness, end-to-end profile, memory, justified crossover | Kernel-only timing without transfer, solver, and I/O |
| C08 | Full detector and nuisance model | Background, noise, saturation, extended/binary sources, photon accounting, mismatch tests | Applying Poisson-only model outside its regime |
| C09 | Material requirements | Required optical operator and tolerance budget derived from instrument model | Material ranking before the required response is known |
| C10 | Candidates and provenance | Existence status, response model, uncertainty, license, explicit gaps | Replacing `unknown` with ideal parameters |
| C11 | Local EM simulation of structures | Loss balance, convergence, passivity, independent solver control | Refractive index or gain alone as evidence of benefit |
| C12 | Blind `q` estimation | Frozen estimator, held-out scenes, bias/RMSE/coverage, abstentions, no leakage | Metrics only on easy or selected scenes |
| C13 | Joint optimization | Pareto front, explicit constraints, rejected configurations | One unjustified aggregate score |
| C14 | Independent replay | Data and calibration independent of generator, complete provenance | Missing data described as negative validation |
| C15 | Engineering dossier/no-go | Reproducible designs, evidence, limits, next decision | Feasibility claim based only on synthetic simulation |

## First iterations

### Iteration 0: locate and audit the project

1. Confirm the actual repository directory; read local `AGENTS.md`, README, and working-tree status.
2. If `.codegraph` exists, use it for symbol relationships before broad searches.
3. Do not change sibling repositories, add gitlinks, or download Gaia for this first pass.
4. Record commit, dirty files, Python/.NET/CUDA availability, and execution constraints in the run manifest.

### Iteration 1: C00

Freeze the pilot around `q=1/r`; SI units inside the solver; separate point and disk scenes; nominal distances 10, 100, 300, and 1000 ly plus 1200/1500 ly margins; AB magnitudes 0, 5, 10, 15, and 20; and known/unknown calibration variants. Set numerical tolerances, seed policy, group splits, and abstention criteria in advance. Do not freeze population assumptions without a frozen catalog.

### Iteration 2: C02

Implement stable path difference with tilt separated from curvature; check `q=0`, small/large `q`, off-axis coordinates, and `r→∞`. Derive analytic derivatives with respect to `q`. Compare against an independent higher-precision implementation on small cases. Reproduce representative §5 values and record units, inputs, tolerances, and absolute/relative errors.

For identifiability, use an observation model depending on `q + δ_inst`. Show the Jacobian rank deficiency when `δ_inst` is unknown, then show how independent calibration constrains uncertainty according to its declared error. This is an identifiability control, not an instrument demonstration.

### Iteration 3: C03

After C02, build a small CPU model: circular pupil, point source then disk, focus and intentional defocus, propagation to detector. Compare the best image estimator on one plane, phase diversity on a flat sensor, a multi-plane baseline, and the appropriate information bound. Hold input photons fixed; charge beam splitting, losses, and calibration time to each option. Start with 64²–256² and increase grids only for convergence checks.

## Reproducibility and evidence

Every result should identify protocol/gate, code revision, config/hash, seed, input photons, exposure and overhead, calibration model, precision, result/error, evidence status (`proposed`, `implemented`, `reproduced`, `independently_validated`, `failed`, `blocked`), and a reproducible command. A synthetic plot without these fields is illustrative, not evidence.

The companion [CROP-P-0001 draft](protocols/CROP-P-0001-draft.md) turns C00–C03 into a reviewable pilot protocol. Its parameter values and tolerances remain proposals until reviewed and frozen; the draft does not claim preregistration.

Run provenance is stored separately in [C02-analytical-run-001.json](results/crop/C02-analytical-run-001.json) and [Focus-Center-budget-run-001.json](results/crop/Focus-Center-budget-run-001.json). Both manifests identify the interpreter, command, timestamp, input hashes, and the lack of an asserted repository revision.

## C03 point-source CPU prototype

The [C03 scalar FFT model](analysis/crop_c03_point_source.py) and [run manifest](results/crop/C03-point-source-run-001.json) implement a monochromatic, unobstructed, uniformly illuminated circular pupil, zero-padded focal plane, and ideal intensity pixels formed by integrating 2×2 fine samples. The pixel pitch is nominally Nyquist (`λf/(2D)`). The model differentiates the Fourier-propagated field analytically with respect to edge optical-path coefficient and evaluates Poisson Fisher information on the normalized PSF. It includes a point source and an incoherent uniform-brightness angular disk. This remains a numerical camera model, not a sensor specification.

At 550 nm, the in-focus image at zero added defocus has a numerical Fisher value effectively zero relative to the quantum bound (ratio below `2e-31` after pixel integration), consistent with the symmetric intensity null. A known ±λ/8 edge phase-diversity setting yields pixel-integrated classical information of about 20.12–20.19% of the discrete-pupil pure-state QFI per photon; fine focal-plane sampling without pixel integration retains about 29.6–29.7%. The ± settings agree closely. Between 64² and 256² pupil grids, the pixel-integrated Fisher value changes by about 1.1%; discrete-pupil QFI also approaches the continuum value as the circular pupil raster is refined. Parseval/flux error is below `3e-16` for all three grids.

For a uniform, mutually incoherent disk integrated with 4 radial × 8 azimuthal source nodes, the 256² pupil run gives pixel-integrated phase-diversity Fisher values of `8.7466e12`, `8.4095e12`, `5.1565e12`, and `2.9755e12 m^-2` per photon for radii `0.01`, `0.1`, `0.5`, and `1.0 λ/D`. Relative to the point-source value `8.7503e12`, these are approximately 1.000, 0.961, 0.589, and 0.340. This is a controlled sensitivity sweep, not a claim about real stellar angular radii. Increasing disk quadrature from 4×8 to 8×16 changed the 256² result by `5.6e-8` at radius `0.5 λ/D` and `4.62e-4` at `1.0 λ/D`; the point-source QFI is not applied as a bound to this mixed state.

At 256² and a point source, the focal-plane pitch sweep gives `1.2905e13`, `8.7503e12`, and `6.3783e12 m^-2` per photon for pixel pitches `0.25`, `0.5`, and `1.0 λ/D`. Relative to Nyquist (`0.5 λ/D`), 2× finer sampling gains about 47.5% Fisher information per photon in this ideal camera, while 2× coarser sampling loses about 27.1%. This comparison omits the added channel count, pixel read noise, detector size, and data-rate cost; it does not establish that finer pitch is the better system design.

A first pixel-registration sensitivity check shifts the Nyquist pixel-bin origin by zero or one fine focal-plane sample (half a detector pitch) in x and/or y. For this centered, rotationally symmetric source/pupil and symmetric phase-diversity model, the point-source Fisher value is unchanged to numerical precision at 64²–256² pupil grids (largest displayed difference is below `3e-16` relative). The probability mass on the outermost fine-sample boundary, which can wrap under the periodic array roll, is `5.42e-5`, `1.35e-5`, and `3.38e-6` at 64², 128², and 256² pupil grids respectively. This is an expected symmetry control, not evidence that registration never matters. Off-axis targets, asymmetric aberrations, detector defects, finite ROI clipping, and centering jitter break the symmetry and remain unmodeled. Explicit finite detector-bin integrals and arbitrary subpixel offsets are still needed before treating registration as characterized.

As a numerical check, the Nyquist-pixel Fisher calculations are unchanged at the reported precision when the pixel-probability inclusion cutoff is varied from `1e-16` to `1e-12` (including `1e-14`, the default) for the point source and the tested uniform-disk radii at 256². This indicates the displayed values are not driven by the current low-probability cutoff across that interval. It does not replace convergence tests for pupil sampling, FFT extent, subpixel integration, or a more realistic detector.

Using the C02 flux model for 10 m, 1000 ly, 10 AB mag, 1 h, and 50% throughput gives `1.4124e11` photons in the 500–600 nm band and an edge-curvature path of `1.3213e-18 m`. Combining that band-integrated count with the monochromatic 550 nm phase-diversity Fisher value predicts SNR `1.47e-6`, about 44.8% of the ideal point-source QFI SNR `3.275e-6`. This mixed-band/monochromatic number is an indicative scale only; a valid broadband result must integrate wavelength-dependent response and information. It nevertheless confirms this ideal image measurement does not remove the severe photon/information limit.

A separate [synthetic Poisson MLE debugging run](results/crop/C03-poisson-mle-run-001.json) fits a deliberately enlarged edge-path signal of `0.0123 λ` from 200 paired phase-diversity simulations at 200,000 photons total. With known focus calibration, RMSE is `7.44e-10 m` versus local CRLB `7.53e-10 m` (`RMSE/CRLB=0.988`); bias is `7.76e-11 m`. This verifies the estimator/likelihood plumbing in a high-signal synthetic regime only. The injected signal is many orders above the 10 m, 1000 ly curvature; generator and estimator share the same model; this does not establish low-SNR stellar recovery, model-mismatch robustness, or interval coverage.

Interpretation is limited: the phase-diversity result shows that this specified ideal, Nyquist-pitch pixel measurement accesses some local curvature information, with a measurable loss relative to the oversampled mathematical image and sensitivity to source extent. It does not show a distance estimate, finite-SNR recovery, calibration robustness, a detector advantage, or performance for a realistic thermal star. Pixel-grid registration phase, read noise, QE, background, and finite detector crop are not modeled. The source-curvature coefficient and an uncalibrated instrumental defocus in the same pupil mode remain degenerate. Next C03 work is to refine disk quadrature, vary pixel registration/crop, and compare a same-photon image-plane estimator with the applicable mixed-state bound and independent calibration.

### C02 analytical check completed in this workspace

The standard-library script [analysis/crop_c02_reference.py](analysis/crop_c02_reference.py) was run with `rtk proxy python D:\Git\physics\TRUTH-X\analysis\crop_c02_reference.py`. It reproduced the AB=0 photon flux (`9.9909834598e9 photons m^-2 s^-1`), all 25 aperture values in §5 to 0.01 m, and SNR `3.27512e-6` for 10 m, 1000 ly, 10 AB mag, and one hour. For a 5 m pupil radius at 1000 ly, curvature was `1.3212510425e-18 m`. The stable `q=1/r` expression returned `1.3212510425307692e-18 m`; an independent direct-distance computation using 80-digit `Decimal` returned `1.32125104253076921136e-18 m`. The plane-wave limit `q=0` and the paraxial limit were also checked.

The 1200/1500 ly stress table is emitted separately. At 10 AB mag and SNR=100, ideal aperture diameters are 3321.38 m and 3577.84 m, compared with 3125.53 m at 1000 ly. These are analytical model outputs, not instrument feasibility or physical validation.

The C02 script also includes a dimensionless identifiability control with observation `z_obs = q_scaled + δ_inst` and an independent calibration observation of `δ_inst`. Without calibration the two parameter columns are identical and the Fisher matrix has rank one. With observation σ=1 and calibration σ=0.1, the determinant is about 100 and the marginalized `q_scaled` uncertainty is 1.00499, matching `sqrt(σ_obs² + σ_cal²)`. This is a linear algebra control, not a physical sensor model; C03 must replace it with derivatives from the forward model.

The same Gaussian control profiles over `δ_inst`: with no calibration, the profile χ² is flat in `q`; with calibration σ=0.1 and observation σ=1, the profiled χ² at `q_scaled=1` is 0.9901 and the best-fit offset shifts by `−q/101`. This explicitly checks the likelihood behavior expected from the rank test.

For 10 m aperture, 1000 ly, and a 1% relative `q` target, the ideal edge-curvature path is `1.32125e-18 m`, so a calibration contribution alone would need equivalent edge-path uncertainty no larger than `1.32125e-20 m`. This is a path-equivalent uncertainty budget under the simple model, not a required actuator travel or a claim that such calibration is achievable.

### C01 source-seed audit and smoke roster

The parent TRUTH repository is present read-only at `D:\Git\physics\TRUTH`; its `.codegraph` index is absent, so the scoped files and frozen catalogue protocol were read directly. The frozen seed hash is `42da5d3129ad4771519b40d71c302811963dabd24112872126434bb22823d6cf`, matching its source manifest. The seed contains 100 object records, 94 exoplanet records grouped under 48 unique host labels, and 27 multi-planet hosts. The catalog distances span approximately 4.24–48.88 ly. Therefore it is useful only as a small identity/geometry smoke roster; it cannot represent the nominal 100–1000 ly range.

The builder [analysis/build_seed_smoke_roster.py](analysis/build_seed_smoke_roster.py) produced eight unique host-level entries selected as nearest/median-index/farthest within `<10`, `10–25`, and `25–50 ly` bins (duplicate indices removed). The observation roster [sources/crop/dev_observation_roster.json](sources/crop/dev_observation_roster.json) contains opaque target IDs only. The separate [protected reference map](sources/crop/protected_dev_catalog_reference.json) contains host names, member planet IDs, and catalog system distances. Its [manifest](sources/crop/dev_seed_roster_manifest.json) records source hashes and limitations. No observations or synthetic scenes were generated. The fixture is **not blind** because both files are in the same workspace, and it is not a representative sample.

C01 remains open: the seed has no sky coordinates, photometry, spectra, stellar radii, epochs, or distance uncertainties, and the 100–1000 ly population still needs a separate versioned source and selection protocol. Do not feed the protected distance map to an estimator.

An off-axis check also compares the transverse curvature residual after tilt removal against an 80-digit direct-distance `Decimal` calculation: `1.1500169074187815e-18 m` versus `1.1500169074187816044e-18 m`. The total path difference is dominated by the ~1.8 m geometric tilt in this example, so adding the tiny curvature back to that FP64 value loses it to rounding. The wave-optics implementation must keep tilt/reference and curvature as separate terms, as required by the proposal, instead of expecting a single FP64 total-path value to preserve both scales.

### Ideal point-source bound derivation and scope

For a uniformly illuminated circular pupil of diameter `D`, define `u=4ρ²/D²`. Uniform photon density over pupil area makes `u` uniform on `[0,1]`, so `Var(u)=1/12`. The on-axis curvature path is `W = D² q u/8`, giving phase `φ = kD²q u/8`, where `k=2π/λ`. In a pure spatial state, the single-photon quantum Fisher information for `q` is `4 Var(∂φ/∂q) = (kD²/8)²/3`. With `Nγ` independent photons, the ideal local SNR is `q√(Nγ F_Q)`, which reduces to the expression used by the proposal.

The reference script now computes this QFI expression independently from the tabulated SNR formula and checks agreement for the 10 m, 1000 ly, 10 mag example at relative tolerance `1e-14`.

This calculation assumes a point source in a pure spatial mode, known pupil and phase reference, ideal loss accounting through the chosen photon flux/throughput, and a measurement capable of accessing the relevant spatial phase information. It is not automatically the attainable Fisher information of an intensity camera, an extended thermal stellar disk, a binary, a noisy detector, or an instrument with unknown aberrations. C03/C08 must calculate those models explicitly and compare the chosen measurement to the correct bound for the same input state and nuisance parameters.

### Risk register

| Risk | Early check | Response |
|---|---|---|
| Curvature below photon noise for practical scale | C02 information bound and scaling | Report required aperture/time/calibration; do not assume material gain |
| Degeneracy with defocus/aberrations | Fisher rank, profile likelihood, uncalibrated test | Add an independent observable or report non-identifiability |
| Point-source model overstates performance | Disk, limb darkening, binaries, spectral variants | Stratify by source type and allow abstention |
| Crop gain comes from selection bias | Fixed/random scheduler controls and accounting of all attempts | Report completeness and total survey time |
| More pixels do not add information | Fisher per photon/channel vs channel count | Reduce channels and preserve negative result |
| GPU slows end-to-end run | Paired CPU/GPU benchmark including I/O | Keep CPU dispatch below measured crossover |
| Truth leakage | ID permutation, masks, data-path audit | Block blind evaluation until fixed |
| Beyond-1000-ly margin misreported as achieved range | Separate 1000/1200/1500 ly report fields | Treat margins only as stress tests |

## Iteration report format

1. **Done:** files, commands, configurations.
2. **Evidence:** numbers, logs, hashes, gate-specific checks.
3. **Failure/negative result:** falsifier or explicit missing data.
4. **Gaps:** what blocks the next gate and whether it is data, model, resources, or identifiability.
5. **Decision:** continue, revise model, change scope, or close gate with a negative result.
6. **Progress:** closed gates / 16; report independent validation separately.

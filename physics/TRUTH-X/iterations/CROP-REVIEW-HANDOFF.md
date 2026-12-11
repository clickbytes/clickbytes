# Focus Center pilot review handoff

## Proposed change for review

Add a reproducible finite-crop and optical-mode simulation package. It separates relative readout efficiency from absolute astronomical range and gives a few concrete candidates for a controlled bench comparison.

| Review area | Evidence | Claim boundary |
|---|---|---|
| Centering and crop width | [Parity run](../results/crop/C04-pixel-parity-run-001.json), [coordinate derivation](CROP-ITERATION-002.md) | 9 × 9 passes at sampled offsets under local point-source assumptions; it has limited margin |
| Morphology | [Resolved disks](../results/crop/C04-resolved-nuisance-run-001.json) | 5 λ/D fails for the radius-1 λ/D control; 8 λ/D is the wider control |
| Calibration and diversity | [Radius fitting](../results/crop/C04-disk-radius-nuisance-run-001.json), [split and drift](../results/crop/C04-imbalance-check-run-001.json) | Balanced signed diversity cancels local coupling to shared symmetric morphology; a common focus shift still aliases curvature |
| Optical mode readout | [Matched](../results/crop/C03-two-mode-readout-001.json), [fixed mismatch](../results/crop/C03-two-mode-mismatch-001.json), [brightness and pointing profiled](../results/crop/C03-two-mode-nuisance-001.json) | Ideal mathematical comparator. Two ports can lose identifiability off axis. Three-port retention depends on the optical response and auxiliary references |
| Astronomical range | [Geometric comparator](../decisions/CROP-RANGE-COMPARATOR.md) | Analytical requirements only; does not establish a validated instrument |

Review the two narrow claims most likely to be overread. The 9 × 9 result uses a recentered image on a parity-matched lattice. The 95% threshold is relative to each matched full detector and does not imply useful absolute astronomical SNR.

The finite-error recovery control conditions on captured counts to remove unknown brightness while using incident-budget binomial thinning to preserve collection losses. A template fit supplied with the true pointing is a known-pointing control. It does not empirically verify the local Fisher result with centroid profiled, or demonstrate coverage under pointing error.

An independent noiseless conditional-likelihood check used the 10 × 10 point-source template, true pointing (0.50, 0.50) pixels, and injected curvature 0.00473 waves. The fitted curvature minus truth was about −0.000002 waves with the correct pointing, +0.00240 waves with assumed pointing (0.45, 0.45), and +0.00867 waves at (0.40, 0.40). With (0.25, 0.25) the fit hit the +0.025-wave search boundary, so that last case does not estimate a finite bias. This is a deterministic stress of a deliberately restricted estimator using a 41-point curve from −0.015 to +0.025 waves in 0.001-wave increments. It motivates fitting or independently measuring centroid rather than translating local Fisher retention directly into a pointing tolerance.

The [direct ROI propagator](../analysis/crop_roi_fourier.py) gives a cheaper path to that joint fit. At grid 128, 9 × 9 pixels, eight samples per pixel axis, defocus 0.12973 waves and pointing (0.5, 0.5) pixels, it matches the FFT bin probabilities to 2.8 × 10⁻¹⁷ absolute. Against central differences of step 10⁻⁵ in each coordinate, relative derivative errors were 2.7 × 10⁻¹⁰ in defocus and 4.5 × 10⁻¹¹ and 5.1 × 10⁻¹¹ in the pointing axes. These are spot checks at the specified ideal pupil and sampling, not an end-to-end speed benchmark.

An illustrative in-process timing at that same setting, ten calls per implementation, measured medians of 5.34 ms for the preplanned direct ROI operator (including three derivative fields) and 173 ms for the existing point-source template (full padded FFT followed by crop, probabilities only). The comparison excludes direct operator construction and fit overhead. It is not a fair general FFT comparison or a dispatch threshold for larger crops.

Bench recommendation: compare balanced image diversity with a three-port optical mode demonstrator. Log independent alignment telemetry and a focus reference for both. On the mode branch include a two-port ablation and score per incident photon and per elapsed second. Calibrate at the matched reference, then retain fixed modes during the off-axis sweep so the test measures tolerance and not the quality of an oracle retuning step.

The [hybrid sweep](../results/crop/C03-hybrid-identifiability-001.json) gives a concrete case for spending a small share of the photons on an image to identify pointing. It also provides a hard mismatch where the image alone wins. Review an alignment-telemetry gate against the camera fallback on held-out scenes before choosing the switch. Score the cost of false activations separately from opportunities missed by conservative thresholds.

Telemetry policy review found that the first run's arithmetic mean of scene-by-scene ratios was dominated by camera nulls. Hold this run outside the accepted evidence set until the balanced-camera rerun is reviewed. Aggregate information over the same scene weights before dividing, also report downside per non-null scene, and give absolute information for null cases. Threshold integration requires a convergence check because the binary switch has a discontinuity.

The [final balanced-camera, three-port mode-only switch](../results/crop/C03-telemetry-hybrid-001.json) removes the null-denominator problem and underperforms camera-only at both modeled throughputs. The synchronized source hash passes the run audit. A conservative operational choice at this stage is balanced camera by default, with mode experiments run as ablations. The strongest verified synthetic evidence for compact image crops now includes the [fit-based coverage run](../results/crop/C04-fitted-coverage-001.json), which reports no unusable fits in 600 trials at one matched-model scene, and a separate [pupil-mismatch run](../results/crop/C04-obstruction-mismatch-coverage-001.json) that demonstrates under-coverage when the pupil is wrong.

Audit checkpoint: all 21 records recognized by the script-hash audit match their declared current sources and checked dependencies. The fitted-coverage percentages reproduce from the stored trial flags. The direct spectral output has captured fractions in the physical range, and ideal tagging never reduces reported profiled information in the matched cases at this checkpoint.

Closing checkpoint: all 29 recognized records match their current source and checked dependency hashes. The broad results are summarized in [Findings](../FINDING.MD), with [reproduction commands](CROP-REPRODUCTION-INDEX.md). The last two numerical workstreams yielded a resolved-band diversity comparison and a same-count clear-versus-annular estimator comparison. Both remain synthetic evidence. The repository destination is still unconfirmed and no GitHub write was made.

## Publication state

This is a local review handoff, not a published PR. TRUTH-X sits under the clickbytes/clickbytes worktree and can also be integrated into the separate clickbytes/TRUTH research project. Confirm destination before choosing a branch or writing remotely. Follow repository identity checks before any commit or authenticated write. No formal program gates are closed by this pilot.

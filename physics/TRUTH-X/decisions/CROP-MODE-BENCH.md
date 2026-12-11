# Mode readout bench criterion

For comparison per incident photon, let `f_img` be the measured image information as a fraction of input QFI. A mode channel with signal survival `η` and normalized readout efficiency `f_mode` breaks even when `η f_mode > f_img`, if its losses are independent of curvature and thus carry no signal. Use independent incident photon measurements and include rejected modes in the photon ledger. With unequal observing overhead, compare marginal information over equal wall time instead.

The current point-source camera uses about 20.1% of the ideal point-source QFI at the chosen diversity. Under the ideal assumptions, a perfect mode measurement could therefore provide about 5× the information or 2.23× the SNR. Even that ceiling does not materially change the 1000 ly feasibility gap. Lossy optics, uncalibrated mode mixing, source extent, and imperfect phase control can reduce the gain.

That comparison is against the original ±0.125-wave camera setting, not a fully optimized camera. The [diversity scan](../results/crop/C04-diversity-scan-001.json) finds roughly 45% of input QFI in the 10 × 10 crop at ±0.475 waves in its worst sampled ideal scene, and roughly 51% for 16 × 16 at ±0.575 waves. These would reduce the perfect-mode SNR gains to about 1.50× and 1.39× under the scan's assumptions. Carry the original setting as a control and re-optimize the camera under the same band, target size, alignment and calibration budget before claiming a mode advantage.

The break-even interval tightens quickly when the mode branch loses either throughput or duty cycle. For example, with 60% signal survival and half of elapsed time collecting science light, the mode projector needs to retain more than 67% of ideal local QFI to beat a lossless image reference collecting continuously at 20.1% of QFI. If the rejected-mode port is instrumented, include its counts and their uncertainties. If it is unobserved, exclude its score and allow incident flux to be uncertain unless independently measured.

## What to compare

- Use the same input pupil and source for the phase diversity camera and mode readout.
- Inject signed curvature offsets about a known operating point. Quote a local linear range as well as the derivative.
- Sweep pointing and brightness and repeat with external focus calibration disabled. Under the additive pupil model, both readouts must lose curvature identifiability when focus is free.
- Compare per-photon information before calibration and absolute uncertainty after calibration. Report elapsed acquisition, switching, and calibration time.
- Progress to an incoherent extended source only after the simple point-source accounting, nulls, and derivative controls are understood.

## Fixed-projector mismatch pilot

The [mismatch run](../results/crop/C03-two-mode-mismatch-001.json) compares fixed projectors with a direct image at corresponding simulated defocus and pointing. At residual 0.25 waves and zero pointing error, observing the rejected-light port retains about 99.9% of input QFI and needs about 49% of camera throughput to break even. Ignoring that port retains about 85.7% and needs about 57%. At residual 0.5 waves and 0.25 pixel pointing displacement, the corresponding throughput thresholds climb to about 65% and 93%. These are matched case ratios under known pointing and incident flux, with equal collection time. An unmeasured brightness, alignment feedback, or extra overhead can change the comparison. The rejected-light port is a candidate diagnostic, not a demonstrated hardware gain.

The port count gives a separate constraint. Two Poisson outputs with free incident brightness provide at most one independent relative-intensity observable. If that observable also varies with a free pointing parameter at the operating point, curvature can become unidentifiable without a pointing measurement, a deliberate probe, or another informative output. At perfect symmetry a pointing derivative may vanish, so local rank can look better than it does after misalignment. A third port supplies one more relative observable, but whether it separates curvature from alignment depends on the optical response. Test rank and absolute information off axis before assigning any gain to a port count alone.

The [nuisance run](../results/crop/C03-two-mode-nuisance-001.json) confirms the distinction in the ideal circular model. At residual 0.5 waves and offset (0.25, 0) pixel, both with unknown brightness and with focus known, the two-port fraction of QFI drops from about 54.1% for known pointing to numerically zero for free pointing. The three-port fraction drops from 83.4% to 51.5%. The circular model and radial projectors respond to pointing magnitude, so the two Cartesian pointing derivatives do not supply two generic independent directions in count space. A real asymmetry can change this rank. Preserve independent alignment telemetry and a separate focus reference in the bench comparison.

## Why use both signs of phase diversity?

For an ideal symmetric pupil, the centered image is even in total defocus. At equal and opposite known defocus settings, the first derivative with respect to the unknown signed curvature flips sign, while a common change in brightness or disk radius has the same derivative in both exposures. With equal photon allocation, matched detector responses, and a shared scene, those cross terms cancel locally. Fitting morphology should then cost less information than it does in a single plane. A focus offset still flips in the same way as curvature and remains degenerate. Drift, unequal throughput, and different crop masks can spoil the cancellation, so compare those cases explicitly before counting on it.

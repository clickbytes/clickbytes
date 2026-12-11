# Focus Center bench pilot

**Status:** proposed experiment. No physical run or instrument validation.

Use one source simulator and entrance pupil for the balanced image, fixed mode sorter, and hybrid branches. Use the same signed injected edge path, acquisition window, and held-out control scenes. Freeze the estimator and any telemetry switch before revealing held-out injection labels. Record measured input flux and distinguish commanded from independently measured pointing and focus.

| Ledger field | Required comparison |
|---|---|
| Exposure and throughput | Incident counts at the pupil, detector counts including the complementary port or its declared loss, and dead time |
| Timing | Acquisition, switching, measurement, rejected frames, calibration, retries, and elapsed time |
| Wavefront reference | Independent focus reading, interleaved calibration cadence, and estimated common and differential drift |
| Position reference | Independent x/y telemetry, brightness estimate or nuisance handling, and center origin for even/odd crops |
| Measurements | Balanced camera at 9, 10, and 16 Nyquist pixels, two-port ablation, third-port measurement, camera-only fallback |
| Stress cases | Controlled signed curvature, off-axis pointing, extended disk, finite band, unknown brightness, and known/unknown focus controls |
| Outputs | Curvature bias, RMSE and intervals, fraction of non-identifiable or rejected observations, information per incident photon, and information per elapsed second |

Use an initial same-model CPU control before claiming performance against physical drift. A candidate advances if the measured gain survives losses and time costs, the uncertainty estimate covers the calibration controls, and the gain remains visible off the calibration scene. The research question is whether the readout improves practical measurement, not whether the 1000 ly curvature claim follows from a bench-scale injection.

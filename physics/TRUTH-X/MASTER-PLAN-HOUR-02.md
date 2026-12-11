# TRUTH-CROP · adaptive second-hour plan

Decision: find the smallest useful Focus Center under explicit pointing and calibration assumptions.

```mermaid
flowchart TD
  A["1 · Confirm baseline and experiment contract"]
  B["2 · Build finite-crop, offset, and defocus model"]
  C["3 · Review flux, derivatives, and calibration rank"]
  D["4 · Sweep width and pitch after convergence"]
  E["4 · Repair sampling or clipping if convergence fails"]
  F["4 · Try a mode comparator if the retained-information curve plateaus early"]
  G["5 · Review evidence, document outcome, and publish PR"]
  A --> B --> C
  C --> D
  C --> E
  C --> F
  E -. repeat .-> C
  D --> G
  E --> G
  F --> G
```

| Window | Coordination decision |
|---|---|
| 0–10 min | Confirm repo identity and scope. Luna high owns implementation. Luna medium owns independent review. |
| 10–30 min | Measure flux and information per incident photon across finite crops. Keep output normalized to the same input budget. |
| 30–45 min | Review convergence and nuisance handling. Correct blocking defects before expanding the sweep. If calibration dominates, quantify its ceiling. |
| 45–60 min | Review the final diff and reproduction record, update findings, and push a scoped branch and PR after repository identity checks. |

Use 95% of the large-reference marginal information as the provisional sizing threshold. Report the pointing and focus conditions it covers. If the reference has zero marginal information, report non-identifiability and omit the retention ratio. Keep synthetic evidence separate from physical validation.

## Decision log

- Started implementation and independent review in parallel. Publication target is pending because this workspace is nested under a separate Git repository.
- Independent review caught fixed-size FFT padding and an incorrect conversion from detector pixels to focal samples. Fixed both with grid-relative FFT padding and continuous pupil tilt. Clipping is now compared with a full-frame measurement at the same offset.
- In the revised point-source pilot, 8 λ/D (16 × 16 Nyquist pixels) is the smallest tested width above 95% of the matched full-frame information across the four sampled offsets. Worst-case retention is 99.82% at 8 λ/D and 94.26% at 4 λ/D. These are known-offset, known-brightness results, not a sensor size recommendation.
- Next branch: refine focal-plane integration and fit pointing and brightness as nuisance parameters before using the threshold to rank hardware. Focus calibration is still a separate requirement.
- The expanded sampling review moved the threshold bracket to 4–5 λ/D. The 5 λ/D candidate also passed the preliminary nuisance check over four offsets. Continue on the focused parity branch below.

```mermaid
flowchart LR
  A["1 · Candidate bracket: 4–5 λ/D"]
  B["2 · Match 8, 9, 10 pixels on a common physical center"]
  C["3 · Refine integration and project out pointing and brightness"]
  D["4 · Stable crossing: retain smallest passing candidate"]
  E["4 · Unstable crossing: preserve bracket and isolate numerical or scene sensitivity"]
  F["5 · Record evidence and run the next discriminating scene"]
  A --> B --> C
  C --> D --> F
  C --> E --> F
```

The next scene should break the point-source assumption. Compare an incoherent disk or a neighboring source at the same incident budget and keep morphology assumptions explicit. Record before and after the focus calibration floor so absolute precision remains visible.

The disk control showed that 5 λ/D cleared the threshold for radius 0.4 λ/D but failed for radius 1 λ/D. The 8 λ/D reference passed for all tested disks. Maintain two active branches: an adaptive image crop for source extent and an ideal two-mode readout comparator to quantify what perfect mode selection could recover. The latter must include every incident photon in its accounting and retain the independent focus requirement.

The mode run then exposed an off-axis identifiability loss when only two ports are observed and alignment is free. The next comparison allocates photons between an image and a mode readout to see whether independent spatial information repays its photon cost. In parallel, the camera branch keeps detector pitch and physical optical path fixed across a 500–600 nm band and distinguishes tagged wavelength from an ordinary integrated image. These two branches test whether the design choices survive beyond the monochromatic, perfectly centered reference.

## Readout decision after the pilot

```mermaid
flowchart TD
  I["1 · Independent focus and field reference"]
  C["2 · Balanced camera as default"]
  M["2 · Three-port mode bench branch"]
  S["3 · Fit pointing, brightness, and curvature"]
  O["3 · Fixed projectors: sweep mismatch and lost photons"]
  V["4 · Verify fitted coverage and model mismatch"]
  T["4 · Test fixed allocation and telemetry gate on holdout"]
  D["5 · Advance only measured gain after calibration and time costs"]
  I --> C --> S --> V --> D
  I --> M --> O --> T --> D
```

The matched-model, fit-based interval check passed a limited scene-level sanity check with 200 repeats per crop. The next discriminating test is a deliberately misspecified pupil, not additional repeats of the same ideal scene. For the mode branch, preserve the negative mode-only switch result separately from any future hybrid policy. Use the same balanced camera baseline and aggregate information on the same scenes before comparing.

# TRUTH-CROP iteration 002

## Decision under review

Can the provisional 8 λ/D crop retain at least 95% of the matched full-frame information once pointing and brightness are fitted, and once detector integration is refined?

The corrected C04 pilot supports this width only for its four sampled offsets and its ideal monochromatic point source. At 8 λ/D the worst retention was 99.82% with known pointing and brightness. At 4 λ/D it was 94.26%. Both use Poisson information per incident photon.

## Review contract

1. Compare crop and frame at the same offset, integration grid, incident count, and nuisance model. Keep the cropped flux loss in the likelihood.
2. Refine pupil and focal-plane sampling independently. A stable pupil raster does not establish convergence of the pixel integral.
3. Use a weighted projection or rank-aware factorization for the pointing and brightness nuisance derivatives. Report absolute information as well as ratios and withhold the retention ratio when the reference is unidentifiable.
4. Report independently calibrated, perfectly known, and uncalibrated focus separately. Under identical curvature and focus modes, the science data alone cannot identify curvature.

### Calibration cross-check

Let J be the information about the combined edge-path coefficient after accounting for pointing and brightness and multiplying by the incident photon count. An independent focus measurement with variance s² gives marginal curvature variance 1/J + s² under the local additive model. A crop can therefore look nearly as good as the full frame when s² dominates, even though both measurements give poor absolute precision. Report the optical retention before this shared floor and the final absolute precision after it. With no independent focus information, the joint model is rank deficient.

## Coordination

Three Luna High reviews cover sampling, nuisance-aware sizing, and independent audit. The integration review will decide whether the provisional width survives those checks.

## What can change the decision

- **Photon throughput:** When source brightness is free, a change in total crop counts alone cannot distinguish brightness from curvature. For a single exposure with no background, fitting brightness leaves the conditional spatial Fisher information multiplied by the captured fraction. That is a useful independent check against the numerical nuisance projection.
- **Pointing:** In a centered, reflection-symmetric crop, the curvature derivative is even and each pointing derivative is odd along its own axis. A detector grid must respect those reflections before the numerical cross terms can be expected to vanish. Off-center crops can break the symmetry.
- **Focus:** Additional diversity planes can change the information about the sum of curvature and focus offset. If both still enter through that same sum in all planes, none of those planes lifts the calibration degeneracy.
- **Engineering margin:** If 8 λ/D passes and 4 λ/D fails after refinement, sweep actual integer detector widths between them before calling 8 λ/D optimal. The current width grid can only identify the smallest sampled candidate.

## Integration review checkpoint

The corrected C04 run hash matches its source. Its pupil-size refinement keeps angular sampling fixed but leaves detector quadrature coarse. The first nuisance implementation was held for correction after review found three issues: the pointing finite differences took differences of the curvature derivative instead of the intensity, the width-to-pixel conversion halved the physical crop, and the purported matched reference was taken at zero offset. No numerical inference from that draft is used here.

The independent [sampling run](../results/crop/C04-sampling-review-001.json) preserves detector pitch while sweeping 64²–256² pupil grids and FFT padding factors of 4 and 8. The centered 8 λ/D crop retains 99.829–99.832% of full-frame information for the ideal known point source, compared with about 94.71–94.79% at 4 λ/D. At a separate off-center check, the relative L2 error of the analytical curvature derivative fell from 2.76e-6 to 2.76e-8 as the central-difference step fell from 0.001 to 0.0001 waves. This corroborates the centered result and the derivative independently. It leaves the nuisance and worst-offset decisions open.

## Mapping the pilot to the instrument

A preliminary integration check on the corrected 128², padding-4 model projected out pointing and brightness with perfectly known focus. Against the full detector at the same four offsets, worst-case retention for widths 4, 5, 6, 7, and 8 λ/D was 93.69%, 97.58%, 99.16%, 99.61%, and 99.80%. This narrows the next check to the 4–5 λ/D transition. It uses the nuisance implementation's Fisher matrix and a separate Schur complement calculation. It is not yet a refined-padding or broader-offset result.

The expanded independent sampling sweep used eight offsets, five widths, three pupil grids, and two padding factors (240 comparisons). For known pointing and brightness, 5 λ/D is the smallest tested width that passes at every numerical setting. The worst-offset retention spans roughly 96.7–97.0% at 5 λ/D and 91.6–92.6% at 4 λ/D. The 8 λ/D reference retains about 99.8%. Padding changes the exact fractions without changing this classification. The grid steps by 1 λ/D and uses even detector widths. Testing a 9-pixel (4.5 λ/D) crop would require specifying its pixel-center convention and matching physical offsets before claiming a narrower minimum.

The parity comparison has two possible instrument interpretations. A recentered odd crop can be compared at the same physical target offset as an even crop, but the pixel lattices then differ by half a pixel. On one fixed detector lattice, cropping one extra pixel changes the physical center unless the optical target is recentered or the opposite edge is also expanded. Compare each crop with its own full-frame lattice at the same physical offset. Do not assume a monotonic retention curve across odd and even widths. For nested crops on the same lattice without other changes, adding independent Poisson channels cannot reduce absolute profiled information.

The midpoint coordinate audit confirms the crops in the simulation have the same physical center. For detector side n and padding P, the fine-sample count is L = nP/2, even for the tested P = 4, 8, 16. The negative pupil ramp evaluates FFT frequencies at (j + 1/2)/P for integer j from −L/2 to L/2 − 1 along each axis. These are quadrature midpoints for the exact symmetric edges ±n/4 in λ/D. The 8-, 9-, and 10-pixel edges are therefore ±2, ±2.25, and ±2.5. Even sides center on a pixel boundary and odd sides center on a pixel center. The simulation changes the lattice phase deliberately and uses a parity-matched full reference, so it models recentering rather than an unchanged hardware ROI origin.

At 550 nm and a 10 m aperture, an 8 λ/D square spans about 0.091 arcsec. At f/15 it is 66 µm wide. A 16 × 16 image at 4.125 µm pitch covers that width, while a 560 nm detector would need about 118 pixels per side to cover the same field. The pilot sizes the angular footprint of one centered measurement. The acquisition budget must cover the science footprint plus pointing and field-registration margins on both sides, along with any larger defocus settings and diagnostic needs. Keep angular width fixed in pitch comparisons so shrinking the pitch cannot silently shrink the accepted field.

An off-center check at (0.875, 0.875) detector pixels, width 5 λ/D and pupil grid 128, produced normalized information per incident photon of 2.73632590, 2.73632659 and 2.73632660 waves⁻² for pointing difference steps of 0.01, 0.001 and 0.0001 pixels. The inverse Fisher result at 0.1-wave external focus uncertainty matched the additive variance identity to floating-point precision at each step. This exercises the cross terms away from symmetry. It checks finite-difference step sensitivity, not detector integration or accuracy under a different PSF.

The final [nuisance run](../results/crop/C04-nuisance-run-001.json) contains 64 rows and matches its source hash. At 256² pupil resolution, the largest calibrated crop-to-frame uncertainty ratios across the four sampled offsets were 1.03240, 1.01207, and 1.00096 for 4, 5, and 8 λ/D. These use one expected incident photon and an illustrative 0.1-wave external focus uncertainty. They describe the local model, not an instrument tolerance or the cutoff before the calibration floor. The science-only fit retains the exact focus-curvature degeneracy.

Stellar extent matters when the aperture is enlarged to approach the curvature goal. At 1000 ly and 550 nm, the angular radius of a solar-radius source is only about 0.0013 λ/D for 10 m, but about 0.40 λ/D for 3.13 km. A point-source crop choice from the smaller telescope should not be carried over to a kilometer-scale design without a resolved-source calculation.

## Reproduce the reviewed point-source runs

From TRUTH-X, using Python and NumPy:

```text
rtk proxy python analysis/crop_c04_finite_crop.py
rtk proxy python analysis/crop_sampling_review.py
rtk proxy python analysis/crop_nuisance.py
```

The nuisance script imports the forward model from the first script. The forward model SHA-256 at this checkpoint is `51ee5a8a0714f16052da444eaa481d186092424a3f4c2b59762331474b343ada`. Reproduce the nuisance result with that dependency as well as the script hash in its run record. Do not mix the uncorrected parity draft with this reviewed evidence set.

The corrected reviewed extensions are reproduced with:

```text
rtk proxy python analysis/crop_center_parity.py
rtk proxy python analysis/crop_resolved_nuisance.py
rtk proxy python analysis/crop_disk_radius_nuisance.py
rtk proxy python analysis/crop_c03_two_mode_readout.py
rtk proxy python analysis/crop_c03_two_mode_mismatch.py
```

The parity run compares deliberately recentered lattices, the disk runs use a monochromatic uniform morphology and ideal Poisson pixels, and the mode runs use mathematical projection operators. A local hash audit matched all eight script-hash run records to their current sources. This checks artifact identity, not numerical accuracy or repeatability on another machine.

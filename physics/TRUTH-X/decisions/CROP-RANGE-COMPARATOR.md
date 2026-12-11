# Geometric range comparator for the Focus Center

**Status:** analytical planning calculation. This is separate from the finite-crop simulation.

At 1000 ly the favorable small-angle differential parallax is the projected station separation divided by the range.

| Projected separation | Differential angle at 1000 ly | Differential angle error budget at 1% |
|---:|---:|---:|
| 1000 km | 0.0218 µas | 0.000218 µas |
| 1 million km | 21.8 µas | 0.218 µas |
| 1 au | 3262 µas | 32.6 µas |

These are geometric signals and total differential uncertainty budgets. If two independent stations contribute equal angular errors and all other errors vanish, divide the differential budget by √2 to obtain the per-station budget. A changing observer position can supply a large projected separation over time, but the fitting problem then also includes source motion, timing and reference-frame uncertainty. The curvature pilot does not measure any of those terms.

Use this comparator to choose what the science channel should read. A curvature channel needs an independent focus reference. An angular channel needs a stable angular reference and sufficient field to track the target with reference sources. Test that field requirement before carrying the tiny single-star curvature crop into an astrometric design.

## Optimistic photon floor for angular readout

For a monochromatic on-axis point source and a uniform circular pupil, a small angle θ puts phase k x θ across the pupil. Since Var(x)=D²/16, its pure-state information per photon is 4k²Var(x)=(πD/λ)². With D=10 m, λ=550 nm and the illustrative one-hour budget of 1.4124 × 10¹¹ photons, the local single-direction bound is about 0.0096 µas per observation, or 0.0136 µas for a difference of two equally precise independent observations. This representative-wavelength calculation assumes known pupil and reference direction and does not model image centroiding, reference-star noise, motion, detector distortion or metrology. It shows why the larger-baseline angular branch warrants investigation while preventing us from interpreting a favorable geometric signal as an achieved astrometric precision.

## Identifiability check for field size

A single science target compared between stations or epochs gives an angular change proportional to projected baseline times inverse range, plus an angular reference offset. A free relative pointing term can absorb the entire parallax change. In a field fit, reference stars constrain the offset and distortion, but if their parallaxes are all free and share the same local parallax factor, a common parallax zero point remains unconstrained. Use an external reference, a set of independently modeled calibrators, or geometry that resolves that mode before turning a relative measurement into an absolute distance. Simulate this rank check with reference-source counts and positions before selecting the usable survey field. A small science ROI can coexist with a wider simultaneous reference readout.

The [linear rank control](../results/crop/astrometry-rank-control-001.json) confirms that adding up to 16 references without distance information does not identify the target's absolute displacement in this single-offset model. With independent illustrative reference measurement noise of 0.25 µas and reference displacement priors of 0.10 µas, one, four, and sixteen references yield target uncertainty of about 0.270, 0.135, and 0.069 µas respectively. The model omits correlated reference errors and field distortion and does not claim that such calibrators exist in the required field.

The same artifact includes independent common-error and cadence controls. An annual observing schedule at the same parallax phase leaves the annual term degenerate with initial position, even after the epoch frame is independently anchored. In the ideal one-axis cosine model, samples at 0, 0.5 and 1 years lift that degeneracy while fitting linear motion. That pattern illustrates the value of sampling opposite parallax factors. Real scheduling needs the projected baseline and sky position, visibility, and correlated calibration terms.

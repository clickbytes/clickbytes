"""Synthetic Poisson MLE debugging case for the CROP phase-diversity model.

This deliberately uses an enlarged optical-path signal so an estimator can be
debugged with finite photon counts. It is not representative of a stellar
distance, an observed star, or a performance claim.
"""

from __future__ import annotations

import json
import math
import platform

import numpy as np

LAMBDA_M = 550e-9
GRID = 64
OVERSAMPLE = 4
PIXEL_BIN = 2
PHASE_DIVERSITY_M = LAMBDA_M / 8.0
TRUE_EDGE_PATH_M = 0.0123 * LAMBDA_M
TOTAL_PHOTONS = 200_000
REPLICATES = 200
SEED = 20_261_211
H_GRID_WAVES = np.linspace(-0.02, 0.05, 141)


def probabilities(edge_path_m: float, diversity_m: float) -> tuple[np.ndarray, np.ndarray]:
    k = 2.0 * math.pi / LAMBDA_M
    coords = (np.arange(GRID, dtype=np.float64) - (GRID - 1) / 2) / GRID
    x, y = np.meshgrid(coords, coords, indexing="xy")
    pupil = x * x + y * y <= 0.25
    u = 4.0 * (x * x + y * y)
    pupil_field = pupil.astype(np.complex128) * np.exp(1j * k * (edge_path_m + diversity_m) * u)
    derivative_field = 1j * k * u * pupil_field
    size = GRID * OVERSAMPLE
    field = np.fft.fftshift(np.fft.fft2(pupil_field, s=(size, size), norm="ortho"))
    dfield = np.fft.fftshift(np.fft.fft2(derivative_field, s=(size, size), norm="ortho"))
    intensity = np.abs(field) ** 2
    d_intensity = 2.0 * np.real(np.conjugate(field) * dfield)
    total = float(intensity.sum())
    dtotal = float(d_intensity.sum())
    p = intensity / total
    dp = (d_intensity * total - intensity * dtotal) / total**2
    b = PIXEL_BIN
    p = p.reshape(size // b, b, size // b, b).sum(axis=(1, 3))
    dp = dp.reshape(size // b, b, size // b, b).sum(axis=(1, 3))
    return p.ravel(), dp.ravel()


def fit_parabola(x: np.ndarray, log_likelihood: np.ndarray) -> float:
    best = int(np.argmax(log_likelihood))
    estimate = float(x[best])
    if 0 < best < len(x) - 1:
        left, center, right = log_likelihood[best - 1:best + 2]
        denom = left - 2.0 * center + right
        if denom < 0:
            offset = 0.5 * (left - right) / denom
            estimate += float(np.clip(offset, -1.0, 1.0) * (x[1] - x[0]))
    return estimate


def main() -> None:
    h_grid_m = H_GRID_WAVES * LAMBDA_M
    diversity = (-PHASE_DIVERSITY_M, PHASE_DIVERSITY_M)
    template_p = []
    template_dp_true = []
    true_p = []
    for delta in diversity:
        p_true, dp_true = probabilities(TRUE_EDGE_PATH_M, delta)
        true_p.append(p_true)
        template_dp_true.append(dp_true)
        template_p.append(np.stack([probabilities(h, delta)[0] for h in h_grid_m]))

    fisher_per_photon = 0.5 * sum(
        float(np.sum(dp * dp / np.maximum(p, 1e-300)))
        for p, dp in zip(true_p, template_dp_true)
    )
    sigma_crlb = 1.0 / math.sqrt(TOTAL_PHOTONS * fisher_per_photon)
    photons_per_plane = (TOTAL_PHOTONS // 2, TOTAL_PHOTONS - TOTAL_PHOTONS // 2)
    log_templates = [np.log(np.maximum(p, 1e-300)) for p in template_p]
    rng = np.random.default_rng(SEED)
    estimates = []

    for _ in range(REPLICATES):
        counts = [rng.multinomial(n, p) for n, p in zip(photons_per_plane, true_p)]
        log_likelihood = np.zeros(len(h_grid_m), dtype=np.float64)
        for count, logp in zip(counts, log_templates):
            log_likelihood += logp @ count
        estimates.append(fit_parabola(h_grid_m, log_likelihood))

    estimates = np.asarray(estimates)
    errors = estimates - TRUE_EDGE_PATH_M
    result = {
        "status": "simulated_poisson_mle_debug_case",
        "python": platform.python_version(),
        "numpy": np.__version__,
        "model": {
            "source": "on-axis point source, pure spatial mode",
            "pupil_grid": [GRID, GRID],
            "focal_oversampling": OVERSAMPLE,
            "detector_pitch": "lambda/(2D), 2x2 sub-sample integration",
            "diversity_edge_path_m": PHASE_DIVERSITY_M,
            "true_edge_path_m": TRUE_EDGE_PATH_M,
            "true_edge_path_waves": TRUE_EDGE_PATH_M / LAMBDA_M,
            "total_photons_fixed_across_two_planes": TOTAL_PHOTONS,
            "photons_per_plane": list(photons_per_plane),
            "replicates": REPLICATES,
            "seed": SEED,
            "estimator": "grid Poisson multinomial log likelihood plus local parabolic interpolation; known focus calibration",
        },
        "results": {
            "fisher_per_photon_inv_m2": fisher_per_photon,
            "local_crlb_sigma_m": sigma_crlb,
            "mean_estimate_m": float(estimates.mean()),
            "bias_m": float(errors.mean()),
            "rmse_m": float(np.sqrt(np.mean(errors**2))),
            "empirical_std_m": float(np.std(estimates, ddof=1)),
            "rmse_over_crlb": float(np.sqrt(np.mean(errors**2)) / sigma_crlb),
            "fraction_within_one_crlb_of_truth": float(np.mean(np.abs(errors) <= sigma_crlb)),
        },
        "limitations": [
            "The injected path signal is many orders above the 10 m, 1000 ly stellar-curvature scale.",
            "Estimator and generator share the same ideal model; this does not test model mismatch or calibration recovery.",
            "No extended source, background, read noise, detector QE, finite crop loss, or physical detector is included.",
            "The point-source QFI and CRLB are local bounds, not guaranteed interval coverage.",
        ],
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

"""Finite detector crop sensitivity for the ideal CROP C03 phase-diversity model."""

from __future__ import annotations

import json
import math
import hashlib
from pathlib import Path

import numpy as np

LAMBDA = 550e-9
GRID = 128
PAD = 4
DIV = 0.125 * LAMBDA
PIXEL_FINE = 2  # Nyquist pixel is 0.5 lambda/D, sampled by two fine bins.
ROOT = Path(__file__).resolve().parents[1]


def frame(offset_x_pixel: float, offset_y_pixel: float, grid: int = GRID) -> tuple[np.ndarray, np.ndarray]:
    n = grid
    c = (np.arange(n) - (n - 1) / 2) / n
    x, y = np.meshgrid(c, c)
    r2 = x * x + y * y
    pupil = r2 <= 0.25
    u = 4 * r2
    tilt = math.pi * (offset_x_pixel * x + offset_y_pixel * y)
    field0 = pupil * np.exp(1j * (2 * math.pi / LAMBDA * DIV * u + tilt))
    dh = 1j * (2 * math.pi / LAMBDA) * u * field0
    size = n * PAD
    field = np.fft.fftshift(np.fft.fft2(field0, s=(size, size), norm="ortho"))
    deriv = np.fft.fftshift(np.fft.fft2(dh, s=(size, size), norm="ortho"))
    intensity = np.abs(field) ** 2
    dintensity = 2 * np.real(np.conj(field) * deriv)
    prob = intensity / intensity.sum()
    dp = (dintensity * intensity.sum() - intensity * dintensity.sum()) / intensity.sum() ** 2
    pix = prob.reshape(size // PIXEL_FINE, PIXEL_FINE, size // PIXEL_FINE, PIXEL_FINE).sum((1, 3))
    dpix = dp.reshape(size // PIXEL_FINE, PIXEL_FINE, size // PIXEL_FINE, PIXEL_FINE).sum((1, 3))
    return pix, dpix


def measure(width_lambda_over_d: float, offset_x: float, offset_y: float,
            grid: int = GRID) -> dict:
    p, dp = frame(offset_x, offset_y, grid)
    # Fine focal samples are 0.25 lambda/D. Nyquist detector pixels are 0.5 lambda/D.
    half = int(round(width_lambda_over_d / 0.5 / 2))
    center = p.shape[0] // 2
    sl = (slice(center - half, center + half), slice(center - half, center + half))
    pc, dpc = p[sl], dp[sl]
    flux = float(pc.sum())
    raw_fisher = float(np.sum(dpc * dpc / np.maximum(pc, 1e-300)))
    full_fisher = float(np.sum(dp * dp / np.maximum(p, 1e-300)))
    conditional_derivative = dpc / flux - pc * float(dpc.sum()) / flux**2
    conditional = float(np.sum(conditional_derivative**2 / np.maximum(pc / flux, 1e-300)))
    return {"crop_width_lambda_over_D": width_lambda_over_d,
            "offset_pixel_xy": [offset_x, offset_y],
            "pixel_count": int(pc.size), "retained_flux_fraction": flux,
            "poisson_fisher_per_input_photon_inv_m2": raw_fisher,
            "conditional_fisher_per_detected_photon_inv_m2": conditional,
            "fisher_lost_from_clipping_fraction": 1 - raw_fisher / full_fisher}


def main() -> None:
    # Compute full plane reference and retain a common equal-photon comparison.
    p, dp = frame(0.0, 0.0)
    centered_full_fisher = float(np.sum(dp * dp / np.maximum(p, 1e-300)))
    cases = []
    for width in (2, 4, 8, 16, 32, 64):
        for offset in ((0.0, 0.0), (0.25, 0.0), (0.5, 0.0), (0.5, 0.5)):
            cases.append(measure(width, *offset, GRID))
    convergence = []
    for grid in (64, 128, 256):
        fp, fdp = frame(0.0, 0.0, grid)
        full_fisher = float(np.sum(fdp * fdp / np.maximum(fp, 1e-300)))
        for width in (4, 8, 16):
            row = measure(width, 0.0, 0.0, grid)
            convergence.append({"pupil_grid": grid,
                                "crop_width_lambda_over_D": width,
                                "retained_flux_fraction": row["retained_flux_fraction"],
                                "fisher_fraction_of_full_plane": row["poisson_fisher_per_input_photon_inv_m2"] / full_fisher})
    calibration = []
    # Curvature h and instrumental focus offset enter the same pupil mode.
    # The measurement alone is rank deficient; a Gaussian external calibration adds 1/sigma^2.
    for sigma_ratio in (0.0, 0.01, 0.1, 1.0):
        fisher_obs = cases[0]["poisson_fisher_per_input_photon_inv_m2"]
        f = np.array([[fisher_obs, fisher_obs], [fisher_obs, fisher_obs]], dtype=float)
        if sigma_ratio > 0:
            f[1, 1] += 1 / (sigma_ratio * LAMBDA) ** 2
            sigma_q = math.sqrt(np.linalg.inv(f)[0, 0])
            rank = int(np.linalg.matrix_rank(f))
        else:
            sigma_q, rank = None, int(np.linalg.matrix_rank(f))
        calibration.append({"calibration_sigma_edge_path_m": sigma_ratio * LAMBDA if sigma_ratio else None,
                            "fisher_rank": rank,
                            "marginal_sigma_curvature_edge_path_m": sigma_q})
    output = {"status": "simulated_cpu_finite_crop_sensitivity",
              "model": {"wavelength_nm": 550, "pupil_grid": GRID, "fft_padding": PAD,
                        "phase_diversity_edge_waves": 0.125, "pixel_pitch_lambda_over_D": 0.5,
                        "source": "on-axis point source", "noise": "ideal Poisson Fisher",
                        "offset_method": "Continuous pupil tilt; one detector pixel spans 0.5 lambda/D.",
                        "centered_full_plane_fisher_per_input_photon_inv_m2": centered_full_fisher},
              "crop_offset_sweep": cases,
              "centered_crop_grid_convergence": convergence,
              "focus_calibration_identifiability": calibration,
              "limitations": ["No read noise, background, aberrations, binary companions, or broadband response.",
                              "Pixel integration uses two focal samples per axis.",
                              "Calibration sigma values are illustrative; no real tolerance is inferred.",
                              "Symmetric on-axis pupil and source only."]}
    output["script_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    target = ROOT / "results" / "crop" / "C04-finite-crop-run-001.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"result": str(target), "script_sha256": output["script_sha256"],
                      "full_plane_fisher": centered_full_fisher,
                      "calibration": output["focus_calibration_identifiability"]}, indent=2))


if __name__ == "__main__":
    main()

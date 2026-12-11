"""Independent sampling and derivative checks for C04's ideal finite-crop model."""

from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

import numpy as np

LAMBDA = 550e-9
ROOT = Path(__file__).resolve().parents[1]


def probabilities(grid: int, pad: int, offset_pixels: tuple[float, float],
                  edge_waves: float) -> tuple[np.ndarray, np.ndarray]:
    c = (np.arange(grid, dtype=np.float64) - (grid - 1) / 2) / grid
    x, y = np.meshgrid(c, c, indexing="xy")
    pupil = (x*x + y*y) <= 0.25
    u = 4 * (x*x + y*y)
    # Nyquist pixel pitch is 0.5 lambda/D. This is the corresponding pupil tilt.
    tilt = math.pi * (offset_pixels[0] * x + offset_pixels[1] * y)
    k = 2 * math.pi / LAMBDA
    phase = k * (edge_waves * LAMBDA) * u + tilt
    field0 = pupil * np.exp(1j * phase)
    dfield0 = 1j * k * u * field0
    size = grid * pad
    field = np.fft.fftshift(np.fft.fft2(field0, s=(size, size), norm="ortho"))
    dfield = np.fft.fftshift(np.fft.fft2(dfield0, s=(size, size), norm="ortho"))
    intensity = np.abs(field)**2
    dintensity = 2 * np.real(np.conj(field) * dfield)
    total = float(intensity.sum(dtype=np.float64))
    dtotal = float(dintensity.sum(dtype=np.float64))
    p = intensity / total
    dp = (dintensity * total - intensity * dtotal) / total**2
    bin_width = pad // 2
    if pad % 2:
        raise ValueError("pad must be even to represent the 0.5 lambda/D detector pitch")
    p = p.reshape(size//bin_width, bin_width, size//bin_width, bin_width).sum((1, 3))
    dp = dp.reshape(size//bin_width, bin_width, size//bin_width, bin_width).sum((1, 3))
    return p, dp


def crop(p: np.ndarray, dp: np.ndarray, width: float) -> tuple[np.ndarray, np.ndarray]:
    # width is in lambda/D. Each detector pixel spans 0.5 lambda/D.
    side = int(round(2 * width))
    center = p.shape[0] // 2
    sl = np.s_[center-side//2:center+side//2, center-side//2:center+side//2]
    return p[sl], dp[sl]


def fisher(p: np.ndarray, dp: np.ndarray) -> float:
    return float(np.sum(dp*dp/np.maximum(p, 1e-300), dtype=np.float64))


def main() -> None:
    convergence = []
    offsets = (
        (0.0, 0.0), (0.25, 0.0), (0.5, 0.0), (0.5, 0.5),
        (0.125, 0.375), (0.375, 0.625), (0.75, 0.25), (0.875, 0.875),
    )
    widths = tuple(float(w) for w in range(4, 9))
    offset_sweep = []
    for grid in (64, 128, 256):
        for pad in (4, 8):
            for offset in offsets:
                # Render each grid/padding/offset frame once, then reuse it for all widths.
                p, dp = probabilities(grid, pad, offset, 0.125)
                full = fisher(p, dp)
                for width in widths:
                    pc, dpc = crop(p, dp, width)
                    offset_sweep.append({
                        "pupil_grid": grid,
                        "fft_padding": pad,
                        "offset_pixels_xy": list(offset),
                        "crop_width_lambda_over_D": width,
                        "crop_side_pixels": int(pc.shape[0]),
                        "retained_flux_fraction": float(pc.sum(dtype=np.float64)),
                        "fisher_fraction_of_matching_full_frame": fisher(pc, dpc)/full,
                    })
            p, dp = probabilities(grid, pad, (0.0, 0.0), 0.125)
            full = fisher(p, dp)
            for width in (4, 8, 16):
                pc, dpc = crop(p, dp, width)
                convergence.append({
                    "pupil_grid": grid,
                    "fft_padding": pad,
                    "crop_width_lambda_over_D": width,
                    "crop_side_pixels": int(pc.shape[0]),
                    "retained_flux_fraction": float(pc.sum(dtype=np.float64)),
                    "fisher_fraction_of_matching_full_frame": fisher(pc, dpc)/full,
                })

    worst_offset_summary = []
    for grid in (64, 128, 256):
        for pad in (4, 8):
            for width in widths:
                rows = [r for r in offset_sweep
                        if r["pupil_grid"] == grid and r["fft_padding"] == pad
                        and r["crop_width_lambda_over_D"] == width]
                worst_offset_summary.append({
                    "pupil_grid": grid,
                    "fft_padding": pad,
                    "crop_width_lambda_over_D": width,
                    "worst_offset_pixels_xy": min(rows, key=lambda r:r["fisher_fraction_of_matching_full_frame"])["offset_pixels_xy"],
                    "worst_fisher_fraction": min(r["fisher_fraction_of_matching_full_frame"] for r in rows),
                    "worst_retained_flux_fraction": min(r["retained_flux_fraction"] for r in rows),
                })

    threshold_crossings = []
    for grid in (64, 128, 256):
        for pad in (4, 8):
            rows = [r for r in worst_offset_summary
                    if r["pupil_grid"] == grid and r["fft_padding"] == pad]
            crossing = next((r["crop_width_lambda_over_D"] for r in rows
                             if r["worst_fisher_fraction"] >= 0.95), None)
            threshold_crossings.append({"pupil_grid": grid, "fft_padding": pad,
                                        "threshold_fisher_fraction": 0.95,
                                        "first_integer_width_lambda_over_D": crossing})

    derivative = []
    grid, pad, width = 128, 4, 8
    offset = (0.25, 0.125)
    p0, analytic = probabilities(grid, pad, offset, 0.125)
    p0, analytic = crop(p0, analytic, width)
    for step_waves in (1e-3, 3e-4, 1e-4):
        pp, _ = probabilities(grid, pad, offset, 0.125 + step_waves)
        pm, _ = probabilities(grid, pad, offset, 0.125 - step_waves)
        pp, _ = crop(pp, np.zeros_like(pp), width)
        pm, _ = crop(pm, np.zeros_like(pm), width)
        finite = (pp-pm)/(2*step_waves*LAMBDA)
        # Compare derivatives of detector probabilities in path units.
        denom = np.linalg.norm(analytic)
        relative_l2 = float(np.linalg.norm(finite-analytic)/denom)
        derivative.append({"central_difference_step_waves": step_waves,
                           "relative_l2_derivative_error": relative_l2,
                           "analytic_fisher_inv_m2": fisher(p0, analytic),
                           "finite_difference_fisher_inv_m2": fisher(p0, finite)})

    out = {
        "status": "simulated_cpu_sampling_and_derivative_review",
        "method": "Independent NumPy Fraunhofer implementation with physical pupil tilt and grid-relative zero padding.",
        "assumptions": {"wavelength_nm": 550, "source": "on-axis point source",
                        "phase_diversity_edge_waves": 0.125,
                        "detector_pitch_lambda_over_D": 0.5,
                        "pixel_integration": "sum fine samples at 2 or 4 samples per pixel"},
        "centered_crop_convergence": convergence,
        "offset_sweep": offset_sweep,
        "worst_offset_summary": worst_offset_summary,
        "worst_offset_threshold_crossings": threshold_crossings,
        "finite_difference_derivative_check": {"grid": grid, "pad": pad,
                                                  "crop_width_lambda_over_D": width,
                                                  "offset_pixels_xy": offset,
                                                  "results": derivative},
        "limitations": ["Ideal scalar monochromatic point source only.",
                         "No read noise, background, aberrations, binary companions, or detector defects.",
                         "No nuisance estimation for pointing or brightness.",
                         "The comparison is per incident photon under an ideal Poisson model."],
    }
    out["script_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    target = ROOT / "results" / "crop" / "C04-sampling-review-001.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"result": str(target), "script_sha256": out["script_sha256"],
                      "convergence_rows": len(convergence),
                      "offset_sweep_rows": len(offset_sweep),
                      "worst_offset_threshold_crossings": threshold_crossings,
                      "derivative": derivative}, indent=2))


if __name__ == "__main__":
    main()

"""Local Poisson-Fisher crop sizing with pointing, brightness, and focus nuisance."""

from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

import numpy as np

from crop_c04_finite_crop import DIV, LAMBDA, PAD, ROOT, frame


def fisher_for_crop(width: float, offset_x: float, offset_y: float, grid: int = 128,
                    step_pixel: float = 1e-3) -> tuple[np.ndarray, float]:
    p, dh_m = frame(offset_x, offset_y, grid)
    px_plus, _ = frame(offset_x + step_pixel, offset_y, grid)
    px_minus, _ = frame(offset_x - step_pixel, offset_y, grid)
    py_plus, _ = frame(offset_x, offset_y + step_pixel, grid)
    py_minus, _ = frame(offset_x, offset_y - step_pixel, grid)
    dx = (px_plus - px_minus) / (2 * step_pixel)
    dy = (py_plus - py_minus) / (2 * step_pixel)
    nside = int(round(2*width))  # Nyquist pitch is 0.5 lambda/D.
    if not math.isclose(nside * 0.5, width, abs_tol=1e-12) or nside % 2:
        raise ValueError("Crop width must map to an even integer Nyquist pixel count")
    c = p.shape[0] // 2
    half = nside // 2
    sl = (slice(c-half, c+half), slice(c-half, c+half))
    p, dh_m, dx, dy = p[sl], dh_m[sl], dx[sl], dy[sl]
    # Parameters are h/lambda, focus/lambda, x/pixel, y/pixel, ln(brightness).
    deriv = np.stack((dh_m*LAMBDA, dh_m*LAMBDA, dx, dy, p), axis=0)
    f = np.einsum("aij,bij,ij->ab", deriv, deriv, 1/np.maximum(p, 1e-300), optimize=True)
    return f, float(p.sum())


def profiled_information(f: np.ndarray, focus_sigma_waves: float | None) -> dict:
    # SVD on nuisance block after external focus calibration. Never invert singular F.
    s0 = np.linalg.svd(f, compute_uv=False)
    rank0 = int(np.sum(s0 > s0[0]*1e-10))
    if focus_sigma_waves is None:
        return {"status": "unidentified_focus_curvature_degeneracy", "fisher_rank": rank0,
                "marginal_sigma_h_waves": None, "singular_values": s0.tolist()}
    g = f.copy()
    g[1, 1] += 1/focus_sigma_waves**2
    singular = np.linalg.svd(g, compute_uv=False)
    rank = int(np.sum(singular > singular[0]*1e-10))
    if rank < 5:
        return {"status": "remaining_rank_deficiency", "fisher_rank": rank,
                "marginal_sigma_h_waves": None, "singular_values": np.linalg.svd(g, compute_uv=False).tolist()}
    cov = np.linalg.solve(g, np.eye(g.shape[0]))
    return {"status": "locally_identifiable_with_focus_calibration", "fisher_rank": rank,
            "marginal_sigma_h_waves": math.sqrt(cov[0, 0]),
            "singular_values": np.linalg.svd(g, compute_uv=False).tolist()}


def main() -> None:
    rows = []
    widths = (2, 4, 5, 6, 8, 16, 32, 64)
    offsets = ((0., 0.), (.25, 0.), (.5, 0.), (.5, .5))
    for grid in (128, 256):
        for width in widths:
            for ox, oy in offsets:
                f, captured = fisher_for_crop(width, ox, oy, grid)
                full, _ = fisher_for_crop(float(grid), ox, oy, grid)
                full_info = profiled_information(full, .1)["marginal_sigma_h_waves"]
                cases = {str(s): profiled_information(f, s) for s in (None, .01, .1, 1.)}
                rows.append({"grid": grid, "crop_width_lambda_over_D": width,
                             "pixel_count": int(round(2*width))**2, "offset_pixels": [ox, oy],
                             "captured_incident_flux": captured,
                             "raw_fisher_fraction_of_matched_full_frame": float(f[0,0]/full[0,0]),
                             "pointing_and_brightness_profiled": cases,
                             "calibrated_sigma_h_over_full_frame_sigma_h_at_0p1_wave_focus_calibration": (
                                 cases["0.1"]["marginal_sigma_h_waves"]/full_info if cases["0.1"]["marginal_sigma_h_waves"] is not None else None)} )
    out = {"status": "simulated_local_poisson_fisher_with_nuisance",
           "model": {"wavelength_nm": 550, "phase_diversity_edge_waves": DIV/LAMBDA,
                     "nyquist_pixel_pitch_lambda_over_D": .5, "full_detector_width_lambda_over_D": "equal to pupil_grid", "source": "on-axis point source",
                     "input_budget": "one expected incident photon per normalized scene; pixel means are unconditioned Poisson intensities",
                     "parameters": ["curvature_edge_path/lambda", "focus_edge_path/lambda", "pointing_x/pixel", "pointing_y/pixel", "log_brightness"],
                     "pointing_derivatives": "symmetric finite difference, step 0.001 detector pixel"},
           "results": rows,
           "pointing_derivative_step_sensitivity": [
               {"step_pixel": step,
                "marginal_sigma_h_waves_at_8_lambda_over_D_with_0p1_wave_focus_calibration":
                    profiled_information(fisher_for_crop(8, 0., 0., 128, step)[0], .1)["marginal_sigma_h_waves"]}
               for step in (1e-2, 1e-3, 1e-4)],
           "limitations": ["Local Fisher approximation, known scene morphology, no backgrounds/read noise/binaries/bandwidth.",
                           "Focus sigma values are illustrative dimensionless priors, not instrument requirements.",
                           "Focal sampling is two samples per Nyquist pixel. Confirm offset and derivative convergence before design use."]}
    out["script_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    dest = ROOT / "results" / "crop" / "C04-nuisance-run-001.json"
    dest.write_text(json.dumps(out, indent=2)+"\n", encoding="utf-8")
    print(json.dumps({"result": str(dest), "script_sha256": out["script_sha256"],
                      "rows": len(rows)}, indent=2))


if __name__ == "__main__":
    main()

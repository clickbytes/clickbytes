"""Nuisance-aware Fisher study for the fixed ideal two-mode C03 projector."""

from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

import numpy as np

from crop_c03_two_mode_mismatch import (
    H_WAVES,
    LAMBDA,
    OFFSETS,
    ROOT,
    build_modes,
    state_and_tangent,
)


def outcome_jacobian(grid: int, h_waves: float, offset: tuple[float, float],
                     modes: tuple[np.ndarray, np.ndarray]) -> tuple[np.ndarray, np.ndarray, float]:
    psi, _, k = state_and_tangent(grid, h_waves, offset)
    coord = (np.arange(grid, dtype=np.float64) - (grid - 1) / 2) / grid
    x, y = np.meshgrid(coord, coord, indexing="xy")
    tangent_h = 1j * k * (4 * (x*x + y*y)) * psi
    tangent_x = 1j * math.pi * x * psi
    tangent_y = 1j * math.pi * y * psi
    amp = np.array([np.vdot(mode, psi) for mode in modes])
    d_h = np.array([np.vdot(mode, tangent_h) for mode in modes])
    d_x = np.array([np.vdot(mode, tangent_x) for mode in modes])
    d_y = np.array([np.vdot(mode, tangent_y) for mode in modes])
    p2 = np.abs(amp) ** 2
    dp_h = 2 * np.real(np.conjugate(amp) * d_h)
    dp_x = 2 * np.real(np.conjugate(amp) * d_x)
    dp_y = 2 * np.real(np.conjugate(amp) * d_y)
    p = np.array([p2[0], p2[1], max(0., 1 - float(p2.sum()))])
    # Completeness makes the third outcome derivative the negative sum of the first two.
    # Fisher parameters use h/lambda, so convert the path derivative to a
    # derivative per dimensionless wave before whitening.
    dh = LAMBDA * np.array([dp_h[0], dp_h[1], -float(dp_h.sum())])
    dx = np.array([dp_x[0], dp_x[1], -float(dp_x.sum())])
    dy = np.array([dp_y[0], dp_y[1], -float(dp_y.sum())])
    return p, np.stack((dh, dx, dy, p), axis=1), k


def profile_h(grid: int, h_waves: float, offset: tuple[float, float],
              ports: int, pointing_mode: str, calibration_sigma_pixel: float | None) -> dict:
    psi, _, alpha, mode_plus, mode_minus = build_modes(grid)
    p, jac, k = outcome_jacobian(grid, h_waves, offset, (mode_plus, mode_minus))
    p = p[:ports]
    jac = jac[:ports]
    active = p > 1e-14
    # Columns are derivatives for [h/lambda, x/pixel, y/pixel, log brightness].
    weighted = jac[active] / np.sqrt(p[active, None])
    if pointing_mode == "known":
        nuisance_columns = [3]
        cal_sigma = None
    elif pointing_mode == "free":
        nuisance_columns = [1, 2, 3]
        cal_sigma = None
    elif pointing_mode == "calibrated":
        nuisance_columns = [1, 2, 3]
        cal_sigma = calibration_sigma_pixel
    else:
        raise ValueError(pointing_mode)

    h_column = weighted[:, 0]
    nuisance = weighted[:, nuisance_columns]
    prior_rows = []
    if pointing_mode == "calibrated":
        if cal_sigma is None or cal_sigma <= 0:
            raise ValueError("A positive pointing calibration sigma is required")
        for axis in (1, 2):
            row = np.zeros(len(nuisance_columns), dtype=float)
            row[nuisance_columns.index(axis)] = 1 / cal_sigma
            prior_rows.append(row)
    if prior_rows:
        nuisance = np.vstack((nuisance, np.asarray(prior_rows)))
        h_column = np.concatenate((h_column, np.zeros(len(prior_rows))))

    u, singular, _ = np.linalg.svd(nuisance, full_matrices=False)
    cutoff = (singular[0] * 1e-12) if singular.size else 0.
    nuisance_rank = int(np.sum(singular > cutoff))
    projected = u[:, :nuisance_rank] @ (u[:, :nuisance_rank].T @ h_column) if nuisance_rank else np.zeros_like(h_column)
    residual = h_column - projected
    efficient_fisher = float(residual @ residual)
    qfi = 4 * alpha**2 * LAMBDA**2
    # Include the exact h_source / delta_focus degeneracy. It duplicates the
    # h column in the data, so profiling over it without a prior leaves zero.
    focus_degenerate_info = 0.0
    return {
        "h_waves": h_waves,
        "offset_pixels_xy": list(offset),
        "ports": ports,
        "pointing_treatment": pointing_mode,
        "pointing_calibration_sigma_pixel": cal_sigma,
        "probabilities": p.tolist(),
        "probability_sum_observed": float(p.sum()),
        "efficient_fisher_h_waves_per_incident_photon": efficient_fisher,
        "efficient_fraction_of_pure_state_qfi": efficient_fisher / qfi,
        "qfi_h_waves_per_incident_photon": qfi,
        "nuisance_rank_after_whitening": nuisance_rank,
        "nuisance_singular_values_whitened": singular.tolist(),
        "focus_degeneracy_result": {
            "efficient_curvature_information_without_external_focus_calibration": focus_degenerate_info,
            "reason": "An unconstrained focus coefficient has the same derivative column as source curvature.",
        },
    }


def main() -> None:
    rows = []
    for grid in (128, 256):
        for offset in OFFSETS:
            for h in (0., .1, .25, .5):
                for ports in (2, 3):
                    rows.append({
                        "grid": grid,
                        "known_pointing_unknown_brightness": profile_h(
                            grid, h, offset, ports, "known", None),
                        "free_pointing_unknown_brightness": profile_h(
                            grid, h, offset, ports, "free", None),
                        "pointing_calibration_sigma_sweep": [
                            profile_h(grid, h, offset, ports, "calibrated", sigma)
                            for sigma in (.01, .1, 1.)
                        ],
                    })

    output = {
        "status": "simulated_fixed_projector_nuisance_fisher",
        "model": {
            "source": "monochromatic on-axis point source",
            "mode_projector": "fixed balanced plus/minus modes matched at h=0, zero pointing, and +0.125 wave reference focus",
            "input_budget": "one expected incident photon; brightness is an unknown log-amplitude parameter",
            "parameters": ["residual h/lambda", "pointing x/pixel", "pointing y/pixel", "log brightness"],
            "two_port_case": "complement outcome is unobserved and treated as Poisson loss",
            "three_port_case": "complement probability is observed as an explicit third count channel",
            "projection": "whitened Jacobian columns with SVD nuisance projection; pointing prior contributes independent Gaussian calibration rows",
        },
        "cases": rows,
        "rank_interpretation": {
            "symmetric_operating_point": "At zero pointing and zero residual h, pointing derivatives may vanish by symmetry. Local Fisher rank can therefore differ from generic offset cases.",
            "generic_operating_point": "Report singular values and nuisance rank alongside efficient information. Rank alone does not establish a practically useful error bar.",
            "focus": "All reported nuisance-aware h information assumes independent focus is known. Adding an unconstrained identical focus coefficient makes source curvature unidentifiable for either two or three ports.",
        },
        "limitations": [
            "Ideal local Fisher results, not finite-count reconstruction or interval coverage.",
            "No physical implementation, throughput, detector noise, source extent, background, or chromatic response.",
            "Pointing calibration priors are illustrative, expressed in detector pixels.",
        ],
    }
    script = Path(__file__)
    output["script_sha256"] = hashlib.sha256(script.read_bytes()).hexdigest()
    target = ROOT / "results" / "crop" / "C03-two-mode-nuisance-001.json"
    target.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"result": str(target), "script_sha256": output["script_sha256"],
                      "cases": len(rows)}, indent=2))


if __name__ == "__main__":
    main()

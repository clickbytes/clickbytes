"""Ideal local two-mode readout comparator for the CROP C03 point source.

This is a matched spatial-mode projector benchmark, not a realizable optical
design. It assumes a known pupil and locally known reference wavefront.
"""

from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
LAMBDA_M = 550e-9
PAD = 4
PIXEL_FINE = PAD // 2
PHASE_DIVERSITY_WAVES = 0.125


def pupil_state(grid: int, reference_edge_waves: float = 0.0) -> tuple[np.ndarray, np.ndarray]:
    coord = (np.arange(grid, dtype=np.float64) - (grid - 1) / 2) / grid
    x, y = np.meshgrid(coord, coord, indexing="xy")
    r2 = x * x + y * y
    mask = r2 <= 0.25
    u = 4.0 * r2
    state = np.zeros((grid, grid), dtype=np.complex128)
    state[mask] = np.exp(2j * math.pi * reference_edge_waves * u[mask])
    state /= np.linalg.norm(state)
    u_centered = np.zeros_like(u)
    u_centered[mask] = u[mask] - float(np.mean(u[mask]))
    k = 2.0 * math.pi / LAMBDA_M
    tangent = 1j * k * u_centered * state
    return state, tangent


def local_two_mode_fisher(grid: int) -> dict:
    psi, tangent = pupil_state(grid)
    alpha = float(np.linalg.norm(tangent))
    e1 = tangent / alpha
    overlap = np.vdot(psi, e1)
    mode_plus = (psi + e1) / math.sqrt(2.0)
    mode_minus = (psi - e1) / math.sqrt(2.0)
    amplitudes = np.array([np.vdot(mode_plus, psi), np.vdot(mode_minus, psi)])
    derivatives = np.array([np.vdot(mode_plus, tangent), np.vdot(mode_minus, tangent)])
    probabilities = np.abs(amplitudes) ** 2
    dp_dh = 2.0 * np.real(np.conjugate(amplitudes) * derivatives)
    fisher = float(np.sum(dp_dh**2 / probabilities))
    qfi = 4.0 * alpha**2
    return {
        "probabilities_at_reference": probabilities.tolist(),
        "probability_derivatives_per_m": dp_dh.tolist(),
        "probability_sum": float(probabilities.sum()),
        "tangent_norm_per_m": alpha,
        "reference_tangent_overlap": [float(overlap.real), float(overlap.imag)],
        "two_mode_fisher_per_photon_inv_m2": fisher,
        "pure_state_qfi_per_photon_inv_m2": qfi,
        "fisher_over_qfi": fisher / qfi,
    }


def direct_image_fisher(grid: int, reference_edge_waves: float) -> dict:
    coord = (np.arange(grid, dtype=np.float64) - (grid - 1) / 2) / grid
    x, y = np.meshgrid(coord, coord, indexing="xy")
    r2 = x*x + y*y
    pupil = r2 <= 0.25
    u = 4.0*r2
    k = 2.0*math.pi/LAMBDA_M
    phase = 2.0*math.pi*reference_edge_waves*u
    field_in = pupil*np.exp(1j*phase)
    dfield_in = 1j*k*u*field_in
    size = grid*PAD
    field = np.fft.fftshift(np.fft.fft2(field_in, s=(size,size), norm="ortho"))
    dfield = np.fft.fftshift(np.fft.fft2(dfield_in, s=(size,size), norm="ortho"))
    intensity = np.abs(field)**2
    dintensity = 2*np.real(np.conjugate(field)*dfield)
    total = float(intensity.sum(dtype=np.float64))
    dtotal = float(dintensity.sum(dtype=np.float64))
    prob = intensity/total
    dprob = (dintensity*total-intensity*dtotal)/(total*total)
    b = PIXEL_FINE
    pix = prob.reshape(size//b,b,size//b,b).sum((1,3))
    dpix = dprob.reshape(size//b,b,size//b,b).sum((1,3))
    valid = pix > 1e-14
    fisher = float(np.sum(dpix[valid]**2/pix[valid], dtype=np.float64))
    return {
        "reference_edge_waves": reference_edge_waves,
        "pixel_probability_sum": float(pix.sum()),
        "fisher_per_photon_inv_m2": fisher,
    }


def main() -> None:
    rows = []
    for grid in (64, 128, 256):
        mode = local_two_mode_fisher(grid)
        qfi = mode["pure_state_qfi_per_photon_inv_m2"]
        rows.append({
            "pupil_grid": grid,
            "two_mode": mode,
            "direct_image": [
                direct_image_fisher(grid, d)
                for d in (0.0, PHASE_DIVERSITY_WAVES, -PHASE_DIVERSITY_WAVES)
            ],
            "direct_image_phase_diversity_fraction_of_qfi": (
                sum(x["fisher_per_photon_inv_m2"] for x in (
                    direct_image_fisher(grid, PHASE_DIVERSITY_WAVES),
                    direct_image_fisher(grid, -PHASE_DIVERSITY_WAVES),
                )) / (2*qfi)
            ),
        })

    output = {
        "status": "simulated_ideal_local_mode_projector_comparison",
        "parameter": "edge optical path h in meters; curvature h = D^2 q / 8",
        "model": {
            "source": "single on-axis point source in a pure spatial state",
            "pupil": "uniform unobstructed circular pupil",
            "wavelength_nm": LAMBDA_M*1e9,
            "detector": "ideal Nyquist pixels with 2x2 fine-sample integration",
            "photons": "one incident photon per normalized scene; Fisher scales linearly with photon count",
            "mode_measurement": "project onto (psi +/- normalized orthogonal curvature tangent)/sqrt(2)",
            "mode_assumption": "locally matched to known reference pupil state and nominal h=0",
        },
        "results": rows,
        "calibration_degeneracy": {
            "observation_parameter": "h_source + delta_focus",
            "fisher_block_for_one_two_mode_photon": [[
                rows[-1]["two_mode"]["two_mode_fisher_per_photon_inv_m2"],
                rows[-1]["two_mode"]["two_mode_fisher_per_photon_inv_m2"]],
                [rows[-1]["two_mode"]["two_mode_fisher_per_photon_inv_m2"],
                 rows[-1]["two_mode"]["two_mode_fisher_per_photon_inv_m2"]]],
            "rank_without_independent_focus_calibration": 1,
            "consequence": "The mode sorter measures the shared wavefront mode and cannot separate source curvature from an unknown identical focus mode.",
        },
        "limitations": [
            "The two output channels form a mathematically optimal local projector, not a specified or feasible optical mode sorter.",
            "The reference spatial mode and pupil are assumed known, aligned, and stable.",
            "The result is local at zero source curvature; finite-offset estimation needs a global likelihood and mode mismatch study.",
            "No read noise, loss, background, extended source, or broadband response is included.",
            "An independent focus calibration remains necessary because source curvature and instrumental focus have identical pupil dependence.",
        ],
    }
    script = Path(__file__)
    output["script_sha256"] = hashlib.sha256(script.read_bytes()).hexdigest()
    target = ROOT / "results" / "crop" / "C03-two-mode-readout-001.json"
    target.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "result": str(target),
        "script_sha256": output["script_sha256"],
        "two_mode_over_qfi": [r["two_mode"]["fisher_over_qfi"] for r in rows],
        "image_diversity_qfi_fraction": [r["direct_image_phase_diversity_fraction_of_qfi"] for r in rows],
    }, indent=2))


if __name__ == "__main__":
    main()

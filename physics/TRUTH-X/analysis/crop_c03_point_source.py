"""CPU Fraunhofer/phase-diversity reference for the CROP C03 point-source case.

Numerical focal-plane samples are not a physical detector specification. The
model is scalar, monochromatic, paraxial, unobstructed, and noiseless apart from
the ideal Poisson Fisher calculation. No catalog data or CUDA is used.
"""

from __future__ import annotations

import json
import math
import platform

import numpy as np
from numpy.polynomial.legendre import leggauss

from crop_c02_reference import LY_METRES, ETA, EXPOSURE_S, photon_flux_ab0_ph_m2_s, ideal_snr_q

LAMBDA_M = 550e-9
EDGE_DIVERSITY_WAVES = 0.125
SIZES = (64, 128, 256)
FOCAL_OVERSAMPLE = 4
PIXEL_BINS = (1, 2, 4)


def pupil_grid(size: int) -> tuple[np.ndarray, np.ndarray]:
    coordinates = (np.arange(size, dtype=np.float64) - (size - 1) / 2) / size
    x, y = np.meshgrid(coordinates, coordinates, indexing="xy")
    rho2_over_d2 = x * x + y * y
    pupil = rho2_over_d2 <= 0.25
    u = 4.0 * rho2_over_d2
    return pupil, u


def uniform_disk_nodes(radius_lambda_over_d: float, radial_count: int = 4,
                       azimuth_count: int = 8) -> list[tuple[float, float, float]]:
    if radius_lambda_over_d < 0:
        raise ValueError("disk radius must be non-negative")
    if radius_lambda_over_d == 0:
        return [(0.0, 0.0, 1.0)]
    radial_nodes, radial_weights = leggauss(radial_count)
    nodes = []
    for node, weight in zip(radial_nodes, radial_weights):
        # u=(rho/R)^2 is uniform for a uniform-brightness disk.
        radial_fraction = math.sqrt((node + 1.0) / 2.0)
        radial_weight = weight / 2.0 / azimuth_count
        for j in range(azimuth_count):
            angle = 2.0 * math.pi * j / azimuth_count
            nodes.append((radius_lambda_over_d * radial_fraction * math.cos(angle),
                          radius_lambda_over_d * radial_fraction * math.sin(angle),
                          radial_weight))
    return nodes


def psf_and_edge_path_fisher(size: int, diversity_edge_m: float,
                             source_radius_lambda_over_d: float = 0.0,
                             disk_radial_nodes: int = 4,
                             disk_azimuth_nodes: int = 8) -> dict[str, float]:
    pupil, u = pupil_grid(size)
    coordinates = (np.arange(size, dtype=np.float64) - (size - 1) / 2) / size
    x_norm, y_norm = np.meshgrid(coordinates, coordinates, indexing="xy")
    k = 2.0 * math.pi / LAMBDA_M
    focal_size = size * FOCAL_OVERSAMPLE
    intensity = np.zeros((focal_size, focal_size), dtype=np.float64)
    d_intensity = np.zeros_like(intensity)
    source_nodes = uniform_disk_nodes(source_radius_lambda_over_d,
                                      disk_radial_nodes, disk_azimuth_nodes)
    for theta_x, theta_y, source_weight in source_nodes:
        tilt_phase = 2.0 * math.pi * (theta_x * x_norm + theta_y * y_norm)
        field_in = pupil.astype(np.complex128) * np.exp(1j * (k * diversity_edge_m * u + tilt_phase))
        dfield_dh = 1j * k * u * field_in
        field = np.fft.fftshift(np.fft.fft2(field_in, s=(focal_size, focal_size), norm="ortho"))
        dfield = np.fft.fftshift(np.fft.fft2(dfield_dh, s=(focal_size, focal_size), norm="ortho"))
        intensity += source_weight * np.abs(field) ** 2
        d_intensity += source_weight * 2.0 * np.real(np.conjugate(field) * dfield)
    flux = float(intensity.sum(dtype=np.float64))
    d_flux = float(d_intensity.sum(dtype=np.float64))
    probability = intensity / flux
    d_probability = (d_intensity * flux - intensity * d_flux) / (flux * flux)
    boundary_mask = np.zeros_like(probability, dtype=bool)
    boundary_mask[[0, -1], :] = True
    boundary_mask[:, [0, -1]] = True
    one_sample_boundary_probability_mass = float(probability[boundary_mask].sum(dtype=np.float64))
    def classical_fisher(prob: np.ndarray, derivative: np.ndarray,
                         min_probability: float = 1e-14) -> float:
        valid = prob > min_probability
        return float(np.sum(derivative[valid] ** 2 / prob[valid], dtype=np.float64))

    fine_grid_fisher = classical_fisher(probability, d_probability)
    pixel_sampling_fisher = {}
    nyquist_pixel_probability = None
    nyquist_pixel_derivative = None
    for b in PIXEL_BINS:
        pixel_probability = probability.reshape(focal_size // b, b, focal_size // b, b).sum(axis=(1, 3))
        pixel_derivative = d_probability.reshape(focal_size // b, b, focal_size // b, b).sum(axis=(1, 3))
        pixel_sampling_fisher[str(b)] = classical_fisher(pixel_probability, pixel_derivative)
        if b == FOCAL_OVERSAMPLE // 2:
            nyquist_pixel_probability = pixel_probability
            nyquist_pixel_derivative = pixel_derivative
    if nyquist_pixel_probability is None or nyquist_pixel_derivative is None:
        raise AssertionError("Nyquist detector bin was not constructed")
    fisher_threshold_sensitivity = {
        str(threshold): classical_fisher(nyquist_pixel_probability,
                                         nyquist_pixel_derivative, threshold)
        for threshold in (1e-16, 1e-14, 1e-12)
    }
    integrated_pixel_fisher = pixel_sampling_fisher[str(FOCAL_OVERSAMPLE // 2)]
    registration_fisher = {}
    for shift_x, shift_y in ((0, 0), (1, 0), (1, 1)):
        shifted_p = np.roll(probability, shift=(shift_y, shift_x), axis=(0, 1))
        shifted_dp = np.roll(d_probability, shift=(shift_y, shift_x), axis=(0, 1))
        b = FOCAL_OVERSAMPLE // 2
        shifted_p = shifted_p.reshape(focal_size // b, b, focal_size // b, b).sum(axis=(1, 3))
        shifted_dp = shifted_dp.reshape(focal_size // b, b, focal_size // b, b).sum(axis=(1, 3))
        registration_fisher[f"fine_shift_{shift_x}_{shift_y}"] = classical_fisher(shifted_p, shifted_dp)
    result = {
        "source_disk_radius_lambda_over_D": source_radius_lambda_over_d,
        "source_quadrature_nodes": len(source_nodes),
        "pupil_flux_samples": float(pupil.sum()),
        "focal_flux_relative_error": abs(flux - float(pupil.sum())) / float(pupil.sum()),
        "one_fine_sample_boundary_probability_mass": one_sample_boundary_probability_mass,
        "fine_sampled_fisher_per_photon_inv_m2": fine_grid_fisher,
        "pixel_integrated_fisher_by_bin_width_inv_m2": pixel_sampling_fisher,
        "nyquist_pixel_integrated_fisher_per_photon_inv_m2": integrated_pixel_fisher,
        "nyquist_pixel_fisher_probability_threshold_sensitivity_inv_m2": fisher_threshold_sensitivity,
        "pixel_pitch_lambda_over_D_by_bin_width": {
            str(b): b / FOCAL_OVERSAMPLE for b in PIXEL_BINS
        },
        "nyquist_pixel_registration_fisher_per_photon_inv_m2": registration_fisher,
    }
    if source_radius_lambda_over_d == 0.0:
        u_inside = u[pupil]
        qfi_discrete = 4.0 * k * k * float(np.var(u_inside, dtype=np.float64))
        result.update({
            "discrete_pupil_pure_state_qfi_per_photon_inv_m2": qfi_discrete,
            "continuum_pupil_qfi_limit_per_photon_inv_m2": k * k / 3.0,
            "fine_to_discrete_quantum_information_ratio": fine_grid_fisher / qfi_discrete,
            "pixel_integrated_to_discrete_quantum_information_ratio": integrated_pixel_fisher / qfi_discrete,
        })
    return result


def main() -> None:
    rows = []
    for size in SIZES:
        in_focus = psf_and_edge_path_fisher(size, 0.0)
        plus = psf_and_edge_path_fisher(size, EDGE_DIVERSITY_WAVES * LAMBDA_M)
        minus = psf_and_edge_path_fisher(size, -EDGE_DIVERSITY_WAVES * LAMBDA_M)
        diversity_average = (plus["nyquist_pixel_integrated_fisher_per_photon_inv_m2"]
                            + minus["nyquist_pixel_integrated_fisher_per_photon_inv_m2"]) / 2.0
        fine_average = (plus["fine_sampled_fisher_per_photon_inv_m2"]
                        + minus["fine_sampled_fisher_per_photon_inv_m2"]) / 2.0
        row = {
            "pupil_grid_size": size,
            "in_focus": in_focus,
            "diversity_plus_lambda_over_8": plus,
            "diversity_minus_lambda_over_8": minus,
            "equal_photon_two_plane_average_fisher_per_photon_inv_m2": diversity_average,
            "equal_photon_two_plane_fine_grid_fisher_per_photon_inv_m2": fine_average,
            "equal_photon_two_plane_qfi_fraction": diversity_average
                / plus["discrete_pupil_pure_state_qfi_per_photon_inv_m2"],
        }
        if in_focus["focal_flux_relative_error"] > 1e-12:
            raise AssertionError(f"Parseval/flux check failed at grid {size}")
        if max(plus["fine_to_discrete_quantum_information_ratio"],
               minus["fine_to_discrete_quantum_information_ratio"],
               plus["pixel_integrated_to_discrete_quantum_information_ratio"],
               minus["pixel_integrated_to_discrete_quantum_information_ratio"]) > 1.0 + 1e-9:
            raise AssertionError(f"Classical Fisher exceeded pure-state QFI at grid {size}")
        rows.append(row)

    disk_rows = []
    for size in (128, 256):
        for radius in (0.01, 0.1, 0.5, 1.0):
            plus = psf_and_edge_path_fisher(size, EDGE_DIVERSITY_WAVES * LAMBDA_M, radius)
            minus = psf_and_edge_path_fisher(size, -EDGE_DIVERSITY_WAVES * LAMBDA_M, radius)
            if max(plus["focal_flux_relative_error"], minus["focal_flux_relative_error"]) > 1e-12:
                raise AssertionError(f"Disk Parseval/flux check failed at grid {size}, radius {radius}")
            if not math.isclose(plus["nyquist_pixel_integrated_fisher_per_photon_inv_m2"],
                                minus["nyquist_pixel_integrated_fisher_per_photon_inv_m2"],
                                rel_tol=1e-12):
                raise AssertionError(f"Positive/negative diversity asymmetry at grid {size}, radius {radius}")
            disk_rows.append({
                "pupil_grid_size": size,
                "source_radius_lambda_over_D": radius,
                "plus_diversity": plus,
                "minus_diversity": minus,
                "equal_photon_two_plane_pixel_integrated_fisher_per_photon_inv_m2":
                    (plus["nyquist_pixel_integrated_fisher_per_photon_inv_m2"]
                     + minus["nyquist_pixel_integrated_fisher_per_photon_inv_m2"]) / 2.0,
            })

    disk_quadrature_refinement = []
    for radius in (0.5, 1.0):
        coarse = psf_and_edge_path_fisher(256, EDGE_DIVERSITY_WAVES * LAMBDA_M, radius, 4, 8)
        refined = psf_and_edge_path_fisher(256, EDGE_DIVERSITY_WAVES * LAMBDA_M, radius, 8, 16)
        coarse_fisher = coarse["nyquist_pixel_integrated_fisher_per_photon_inv_m2"]
        refined_fisher = refined["nyquist_pixel_integrated_fisher_per_photon_inv_m2"]
        disk_quadrature_refinement.append({
            "pupil_grid_size": 256,
            "source_radius_lambda_over_D": radius,
            "coarse_radial_x_azimuthal_nodes": [4, 8],
            "refined_radial_x_azimuthal_nodes": [8, 16],
            "coarse_fisher_per_photon_inv_m2": coarse_fisher,
            "refined_fisher_per_photon_inv_m2": refined_fisher,
            "relative_change": (refined_fisher - coarse_fisher) / refined_fisher,
        })

    reference_diameter_m = 10.0
    reference_distance_ly = 1000.0
    reference_magnitude_ab = 10.0
    reference_photons = (math.pi * reference_diameter_m**2 / 4.0 * ETA * EXPOSURE_S
                         * photon_flux_ab0_ph_m2_s()
                         * 10.0**(-0.4 * reference_magnitude_ab))
    reference_edge_path_m = (reference_diameter_m**2
                             / (8.0 * reference_distance_ly * LY_METRES))
    reference_pixel_fisher = rows[-1]["diversity_plus_lambda_over_8"][
        "nyquist_pixel_integrated_fisher_per_photon_inv_m2"]
    reference_pixel_snr = reference_edge_path_m * math.sqrt(reference_photons * reference_pixel_fisher)
    reference_qfi_snr = ideal_snr_q(reference_diameter_m, reference_distance_ly,
                                    reference_magnitude_ab)

    result = {
        "status": "simulated_cpu_reference_point_and_uniform_disk",
        "python": platform.python_version(),
        "numpy": np.__version__,
        "model": {
            "propagation": "Fraunhofer FFT of scalar pupil field",
            "wavelength_nm": LAMBDA_M * 1e9,
            "source": "on-axis point source, pure spatial mode",
            "pupil": "unobstructed circular aperture, uniform amplitude",
            "phase_parameter": "edge optical path h multiplying u=4*rho^2/D^2",
            "phase_diversity_edge_waves": EDGE_DIVERSITY_WAVES,
            "focal_oversampling_factor": FOCAL_OVERSAMPLE,
            "detector_pixel": "2x2 integrated fine samples, nominal width lambda*f/(2D), Nyquist pitch",
            "pixel_pitch_sweep": "bin widths 1, 2, 4 correspond to lambda/(4D), lambda/(2D), lambda/D; registration sweep offsets grid boundaries by zero or one fine sample (half a detector pitch)",
            "extended_source": "uniform-brightness angular disk integrated incoherently with 4x8 Gauss-Legendre/polar quadrature",
            "fine_grid": "zero-padded focal plane; comparison grid is not a detector",
            "q_relation": "h = D^2*q/8; D omitted from this scale-free edge-path comparison",
        },
        "rows": rows,
        "extended_disk_phase_diversity_rows": disk_rows,
        "extended_disk_quadrature_refinement": disk_quadrature_refinement,
        "monochromatic_550nm_with_band_photon_count_reference_scenario": {
            "aperture_diameter_m": reference_diameter_m,
            "distance_ly": reference_distance_ly,
            "magnitude_ab": reference_magnitude_ab,
            "exposure_s": EXPOSURE_S,
            "throughput": ETA,
            "photons_from_500_600nm_band_model": reference_photons,
            "edge_curvature_path_m": reference_edge_path_m,
            "phase_diversity_pixel_fisher_per_photon_inv_m2": reference_pixel_fisher,
            "predicted_pixel_measurement_snr_q": reference_pixel_snr,
            "ideal_point_source_qfi_snr_from_c02": reference_qfi_snr,
            "pixel_snr_over_qfi_snr": reference_pixel_snr / reference_qfi_snr,
            "warning": "Combines band-integrated photon count with monochromatic 550 nm Fisher; indicative scale only, not a broadband result.",
        },
        "limitations": [
            "The extended disk is a uniform-brightness incoherent angular model, not a realistic stellar atmosphere or thermal photon-statistics model.",
            "The registration sweep is limited to a centered symmetric point/disk scene and discrete half-pixel offsets; it does not cover off-axis sources, asymmetric aberrations, finite crop clipping, or subpixel centering errors.",
            "The in-focus null and phase-diversity values require convergence with pupil sampling.",
            "A defocus offset with the same pupil mode as source curvature remains degenerate without independent calibration.",
            "No Monte Carlo reconstruction, real observation, hardware, CUDA, or material model is included.",
        ],
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

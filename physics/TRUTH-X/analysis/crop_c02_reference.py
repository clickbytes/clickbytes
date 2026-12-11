"""Independent standard-library reference calculations for TRUTH-CROP C02.

This is an analytical check of the proposal's equations, not an instrument
simulation. Run with: python analysis/crop_c02_reference.py
"""

from __future__ import annotations

import json
import math
from decimal import Decimal, localcontext

H_PLANCK = 6.62607015e-34  # J s, exact SI value
C_LIGHT = 299_792_458.0  # m/s, exact SI value
JANSKY = 1e-26  # W m^-2 Hz^-1
LY_METRES = 9.4607304725808e15
LAMBDA_M = 550e-9
AB_ZERO_JY = 3631.0
ETA = 0.5
EXPOSURE_S = 3600.0
SNR_TARGET = 100.0


def path_difference_m(q_per_m: float, x_m: tuple[float, float, float],
                      n: tuple[float, float, float]) -> float:
    """Exact spherical path difference |r n-x|-r, evaluated stably via q=1/r.

    The expression avoids subtracting two distances of order r. q=0 is the
    plane-wave limit and returns -n dot x.
    """
    if not math.isfinite(q_per_m) or q_per_m < 0:
        raise ValueError("q must be finite and non-negative")
    if len(x_m) != 3 or len(n) != 3:
        raise ValueError("x and n must be three-dimensional vectors")
    if not all(math.isfinite(v) for v in (*x_m, *n)):
        raise ValueError("x and n must contain finite values")
    n2 = math.fsum(ni * ni for ni in n)
    if not math.isclose(n2, 1.0, rel_tol=0.0, abs_tol=1e-12):
        raise ValueError("n must be a unit direction vector")
    a = math.fsum(ni * xi for ni, xi in zip(n, x_m))
    x2 = math.fsum(xi * xi for xi in x_m)
    radicand = 1.0 - 2.0 * q_per_m * a + q_per_m * q_per_m * x2
    if radicand < 0.0:
        raise ValueError("invalid geometry: negative square-root argument")
    return (q_per_m * x2 - 2.0 * a) / (math.sqrt(radicand) + 1.0)


def curvature_after_tilt_m(q_per_m: float, a_m: float, s_m2: float) -> float:
    """Exact transverse curvature path after removing the first-order tilt."""
    if not all(math.isfinite(v) for v in (q_per_m, a_m, s_m2)) or q_per_m < 0 or s_m2 < 0:
        raise ValueError("q and s must be non-negative and finite")
    one_minus_aq = 1.0 - a_m * q_per_m
    if one_minus_aq <= 0.0:
        raise ValueError("source must remain in front of the aperture plane")
    radicand = one_minus_aq * one_minus_aq + s_m2 * q_per_m * q_per_m
    denominator = math.sqrt(radicand) + one_minus_aq
    if denominator <= 0.0:
        raise ValueError("geometry is outside the forward-source domain")
    return s_m2 * q_per_m / denominator


def decimal_path_difference_m(q_per_m: float, x_m: tuple[float, float, float],
                              n: tuple[float, float, float]) -> Decimal:
    """Independent direct-distance reference using 80-digit Decimal arithmetic."""
    if q_per_m <= 0:
        raise ValueError("finite positive q required for Decimal reference")
    with localcontext() as ctx:
        ctx.prec = 80
        q = Decimal.from_float(q_per_m)
        r = Decimal(1) / q
        a = sum((Decimal.from_float(ni) * Decimal.from_float(xi)
                 for ni, xi in zip(n, x_m)), Decimal(0))
        x2 = sum((Decimal.from_float(xi) ** 2 for xi in x_m), Decimal(0))
        return (r * r - 2 * r * a + x2).sqrt() - r


def decimal_curvature_after_tilt_m(q_per_m: float, a_m: float, s_m2: float) -> Decimal:
    """Independent direct Decimal reference after subtracting the geometric tilt."""
    with localcontext() as ctx:
        ctx.prec = 80
        q = Decimal.from_float(q_per_m)
        a = Decimal.from_float(a_m)
        s = Decimal.from_float(s_m2)
        r = Decimal(1) / q
        return ((r - a) ** 2 + s).sqrt() - (r - a)


def photon_flux_ab0_ph_m2_s() -> float:
    """Photon flux for flat AB=0 F_nu integrated over 500--600 nm."""
    nu_low = C_LIGHT / 600e-9
    nu_high = C_LIGHT / 500e-9
    # Integral F_nu/(h nu) dnu = F_nu/h * ln(nu_high/nu_low).
    return AB_ZERO_JY * JANSKY / H_PLANCK * math.log(nu_high / nu_low)


def ideal_snr_q(diameter_m: float, distance_ly: float, magnitude_ab: float,
                exposure_s: float = EXPOSURE_S, eta: float = ETA) -> float:
    """Proposal's ideal point-source QFI SNR under its stated assumptions."""
    if diameter_m <= 0 or distance_ly <= 0 or exposure_s < 0 or eta < 0:
        raise ValueError("diameter/distance must be positive; time/eta non-negative")
    photons = (math.pi * diameter_m**2 / 4.0 * eta * exposure_s
               * photon_flux_ab0_ph_m2_s() * 10.0**(-0.4 * magnitude_ab))
    curvature_edge_m = diameter_m**2 / (8.0 * distance_ly * LY_METRES)
    return (2.0 * math.pi / LAMBDA_M * curvature_edge_m
            * math.sqrt(photons / 3.0))


def point_source_qfi_per_photon_m2(diameter_m: float,
                                   wavelength_m: float = LAMBDA_M) -> float:
    """Pure-state spatial QFI for q under uniform illumination of a circular pupil."""
    if diameter_m <= 0 or wavelength_m <= 0:
        raise ValueError("diameter and wavelength must be positive")
    phase_slope_scale = (2.0 * math.pi / wavelength_m) * diameter_m**2 / 8.0
    # u=4*rho^2/D^2 is uniform over pupil area, Var(u)=1/12; F_Q=4 Var(dphi/dq).
    return phase_slope_scale**2 / 3.0


def equivalent_calibration_path_budget_m(diameter_m: float, distance_ly: float,
                                         relative_q_error: float) -> float:
    """Allowable edge-path calibration error if calibration alone sets q error."""
    if diameter_m <= 0 or distance_ly <= 0 or relative_q_error <= 0:
        raise ValueError("diameter, distance, and relative error must be positive")
    edge_curvature = diameter_m**2 / (8.0 * distance_ly * LY_METRES)
    return relative_q_error * edge_curvature


def required_diameter_m(distance_ly: float, magnitude_ab: float,
                        target_snr: float = SNR_TARGET) -> float:
    """Invert ideal_snr_q analytically for aperture diameter."""
    if distance_ly <= 0 or target_snr <= 0:
        raise ValueError("distance and target SNR must be positive")
    c = (math.pi / 4.0 * ETA * EXPOSURE_S * photon_flux_ab0_ph_m2_s()
         * 10.0**(-0.4 * magnitude_ab))
    return (4.0 * math.sqrt(3.0) * LAMBDA_M * distance_ly * LY_METRES
            * target_snr / (math.pi * math.sqrt(c))) ** (1.0 / 3.0)


def calibration_identifiability_demo(observation_sigma: float = 1.0,
                                    calibration_sigma: float = 0.1) -> dict[str, float | bool]:
    """Fisher control for z_obs=q_scaled+delta and z_cal=delta.

    The first measurement alone has a rank-one Fisher matrix. An independent
    calibration adds information on delta; the marginalized q variance is
    observation_sigma^2 + calibration_sigma^2.
    """
    if observation_sigma <= 0 or calibration_sigma <= 0:
        raise ValueError("measurement uncertainties must be positive")
    f_obs = 1.0 / observation_sigma**2
    f_cal = 1.0 / calibration_sigma**2
    # Parameters are [q_scaled, delta_inst].
    f00, f01, f11 = f_obs, f_obs, f_obs + f_cal
    determinant = f00 * f11 - f01 * f01
    q_variance_marginal = f11 / determinant
    profiled_delta_per_q = -f_obs / (f_obs + f_cal)
    profile_precision = f_obs * f_cal / (f_obs + f_cal)
    one_sigma = math.sqrt(q_variance_marginal)
    return {
        "uncalibrated_rank_deficient": True,
        "calibrated_determinant": determinant,
        "calibrated_q_sigma": math.sqrt(q_variance_marginal),
        "expected_q_sigma": math.sqrt(observation_sigma**2 + calibration_sigma**2),
        "profiled_delta_per_q": profiled_delta_per_q,
        "calibrated_profile_chi2_at_q_1": profile_precision,
        "profile_chi2_at_marginal_one_sigma": one_sigma**2 * profile_precision,
        "uncalibrated_profile_chi2_at_any_q": 0.0,
    }


def main() -> None:
    # Known geometry checks: q=0 is a plane wave; transverse curvature tends to 0.
    assert math.isclose(path_difference_m(0.0, (1.0, 2.0, 3.0), (1.0, 0.0, 0.0)), -1.0)
    assert curvature_after_tilt_m(0.0, 0.0, 25.0) == 0.0
    # On axis, the first finite-distance term is rho^2/(2r) = q*rho^2/2.
    q_test = 1.0 / (1000.0 * LY_METRES)
    rho2_test = 25.0
    exact = curvature_after_tilt_m(q_test, 0.0, rho2_test)
    paraxial = q_test * rho2_test / 2.0
    assert math.isclose(exact, paraxial, rel_tol=1e-15)
    x_ref = (3.0, 4.0, 0.0)
    n_ref = (0.0, 0.0, 1.0)
    stable_ref = path_difference_m(q_test, x_ref, n_ref)
    decimal_ref = decimal_path_difference_m(q_test, x_ref, n_ref)
    assert math.isclose(stable_ref, float(decimal_ref), rel_tol=1e-14)
    x_off = (3.0, 4.0, 0.0)
    n_off = (0.6, 0.0, 0.8)
    stable_off = path_difference_m(q_test, x_off, n_off)
    decimal_off = decimal_path_difference_m(q_test, x_off, n_off)
    assert math.isclose(stable_off, float(decimal_off), rel_tol=1e-14)
    a_off = math.fsum(ni * xi for ni, xi in zip(n_off, x_off))
    s_off = math.fsum(xi * xi for xi in x_off) - a_off * a_off
    curvature_off = curvature_after_tilt_m(q_test, a_off, s_off)
    decimal_curvature_off = decimal_curvature_after_tilt_m(q_test, a_off, s_off)
    assert math.isclose(curvature_off, float(decimal_curvature_off), rel_tol=1e-14)
    identifiability = calibration_identifiability_demo()
    assert math.isclose(identifiability["calibrated_q_sigma"],
                        identifiability["expected_q_sigma"], rel_tol=1e-14)
    assert math.isclose(identifiability["profile_chi2_at_marginal_one_sigma"],
                        1.0, rel_tol=1e-14)
    qfi_10m = point_source_qfi_per_photon_m2(10.0)
    photons_10m = (math.pi * 10.0**2 / 4.0 * ETA * EXPOSURE_S
                   * photon_flux_ab0_ph_m2_s() * 10.0**(-0.4 * 10.0))
    qfi_snr_10m = (1.0 / (1000.0 * LY_METRES)
                   * math.sqrt(photons_10m * qfi_10m))
    assert math.isclose(qfi_snr_10m, ideal_snr_q(10.0, 1000.0, 10.0), rel_tol=1e-14)

    magnitudes = (0, 5, 10, 15, 20)
    distances = (10, 30, 100, 300, 1000)
    margin_distances = (1200, 1500)
    table = {str(r): [round(required_diameter_m(r, m), 2) for m in magnitudes]
             for r in distances}
    margin_table = {str(r): [round(required_diameter_m(r, m), 2) for m in magnitudes]
                    for r in margin_distances}
    snr_10m = ideal_snr_q(10.0, 1000.0, 10.0)
    result = {
        "status": "analytical_reproduction_only",
        "assumptions": {
            "band_nm": [500, 600], "representative_lambda_nm": 550,
            "throughput": ETA, "exposure_s": EXPOSURE_S,
            "target_snr_q": SNR_TARGET, "magnitudes_ab": magnitudes,
            "distance_rows_ly": distances,
            "margin_stress_test_rows_ly": margin_distances,
        },
        "ab_zero_photon_flux_m2_s": photon_flux_ab0_ph_m2_s(),
        "required_diameter_m_by_distance_and_magnitude": table,
        "margin_stress_test_diameter_m_by_distance_and_magnitude": margin_table,
        "snr_q_at_10m_1000ly_10mag": snr_10m,
        "point_source_qfi_per_photon_at_10m_m2": qfi_10m,
        "snr_from_qfi_derivation_at_10m_1000ly_10mag": qfi_snr_10m,
        "equivalent_calibration_path_budget_10m_1000ly_1pct_m":
            equivalent_calibration_path_budget_m(10.0, 1000.0, 0.01),
        "q_zero_curvature_path_m": curvature_after_tilt_m(0.0, 0.0, 25.0),
        "on_axis_curvature_at_1000ly_for_rho2_25m2_m": exact,
        "paraxial_limit_for_same_case_m": paraxial,
        "stable_vs_decimal_path_difference_m": {
            "stable_q_expression": stable_ref,
            "decimal_80_digit_direct_distance": str(decimal_ref),
        },
        "off_axis_stable_vs_decimal_path_difference_m": {
            "stable_q_expression": stable_off,
            "decimal_80_digit_direct_distance": str(decimal_off),
        },
        "off_axis_curvature_residual_after_tilt_m": {
            "stable_q_expression": curvature_off,
            "decimal_80_digit_direct_distance": str(decimal_curvature_off),
            "a_m": a_off,
            "s_m2": s_off,
        },
        "calibration_identifiability_control_dimensionless": identifiability,
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

"""Geometry and data-rate calculator for the TRUTH-CROP Focus Center concept.

Run with: python analysis/focus_center_budget.py
All storage/rate values use decimal units; no detector feasibility is implied.
"""

from __future__ import annotations

import json

FULL_SIDE_PX = 31_623  # approximately sqrt(1 billion pixels)
ROI_SIDE_PX = 1_440
BITS_PER_PIXEL = 16
FPS = 100
SURVEY_FPS_CASES = (0.1, 1.0, 10.0)
FOCAL_LENGTH_M = 150.0  # 10 m aperture at f/15
WAVELENGTH_M = 550e-9
PITCH_M = (5e-6, 4.125e-6, 2e-6, 1e-6, 560e-9, 250e-9, 100e-9, 50e-9, 10e-9)


def angular_width_arcsec(pixels: int, pitch_m: float, focal_length_m: float) -> float:
    return pixels * pitch_m / focal_length_m * 206_264.80624709636


def row(pitch_m: float) -> dict[str, float | int]:
    full_pixels = FULL_SIDE_PX**2
    roi_pixels = ROI_SIDE_PX**2
    return {
        "pitch_um": pitch_m * 1e6,
        "full_width_mm": FULL_SIDE_PX * pitch_m * 1e3,
        "roi_width_mm": ROI_SIDE_PX * pitch_m * 1e3,
        "full_fov_arcsec": angular_width_arcsec(FULL_SIDE_PX, pitch_m, FOCAL_LENGTH_M),
        "roi_fov_arcsec": angular_width_arcsec(ROI_SIDE_PX, pitch_m, FOCAL_LENGTH_M),
        "pixel_count_ratio": full_pixels / roi_pixels,
        "full_frame_MB_decimal": full_pixels * BITS_PER_PIXEL / 8 / 1e6,
        "roi_frame_MB_decimal": roi_pixels * BITS_PER_PIXEL / 8 / 1e6,
        "full_rate_GB_s_decimal": full_pixels * BITS_PER_PIXEL / 8 * FPS / 1e9,
        "roi_rate_MB_s_decimal": roi_pixels * BITS_PER_PIXEL / 8 * FPS / 1e6,
        "nyquist_pitch_um_at_550nm_f15": WAVELENGTH_M * 15 / 2 * 1e6,
        "airy_diameter_um_at_550nm_f15": 2.44 * WAVELENGTH_M * 15 * 1e6,
        "pixels_per_airy_diameter": 2.44 * WAVELENGTH_M * 15 / pitch_m,
    }


def main() -> None:
    full_pixels = FULL_SIDE_PX**2
    roi_pixels = ROI_SIDE_PX**2
    bytes_per_pixel = BITS_PER_PIXEL / 8
    full_reference_rate = full_pixels * bytes_per_pixel * FPS
    mixed_cadence = []
    for survey_fps in SURVEY_FPS_CASES:
        # Count the ROI once at science cadence; survey cadence reads only the
        # peripheral pixels in this idealized non-overlapping schedule.
        aggregate_rate = ((full_pixels - roi_pixels) * bytes_per_pixel * survey_fps
                          + roi_pixels * bytes_per_pixel * FPS)
        mixed_cadence.append({
            "survey_fps": survey_fps,
            "science_roi_fps": FPS,
            "aggregate_raw_rate_GB_s_decimal": aggregate_rate / 1e9,
            "reduction_vs_full_sensor_at_100fps": full_reference_rate / aggregate_rate,
        })
    print(json.dumps({
        "status": "geometric_and_data_budget_only",
        "assumptions": {
            "full_side_px": FULL_SIDE_PX,
            "full_pixel_count": FULL_SIDE_PX**2,
            "roi_side_px": ROI_SIDE_PX,
            "roi_pixel_count": ROI_SIDE_PX**2,
            "bit_depth": BITS_PER_PIXEL,
            "fps": FPS,
            "aperture_m": 10.0,
            "focal_ratio": 15.0,
            "focal_length_m": FOCAL_LENGTH_M,
            "wavelength_nm": WAVELENGTH_M * 1e9,
            "units": "decimal MB/GB; angles use small-angle approximation",
        },
        "rows": [row(p) for p in PITCH_M],
        "mixed_survey_and_science_cadence": mixed_cadence,
    }, indent=2))


if __name__ == "__main__":
    main()

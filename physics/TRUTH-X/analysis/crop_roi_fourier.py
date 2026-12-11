"""Direct separable Fraunhofer integral over a finite pixel ROI.

Coordinates in the pupil are in aperture diameters. Detector coordinates
are in lambda/D at the modeled wavelength. Pointing is in detector pixels
at the chosen pitch, which defaults to the monochromatic Nyquist pitch.
"""

import numpy as np


class RoiFourier:
    def __init__(self, grid, side, sampling, pitch_lambda_over_d=0.5):
        if min(grid, side, sampling) <= 0 or pitch_lambda_over_d <= 0:
            raise ValueError("Grid, crop, sampling, and pitch must be positive.")
        x = (np.arange(grid) - (grid - 1) / 2) / grid
        self.x, self.y = np.meshgrid(x, x, indexing="xy")
        self.u = 4 * (self.x**2 + self.y**2)
        self.mask = self.u <= 1
        self.side = side
        self.sampling = sampling
        count = side * sampling
        self.pitch = pitch_lambda_over_d
        step = self.pitch / sampling
        coord = (np.arange(count) + 0.5 - count / 2) * step
        self.kernel = np.exp(-2j * np.pi * np.outer(coord, x))
        self.norm = self.mask.sum() * (grid / step)**2

    def evaluate(self, total_defocus_waves, pointing_pixels):
        """Return Poisson probabilities and derivatives wrt waves, x/y pixels."""
        ox, oy = pointing_pixels
        tx, ty = 2 * np.pi * self.pitch * self.x, 2 * np.pi * self.pitch * self.y
        phase = 2 * np.pi * total_defocus_waves * self.u + ox * tx + oy * ty
        pupil = self.mask * np.exp(1j * phase)
        field = self.kernel @ pupil @ self.kernel.T
        derivatives = []
        for generator in (2 * np.pi * self.u, tx, ty):
            dfield = self.kernel @ (1j * generator * pupil) @ self.kernel.T
            derivatives.append(2 * np.real(field.conj() * dfield))

        def bins(array):
            shape = (self.side, self.sampling, self.side, self.sampling)
            return array.reshape(shape).sum(axis=(1, 3)).ravel() / self.norm

        return bins(abs(field)**2), np.stack([bins(d) for d in derivatives])

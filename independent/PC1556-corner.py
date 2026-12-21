"""Second variation in the 3D modulation and one-sided sliding derivatives.

The reduction to four forced scalar equations is exact at order rho.
This script discretizes those equations to check signs and coefficients.
"""

import numpy as np
from scipy.linalg import solveh_banded


WIDTH = np.pi/4
LENGTH = 3*WIDTH
ENERGY = 16*np.pi/3


def second_variation(cells, resolution):
    step = WIDTH/resolution
    half = 3*cells*resolution
    index = np.arange(-half+1, half)
    layer = np.abs(index)
    cell, local = divmod(layer, 3*resolution)
    r = local*step
    u = np.where(local <= resolution, np.sin(2*r), np.cos(r-WIDTH))
    u *= (-.5)**cell
    # Nodal average of the two one-sided potentials at an interior jump.
    dielectric = np.where(local < resolution, 17/4, 5/4).astype(float)
    dielectric[(local == resolution) | (local == 0)] = 11/4
    dielectric[index == 0] = 17/4
    # Real left and imaginary right forcing for the positive y increment.
    # Negative y only changes the sign of the second column.
    force = np.zeros((len(index), 2))
    left, right = index < 0, index > 0
    force[left, 0] = -np.cos(8*r[left]/3)*u[left]/4
    force[right, 1] = -np.cos(8*(r[right]+2*WIDTH)/3)*u[right]/2
    shift = 0.
    trace = 0.
    for ky in (-9.5, 10.5):
        band = np.empty((2, len(index)))
        band[0] = 2/step**2 + ky**2 + 99*dielectric
        band[1] = -1/step**2
        response = solveh_banded(band, force, lower=True)
        residual = band[0, :, None]*response - force
        residual[1:] += band[1, :-1, None]*response[:-1]
        residual[:-1] += band[1, :-1, None]*response[1:]
        assert np.max(abs(residual)) < 2e-10
        assert response[half-1, 0] < 0
        # Multiplicity two for the two w increments.
        shift += 2*99*step*np.sum(force*response)/ENERGY
        trace += 2*99**2*np.sum(response[half-1]**2)
    assert shift > 0 and trace > 0
    return np.array([shift, -16*shift/9, -3*LENGTH*trace/ENERGY])


if __name__ == '__main__':
    print('cells mesh   z2             t2              slope jump / rho^2')
    for cells in (18, 28):
        estimates = []
        for resolution in (32, 64, 128, 256, 512):
            values = second_variation(cells, resolution)
            estimates.append(values)
            print(f"{cells:3d} {resolution:4d}", *[f'{v: .11f}' for v in values])
        ratio = np.diff(estimates, axis=0)
        assert np.max(abs(ratio[-1]/ratio[-2]-.25)) < .004
        extrapolated = estimates[-1] + ratio[-1]/3
        print('Richardson', *[f'{v: .11f}' for v in extrapolated])
        if cells == 18:
            previous = extrapolated
        else:
            assert np.max(abs(previous-extrapolated)) < 1e-10

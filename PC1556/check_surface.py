"""Solve the outgoing Maxwell matching equation and test its linewidth slopes.

Requires mpmath. The computation is for the layered limit rho = 0.
Tangential diffraction orders decouple exactly in this limit.
"""
from mpmath import mp

mp.dps = 75
width = mp.pi / 4
ky = mp.mpf(1) / 2


def permittivity(z, damping, value):
    return 1 + 3*(value - 1)/(4 - z**2 - 1j*damping*z)


def transfer(z, epsilon, length, wave_number=ky):
    normal = mp.sqrt(z**2*epsilon - wave_number**2)
    sine, cosine = mp.sin(normal*length), mp.cos(normal*length)
    return mp.matrix([[cosine, sine/normal], [-normal*sine, cosine]])


def outgoing_determinant(z, damping, coupling, wave_number=ky):
    """Odd normal fields from x=0 to the right high layer boundary."""
    low = permittivity(z, damping, mp.mpf(5)/4)
    high = permittivity(z, damping, mp.mpf(17)/4)
    # Start at x=pi/4. The right exterior has a low layer then a high one.
    cell = transfer(z, high, width, wave_number)*transfer(z, low, 2*width, wave_number)
    trace = cell[0, 0] + cell[1, 1]
    stable = (trace + mp.sqrt(trace**2 - 4))/2
    assert abs(stable) < 1
    admittance = -cell[1, 0]/(cell[1, 1] - stable)
    q = mp.sqrt(z**2 - wave_number**2)
    generator = mp.matrix([
        [0, 1, 0, 0],
        [wave_number**2-z**2*(high-coupling**2), 0, z*wave_number*coupling, 0],
        [0, 0, 0, 1],
        [z*wave_number*coupling, 0, -q**2, 0],
    ])
    layers = mp.expm(width*generator)
    radiation = mp.matrix([[-admittance, 1, 0, 0], [0, 0, -1j*q, 1]])
    odd = mp.matrix([[0, 0], [1, 0], [0, 0], [0, 1]])
    return mp.det(radiation*layers*odd)


def resonance(damping, coupling):
    pole = mp.findroot(lambda z: outgoing_determinant(z, damping, coupling),
                       (mp.mpf('0.99'), mp.mpf('1.01')), tol=mp.mpf('1e-65'))
    assert abs(outgoing_determinant(pole, damping, coupling)) < mp.mpf('1e-60')
    assert abs(pole - 1) < mp.mpf('0.01') and pole.imag < 0
    return pole


if __name__ == '__main__':
    low = transfer(1, mp.mpf(5)/4, 2*width)
    high = transfer(1, mp.mpf(17)/4, width)
    normal_cell = high*low
    shifted_cell = low*high
    assert mp.norm(normal_cell - mp.diag([mp.mpf('-0.5'), -2])) < mp.mpf('1e-65')
    assert mp.norm(shifted_cell - mp.diag([-2, mp.mpf('-0.5')])) < mp.mpf('1e-65')
    assert abs(outgoing_determinant(1, 0, 0)) < mp.mpf('1e-65')
    q = mp.sqrt(1 - ky**2)
    expected_loss = mp.mpf(5)/64
    expected_radiation = 3*q*mp.cos(q*width)**2/(338*mp.pi)
    print('expected slopes', mp.nstr(expected_loss, 15), mp.nstr(expected_radiation, 15))
    for power in (2, 4, 6, 8):
        amplitude = mp.power(10, -power)
        absorbing = resonance(amplitude, 0)
        leaking = resonance(0, amplitude)
        mixed = resonance(amplitude**2, amplitude)
        absorption = -absorbing.imag/amplitude
        radiation = -leaking.imag/amplitude**2
        combined = -mixed.imag/amplitude**2
        print('10^(-%d)' % power, *(mp.nstr(x, 16) for x in (absorption, radiation, combined)))
        assert abs(absorption/expected_loss - 1) < 10*amplitude**2
        assert abs(radiation/expected_radiation - 1) < 10*amplitude**2
        assert abs(combined/(expected_loss + expected_radiation) - 1) < 10*amplitude**2

    # Solve instead for complex tangential wave number at real frequency.
    for damping, coupling, temporal in [(mp.mpf('1e-10'), 0, expected_loss),
                                        (0, mp.mpf('1e-5'), expected_radiation)]:
        pole = mp.findroot(lambda k: outgoing_determinant(1, damping, coupling, k),
                           (mp.mpf('0.49'), mp.mpf('0.51')), tol=mp.mpf('1e-65'))
        spatial = pole.imag/(damping + coupling**2)
        print('spatial attenuation', mp.nstr(spatial, 15))
        assert abs(spatial*3/16/temporal - 1) < mp.mpf('1e-8')
        assert abs(outgoing_determinant(1, damping, coupling, pole)) < mp.mpf('1e-60')

    # At the dislocation, check the derivative using the right and left
    # decaying Bloch lines. The cut can approach from either material.
    def dislocation(z, shift):
        low_value = permittivity(z, 0, mp.mpf(5)/4)
        high_value = permittivity(z, 0, mp.mpf(17)/4)
        low = transfer(z, low_value, 2*width)
        cell = transfer(z, high_value, width)*low
        trace = cell[0, 0]+cell[1, 1]
        stable = (trace + mp.sqrt(trace**2-4))/2
        unstable = 1/stable
        left = mp.matrix([-cell[0, 1]/(cell[0, 0]-unstable), 1])
        right = mp.matrix([1, -cell[1, 0]/(cell[1, 1]-stable)])
        value = low_value if shift < 0 else high_value
        right = transfer(z, value, 3*width*shift)*low*right
        return left[0]*right[1]-left[1]*right[0]

    for shift in (mp.mpf('-1e-9'), mp.mpf('1e-9')):
        pole = mp.findroot(lambda z: dislocation(z, shift),
                           (mp.mpf('0.99'), mp.mpf('1.01')), tol=mp.mpf('1e-65'))
        slope = (pole-1)/shift
        print('structural secant', mp.nstr(slope, 15))
        assert abs(slope - mp.mpf(9)/16) < mp.mpf('1e-8')

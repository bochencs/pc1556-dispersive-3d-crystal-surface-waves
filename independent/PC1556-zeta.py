"""Finite-dimensional tests of the complex-momentum regularization."""

import numpy as np
from scipy.linalg import block_diag, sqrtm

J = np.diag([1., 1., 1., -1., -1., -1.])
axis = np.array([1., 0., 0.])


def cross(z):
    a, b, c = z
    return np.array([[0, -c, b], [c, 0, -a], [-b, a, 0]])


def maxwell(z):
    x = cross(z)
    return np.block([[np.zeros((3, 3)), x.conj().T], [x, np.zeros((3, 3))]])


def symbol(xi, eta, mass):
    z = xi + 1j*eta*axis
    w = maxwell(z)
    z2 = np.vdot(z, z).real
    q = np.outer(z, z.conj())/z2 if z2 else np.outer(axis, axis)
    q = block_diag(q, q.conj())
    p = np.eye(6)-q
    w += mass*J @ p
    assert np.linalg.norm(w@w - (z2+mass**2)*p) < 1e-10
    assert np.linalg.norm(q@w) < 1e-11
    return w, q, w/(z2+mass**2)


def check(momenta, B, eta, mass, root=False):
    mats = [symbol(xi, eta, mass) for xi in momenta]
    w, q, c = [block_diag(*cols) for cols in zip(*mats)]
    free = block_diag(*(maxwell(xi) for xi in momenta))
    I = np.eye(len(B))
    p = I-q
    A = B + w-free
    S = np.asarray(sqrtm(A), dtype=complex)
    Sinv = np.linalg.inv(S)
    D = q @ np.linalg.inv(q@A@q+p) @ q
    E = S @ D @ S
    H = Sinv @ w @ Sinv
    T = (I-E) @ S @ c @ S @ (I-E)
    F = I-T
    assert np.linalg.norm(E@E-E) < 5e-11
    assert np.linalg.norm(H@T-(I-E)) < 5e-10
    assert np.linalg.norm(T@H-(I-E)) < 5e-10
    assert np.linalg.norm(S @ F @ (Sinv @ w-E@S) - (free-B)) < 5e-10
    if not np.allclose(B, B.conj().T, atol=1e-12, rtol=0):
        return F
    vals = np.linalg.eigvalsh(H)
    assert np.linalg.norm(T-np.linalg.pinv(H, hermitian=True, rcond=1e-10)) < 1e-9
    schur = p @ (A-A@D@A) @ p + q
    schur_sqrt = np.asarray(sqrtm(schur), dtype=complex)
    G = (I-E) @ S @ p @ np.linalg.inv(schur_sqrt)
    assert np.linalg.norm(G.conj().T@G-p) < 5e-10
    assert np.linalg.norm(T-G@schur_sqrt@c@schur_sqrt@G.conj().T) < 5e-10
    neg = np.sum(np.linalg.eigvalsh(F) < -1e-8)
    assert neg == np.sum((vals > 1e-8) & (vals < 1-1e-8))
    if root:
        values, vectors = np.linalg.eigh(free-B)
        u = vectors[:, np.argmin(abs(values))]
        assert np.linalg.norm((free-B)@u) < 1e-10
        v = S@u
        assert np.linalg.norm(F@v) < 1e-10
        imag = 1e-5
        F2 = check(momenta, B+1j*imag*I, eta, mass)
        slope = np.vdot(v, F2@v).imag/imag
        assert abs(slope+1) < 2e-6
    return neg


if __name__ == '__main__':
    rng = np.random.default_rng(1556)
    checks = 0
    for offset in (0., 1e-7, .5):
        waves = np.array([[0., offset, 0.], [1., offset, 0.],
                          [-2., 0., 1.], [3., 1., -2.]])
        n = len(waves)*6
        for _ in range(6):
            X = rng.normal(size=(n,n)) + 1j*rng.normal(size=(n,n))
            B = np.eye(n) + X.conj().T@X/(2*n)
            sl = np.linalg.inv(np.asarray(sqrtm(B), dtype=complex))
            W = block_diag(*(maxwell(xi) for xi in waves))
            root_scale = np.linalg.eigvalsh(sl@W@sl)[-1]
            ranks = []
            for angle in np.linspace(0, np.pi/2, 7):
                eta = .2*np.cos(angle) if angle < np.pi/2 else 0.
                mass = .2*np.sin(angle)
                ranks.append(check(waves,B,eta,mass))
                check(waves,root_scale*B,eta,mass,root=True)
                checks += 1
            assert len(set(ranks)) == 1
    print(f'{checks} gap, root and non-real tests, including the zero Fourier vector')

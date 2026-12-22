#!/usr/bin/env python3
"""Finite checks for science/parity-work.md. Run with Python 3.10+ and NumPy.

Sites are numbered from zero, most significant bit first. For a strip of n
spins, A = 2**n rho - I and tau(B) = Tr(B)/2**n. The tests use fixed seeds.
"""
from functools import reduce
from itertools import product

import numpy as np

I = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])
PAULIS = (I, X, Y, Z)
TOL = 1e-10


def inner(A, B):
    """Real part of the normalized Hilbert-Schmidt inner product."""
    return np.einsum("ij,ij->", A.conj(), B).real / len(A)


def close(A, B):
    np.testing.assert_allclose(A, B, rtol=0, atol=TOL)


def unitary(rng, d):
    q, r = np.linalg.qr(rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)))
    phase = np.diag(r)
    return q * (phase / np.abs(phase))


def conjugate(A, U, i):
    """Conjugate by U on contiguous spins starting at i."""
    left, size = 1 << i, len(U)
    right = len(A) // (left * size)
    block = A.reshape((left, size, right) * 2)
    block = np.einsum("aj,ijklbm->iaklbm", U, block)
    block = np.einsum("cb,iaklbm->iaklcm", U.conj(), block)
    return block.reshape(A.shape)


def replace(A, sites, p):
    """Independent replacement at each listed spin via the Pauli twirl."""
    for i in sites:
        twirl = sum(conjugate(A, U, i) for U in PAULIS) / 4
        A = (1 - p) * A + p * twirl
    return A


def test_gate_work():
    """Gather four sites, idle, then flip the surviving spin. Gap = 1."""
    cn = np.eye(4)[[0, 1, 3, 2]]       # left control
    reverse = np.eye(4)[[0, 3, 2, 1]]  # right control
    layers = [[(0, cn), (2, reverse)], [(1, reverse)], [], [(1, X)]]
    H = np.diag([word.bit_count() for word in range(16)])
    M = 4 * np.eye(16) - 2 * H
    parity = reduce(np.kron, [Z] * 4)
    root = reduce(np.kron, [I, Z, I, I])

    for p in (0, 0.02, 0.25, 1):
        q = 1 - p
        rho = (np.eye(16) + parity) / 16
        work, heat, mids = [], [], []
        for t, gates in enumerate(layers):
            before = rho
            for i, U in gates:
                rho = conjugate(rho, U, i)
            work.append(np.trace(H @ (before - rho)).real)
            mids.append(np.trace(M @ rho).real)
            after = replace(rho, range(4), p)
            heat.append(np.trace(H @ (after - rho)).real)
            rho = after
            if t == 1:
                close(16 * rho - np.eye(16), q**3 * root)
            end = np.trace(M @ rho).real
            close(end, q * mids[-1])
            close(2 * sum(work), end + p * sum(mids))
            close(2 * sum(heat), p * sum(mids))
        close(work, [0, q**2 / 2, 0, -q**4])
    print("Gate work and heat on four spins passed at four noise strengths.")


def interaction_picture(layers, start, n, cores, p):
    """Restrict to a strip, average its core noise, undo the fixed gates."""
    A = reduce(np.kron, [Z] * n).astype(complex)
    circuit = []
    for layer in layers:
        for site, U in layer:
            width = len(U).bit_length() - 1
            if start <= site and site + width <= start + n:
                A = conjugate(A, U, site - start)
                circuit.append((site - start, U))
        A = replace(A, (i - start for i in cores if start <= i < start + n), p)
    for i, U in reversed(circuit):
        A = conjugate(A, U.conj().T, i)
    return A


def test_strips():
    """Two four-spin strips. The only cut lies between sites 3 and 4."""
    rng = np.random.default_rng(5621)
    p = 0.31
    # The physical ends have no neighboring strip. Sites 1 and 6 are each
    # two steps from their own side of the cut, safe for two layers.
    cores = (1, 6)
    for starts in ((0, 1), (1, 0), (1, 1)):
        layers = []
        for offset in starts:
            layer = [(i, unitary(rng, 4)) for i in range(offset, 7, 2)]
            # Condition on a fixed realization of all non-core Paulis.
            layer += [(i, PAULIS[rng.integers(4)]) for i in range(8) if i not in cores]
            layers.append(layer)

        def residual(sites):
            full = interaction_picture(layers, 0, 8, sites, p)
            left = interaction_picture(layers, 0, 4, sites, p)
            right = interaction_picture(layers, 4, 4, sites, p)
            diff = full - np.kron(left, right)
            return np.sqrt(inner(diff, diff))

        assert residual(cores) < TOL
        # Negative control. Averaging an extra error at the cut lets its
        # backward cone meet a cross-strip gate in these fixtures.
        assert residual(cores + (3,)) > 1e-4
    print("Conditioned strip factorization passed for three circuits and three controls.")


def test_moments():
    """Check regularization, smoothing and the cap on a proper subset of sites."""
    rng = np.random.default_rng(1917)
    tests = 0
    for n in (2, 3, 4):
        d = 1 << n
        labels = np.array(list(product(range(4), repeat=n)))
        basis = np.array([reduce(np.kron, [PAULIS[j] for j in lab]) for lab in labels])
        # The last spin is outside the core. L is diagonal with eigenvalues w.
        w = np.count_nonzero(labels[:, :-1], axis=1)
        singles = basis[(w == 1) & (labels[:, -1] == 0)]

        def gamma(F):
            # Gamma(F) = 1/2 sum_i E_U (F - U F U*)^2. Identity terms vanish.
            diff = F - singles @ F @ singles
            return (diff @ diff).sum(axis=0) / 8

        def apply(F, multiplier):
            coeff = np.einsum("kij,ij->k", basis.conj(), F) / d
            return np.einsum("k,kij->ij", multiplier * coeff, basis)

        for j in range(24):
            V = unitary(rng, d)
            # Include involutions, nearly saturated spectra and mixed spectra.
            scale = (0, 1e-9, 0.02, 1)[j % 4]
            ev = np.tile([-1., 1.], d // 2) * (1 - scale * rng.random(d))
            A = (V * ev) @ V.conj().T
            LA = apply(A, w)
            D2 = inner(A, LA)
            close(D2, np.trace(gamma(A)).real / d)
            deficit = 1 - np.mean(ev**2)

            for K, eta in ((1, 0.5), (2, 0.2), (10, 0.1)):
                h = eta / K
                decay = np.exp(-h * w)
                P = apply(A, decay)
                # Matrix reverse Poincare inequality before taking a norm.
                variance = apply(A @ A, decay) - P @ P
                assert np.linalg.eigvalsh(variance - 2 * h * gamma(P))[0] >= -TOL
                mult = np.ones_like(w, dtype=float)
                hw = h * w[w > 0]
                mult[w > 0] = -np.expm1(-hw) / hw
                G = apply(A, mult)  # average of exp(-u L) A for 0 <= u <= h
                gamma_G = gamma(G)
                assert np.linalg.eigvalsh(gamma_G)[-1] <= 2 / h + TOL
                LG = apply(G, w)
                main = 2 * inner(A, LG) - inner(G, LG)
                capped = inner(A, apply(A, np.minimum(w, K)))
                assert main >= (1 - eta / 2) * capped - TOL

                for r in (2, 4, 6, 12):
                    a = 1 - eta / (2 * r)
                    bad = np.abs(ev) < a
                    Pi = (V * bad) @ V.conj().T
                    Dr = inner(np.linalg.matrix_power(A, r - 1), LA)
                    # Evaluate the exceptional rows and columns directly in
                    # the eigenbasis of A, before using the deficit estimate.
                    comm = V.conj().T @ (G @ singles - singles @ G) @ V
                    exc = np.sum(np.abs(comm[:, bad[:, None] | bad])**2) / (8 * d)
                    row_bound = 2 * inner(Pi, gamma_G)
                    penalty = 4 * K * deficit / (eta**2 * (1 - a**2))
                    assert exc <= row_bound + TOL
                    assert row_bound / eta <= penalty + TOL
                    assert Dr + eta * D2 >= main - exc / eta - TOL
                    assert Dr + eta * D2 >= (1 - eta / 2) * capped - penalty - TOL
                    tests += 1
    print(f"Regularized moment and smoothing checks passed for {tests} cases.")


if __name__ == "__main__":
    test_gate_work()
    test_strips()
    test_moments()

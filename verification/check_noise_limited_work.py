#!/usr/bin/env python3
"""Finite consistency checks for the interleaved-depolarization work model.

Requires only NumPy. All randomness uses a fixed seed. These are regression
checks, not substitutes for the analytic scaling proof.
"""
from itertools import product
from math import exp, log, sqrt

import numpy as np

I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.diag([1, -1]).astype(complex)
H = np.array([[1, 1], [1, -1]], dtype=complex) / sqrt(2)
S = np.diag([1, 1j]).astype(complex)
CN = np.array([[1, 0, 0, 0], [0, 1, 0, 0],
               [0, 0, 0, 1], [0, 0, 1, 0]], dtype=complex)
SWAP = np.array([[1, 0, 0, 0], [0, 0, 1, 0],
                 [0, 1, 0, 0], [0, 0, 0, 1]], dtype=complex)
V = ((1 + 1j) * I2 + (1 - 1j) * X) / 2
INFLUENCE_BOUND = 8 * (2 * log(2) + 1)
TOL = 2e-10


def close(a, b, atol=TOL):
    np.testing.assert_allclose(a, b, rtol=0, atol=atol)


def bitwords(n):
    return np.arange(1 << n, dtype=np.int64)


def sign(n, wire):
    return 1 - 2 * ((bitwords(n) >> (n - 1 - wire)) & 1)


def magnetization(n):
    return sum(sign(n, wire) for wire in range(n)).astype(float)


def extract(words, n, wires):
    code = np.zeros_like(words)
    for w in wires:
        code = 2 * code + ((words >> (n - 1 - w)) & 1)
    return code


def replace(words, n, wires, code):
    updated = words.copy()
    for j, w in enumerate(wires):
        mask = 1 << (n - 1 - w)
        updated = (updated & ~mask) | (((code >> (len(wires) - 1 - j)) & 1) * mask)
    return updated


def embed(local, wires, n):
    """Embed a gate with ordered wire tuple, including reversed pair order."""
    words = bitwords(n)
    old = extract(words, n, wires)
    result = np.zeros((1 << n, 1 << n), dtype=complex)
    for a in range(1 << len(wires)):
        out = replace(words, n, wires, np.full_like(words, a))
        result[out, words] += local[a, old]
    return result


def layer_matrix(gates, n):
    """One admissible disjoint, one-/nearest-neighbor two-spin gate layer."""
    occupied = set()
    unitary = np.eye(1 << n, dtype=complex)
    for local, wires in gates:
        assert len(wires) in (1, 2)
        assert len(wires) == 1 or abs(wires[0] - wires[1]) == 1
        assert not occupied.intersection(wires)
        occupied.update(wires)
        unitary = embed(local, wires, n) @ unitary
    return unitary


def depolarize_density(rho, p, n, paulis):
    """Apply the independent on-every-site Bloch multiplier 1-p.

    On one spin this is (1-3p/4)rho+(p/4)(XrhoX+YrhoY+ZrhoZ).
    """
    for local_paulis in paulis:
        rho = (1 - 3*p/4)*rho + (p/4)*sum(
            q @ rho @ q.conj().T for q in local_paulis
        )
    return rho


def noisy_gate_work(layers, n, p, seed=0, check_clifford=False):
    """Delta=1. Calculate gate work separately from noise heat."""
    paulis = [[embed(q, (i,), n) for q in (X, Y, Z)] for i in range(n)]
    energy = np.diag((n - magnetization(n))/2).astype(complex)
    rho = np.diag((1 + sign(n, seed)) / (1 << n)).astype(complex)
    initial_energy = float(np.trace(energy @ rho).real)
    previous = 1.0
    mids, endpoints = [], []
    work = 0.0
    heat = 0.0  # Positive denotes energy entering the spins from the noise.
    for step, gates in enumerate(layers, 1):
        u = layer_matrix(gates, n)
        close(u.conj().T @ u, np.eye(1 << n))
        old_energy = float(np.trace(energy @ rho).real)
        after_gate = u @ rho @ u.conj().T
        gate_energy = float(np.trace(energy @ after_gate).real)
        mid = n - 2*gate_energy
        work += old_energy - gate_energy
        close(old_energy - gate_energy, (mid - previous)/2)
        rho = depolarize_density(after_gate, p, n, paulis)
        end_energy = float(np.trace(energy @ rho).real)
        heat += end_energy - gate_energy
        end = n - 2*end_energy
        close(end, (1-p)*mid)
        close(np.trace(rho), 1)
        close(rho, rho.conj().T)
        assert np.linalg.eigvalsh(rho).min() >= -TOL
        a = (1 << n)*rho - np.eye(1 << n)
        assert np.linalg.norm(a, 'fro') / sqrt(1 << n) <= (1-p)**step + TOL
        close(np.trace(energy @ rho).real, initial_energy - work + heat)
        # Causal volume for a chain. The looser 2s+1 bound remains valid at a boundary.
        assert abs(end) <= sqrt(min(n, 2*step+1))*(1-p)**step + TOL
        if check_clifford:
            assert mid <= (1-p)**(step-1) + TOL
            assert work <= TOL
        mids.append(mid)
        endpoints.append(end)
        previous = end
    # Denominator-free gate/heat split, valid also at p=1.
    close(work, (previous - 1 + p*sum(mids))/2)
    if p < 1:
        close(work, (previous - 1 + p/(1-p)*sum(endpoints))/2)
    close(heat, p*sum(mids)/2)
    return work, previous


def haar(rng, dim):
    a = rng.normal(size=(dim, dim)) + 1j*rng.normal(size=(dim, dim))
    q, r = np.linalg.qr(a)
    phase = np.diag(r)
    return q * np.where(np.abs(phase) > 0, phase/np.abs(phase), 1)


def sample_layers(rng, n, depth, clifford=False):
    result = []
    for t in range(depth):
        gates = []
        used = set()
        for i in range(t % 2, n-1, 2):
            if rng.random() < .75:
                if clifford:
                    local = [CN, SWAP, np.kron(H, S), np.kron(X, H)][rng.integers(4)]
                else:
                    local = haar(rng, 4)
                gates.append((local, (i, i+1)))
                used.update((i, i+1))
        for i in range(n):
            if i not in used and rng.random() < .7:
                local = [H, S, X, Z][rng.integers(4)] if clifford else haar(rng, 2)
                gates.append((local, (i,)))
        result.append(gates)
    return result


def test_density_and_clifford():
    rng = np.random.default_rng(170171)
    count = 0
    for p in (0, .01, .2, .7, 1):
        for clifford, repetitions in ((False, 5), (True, 15)):
            for _ in range(repetitions):
                layers = sample_layers(rng, 4, 5, clifford)
                noisy_gate_work(layers, 4, p, seed=2, check_clifford=clifford)
                count += 1
    print(f"Gate/heat/noise identity, HS and causal bounds: {count} circuits passed; "
          "75 Clifford circuits gave no positive cumulative work.")


def control(unitary):
    a = np.eye(4, dtype=complex)
    a[2:, 2:] = unitary
    return a


def route_two_gate(local, a, b):
    """Implement an ordered two-spin gate on three-spin line without helpers."""
    if abs(a-b) == 1:
        return [(local, (a, b))]
    middle = (a+b)//2
    return [(SWAP, (a, middle)), (local, (middle, b)), (SWAP, (a, middle))]


def toffoli(a, b, c):
    gates = []
    for local, x, y in (
        (control(V), b, c), (CN, a, b), (control(V.conj().T), b, c),
        (CN, a, b), (control(V), a, c)
    ):
        gates += route_two_gate(local, x, y)
    return gates


def adjacent_word_exchange(a, b):
    diff = a ^ b
    assert diff and diff & (diff-1) == 0
    target = 2 - (diff.bit_length()-1)
    controls = [i for i in range(3) if i != target]
    negative = [i for i in controls if not ((a >> (2-i)) & 1)]
    toggles = [(X, (i,)) for i in negative]
    return toggles + toffoli(*controls, target) + toggles[::-1]


def test_compiled_three_spin_example():
    # Swap 011 with 100 by adjacent-word transpositions along 011,111,101,100.
    path = [3, 7, 5, 4]
    edges = list(zip(path, path[1:]))
    gates = []
    for a, b in edges + edges[-2::-1]:
        gates += adjacent_word_exchange(a, b)
    layers = [[g] for g in gates]  # every primitive is a noisy, local layer
    total = np.eye(8, dtype=complex)
    for layer in layers:
        total = layer_matrix(layer, 3) @ total
    perm = np.arange(8)
    perm[3], perm[4] = 4, 3
    close(total, np.eye(8, dtype=complex)[:, perm])
    zero_noise, final = noisy_gate_work(layers, 3, 0)
    close(zero_noise, .25)
    close(final, 1.5)
    noisy_work, _ = noisy_gate_work(layers, 3, 1e-4)
    assert noisy_work > 0
    print(f"Native three-spin example: {len(layers)} charged layers, no helpers; "
          f"W/Delta={zero_noise:.9f} at p=0 and {noisy_work:.9f} at p=0.0001.")


def noise_on_bits(values, p):
    """Classical action of D_p on a diagonal function/probability vector."""
    n = len(values).bit_length()-1
    assert 1 << n == len(values)
    v = values.copy()
    words = bitwords(n)
    for j in range(n):
        v = (1-p/2)*v + (p/2)*v[words ^ (1 << j)]
    return v


def conditional(values, n, wires):
    idx = extract(bitwords(n), n, wires)
    return np.bincount(idx, weights=values, minlength=1 << len(wires)) / (1 << (n-len(wires)))


def sort_table(f, g, cap):
    score = ((f[:, None] + g[None, :])/sqrt(2)).reshape(-1)
    order = np.argsort(-score, kind="stable")
    perm = np.empty_like(order)
    perm[order] = np.arange(len(order))
    q = min(cap, len(score).bit_length()-1)
    return perm, order, score[order].reshape(1 << q, -1).mean(axis=1)


def make_rank_tree(n, cap):
    """Binary-tree hierarchy of *ideal* rank-permutation stages.

    Wires not retained are never used again. cap is a finite-test cutoff, not
    the height-dependent code size used by the analytic construction.
    """
    assert n & (n-1) == 0
    blocks = [((i,), np.array([1., -1.])) for i in range(n)]
    levels = []
    while len(blocks) > 1:
        operations = []
        next_blocks = []
        full_perm = bitwords(n)
        for (a, f), (b, g) in zip(blocks[::2], blocks[1::2]):
            perm, order, merged = sort_table(f, g, cap)
            wires = a+b
            code = extract(bitwords(n), n, wires)
            full_perm = replace(full_perm, n, wires, perm[code])
            active = wires[:len(merged).bit_length()-1]
            operations.append((a, b, active, order, merged))
            next_blocks.append((active, merged))
        assert np.array_equal(np.sort(full_perm), bitwords(n))
        levels.append((full_perm, operations))
        blocks = next_blocks
    return levels, blocks[0]


def forward_values(values, perm):
    output = np.empty_like(values)
    output[perm] = values
    return output


def fwht(f):
    """Normalized Walsh coefficients in integer (binary mask) order."""
    a = f.copy().astype(float)
    h = 1
    while h < len(a):
        pair = a.reshape(-1, 2*h)
        x, y = pair[:, :h].copy(), pair[:, h:].copy()
        pair[:, :h], pair[:, h:] = x+y, x-y
        h *= 2
    return a/len(a)


def influence_checks(f):
    K = len(f)
    q = K.bit_length()-1
    close(f.mean(), 0)
    assert np.all(np.diff(f) <= TOL) or np.all(np.diff(f) >= -TOL)
    influence = 0.
    for j in range(1, q+1):
        xor = bitwords(q) ^ (1 << (q-j))
        R = sqrt(2*j*log(2))
        g = np.clip(f, -R, R)
        assert np.mean(np.abs(g - g[xor])) <= 4*R*2.**(-j)+TOL
        assert np.mean((f-g)**2) <= 4*exp(-R*R/2)+TOL
        bit_diff2 = np.mean((f-f[xor])**2)
        assert bit_diff2 <= 32*(j*log(2)+1)*2.**(-j)+TOL
        influence += bit_diff2/4
    assert influence <= INFLUENCE_BOUND + TOL
    coeffs = fwht(f)
    weights = np.array([j.bit_count() for j in range(K)])
    close(np.mean(f**2), np.sum(coeffs**2))
    close(influence, np.dot(weights, coeffs**2))
    return influence


def test_influence():
    cases = 0
    max_influence = 0
    for n in range(1, 13):
        values = np.sort(magnetization(n)/sqrt(n))[::-1]
        for q in range(1, n+1):
            f = values.reshape(1 << q, -1).mean(axis=1)
            infl = influence_checks(f)
            max_influence = max(max_influence, infl)
            for p, steps in ((0, 4), (.002, 20), (.03, 7), (.25, 5), (1, 1)):
                f_noisy = f.copy()
                for _ in range(steps):
                    f_noisy = noise_on_bits(f_noisy, p)
                coeffs = fwht(f)
                weights = np.array([j.bit_count() for j in range(len(f))])
                close(fwht(f_noisy), coeffs*(1-p)**(steps*weights))
                err = np.mean((f_noisy-f)**2)
                assert err <= p*steps*infl + TOL
                cases += 1
    print(f"Walsh/clip/influence and repeated-noise inequalities: {cases} cases passed "
          f"(largest sampled influence {max_influence:.6f}; uniform bound {INFLUENCE_BOUND:.6f}).")


def check_rank_tree(n, cap, p):
    layers, (root, f_root) = make_rank_tree(n, cap)
    # The physical process starts at the pure root top bit and applies the
    # inverse sorter in reverse level order, with noise AFTER each stage.
    prob = (1 + sign(n, root[0])) / (1 << n)
    magnet = magnetization(n)
    work, heat = 0., 0.
    mids = []
    L = 1.
    for perm, _ in reversed(layers):
        prob = prob[perm]    # inverse permutation on probabilities
        mid = float(prob @ magnet)
        work += (mid - L)/2
        prob = noise_on_bits(prob, p)
        L = float(prob @ magnet)
        heat += (mid - L)/2
        mids.append(mid)
        close(L, (1-p)*mid)
        close(prob.sum(), 1)
    close(work, (L - 1 + p*sum(mids))/2)
    close(heat, p*sum(mids)/2)

    # Independent full-vector adjoint calculation: noise BEFORE forward sorter.
    # Compare against exact partial-trace recursion retaining only rank codes.
    ideal = magnet/sqrt(n)
    actual = ideal.copy()
    tables_ideal = {(i,): np.array([1., -1.]) for i in range(n)}
    tables_actual = {i: f.copy() for i, f in tables_ideal.items()}
    for h, (perm, operations) in enumerate(layers, 1):
        ideal = forward_values(ideal, perm)
        actual = forward_values(noise_on_bits(actual, p), perm)
        next_actual, next_ideal = {}, {}
        for a, b, active, order, merged in operations:
            f, g = tables_ideal[a], tables_ideal[b]
            fn, gn = tables_actual[a], tables_actual[b]
            # Noise acts on idle spins too; after conditional tracing, it is
            # exactly the product noise on the remaining code variables.
            fn_noisy, gn_noisy = noise_on_bits(fn, p), noise_on_bits(gn, p)
            merged_actual = ((fn_noisy[:, None] + gn_noisy[None, :])/sqrt(2)).reshape(-1)
            merged_actual = merged_actual[order].reshape(len(merged), -1).mean(axis=1)
            # Full normalized magnetization has block-size factor sqrt(s/n).
            factor = sqrt(2**h/n)
            close(conditional(ideal, n, active), factor*merged)
            close(conditional(actual, n, active), factor*merged_actual)
            close(merged.mean(), 0)
            close(merged_actual.mean(), 0)
            infl = influence_checks(merged)
            assert infl >= 0
            # Orthogonality of centered errors before merging.
            ef, eg = fn-f, gn-g
            weighted = (ef[:, None] + eg[None, :])/sqrt(2)
            close(np.mean(weighted**2), (np.mean(ef**2)+np.mean(eg**2))/2)
            next_actual[active], next_ideal[active] = merged_actual, merged
        tables_actual, tables_ideal = next_actual, next_ideal
    close(f_root, tables_ideal[root])
    close(np.mean(actual * sign(n, root[0]))*sqrt(n), L)
    error = np.mean((tables_actual[root]-f_root)**2)
    if p == 0:
        close(error, 0)
        root_top = np.where(np.arange(len(f_root)) < len(f_root)//2, 1, -1)
        close(L/sqrt(n), np.mean(f_root*root_top))
        close(L/sqrt(n), np.mean(np.abs(f_root)))
        # The inherited conditional-mean approximation relation.
        mse = np.mean((ideal - f_root[extract(bitwords(n), n, root)])**2)
        close(mse, 1-np.mean(f_root**2))
        assert L/sqrt(n) + sqrt(max(mse, 0)) >= np.mean(np.abs(magnet/sqrt(n))) - TOL
    return work, L


def test_rank_tree():
    cases = 0
    for n, cap, p in product((2, 4, 8), (1, 2, 4), (0, .02, .3, 1)):
        check_rank_tree(n, cap, p)
        cases += 1
    for n, cap, p in product((16,), (2, 4), (0, .005)):
        check_rank_tree(n, cap, p)
        cases += 1
    # Without compilation/routing, this is only a diagnostic of the rank
    # recursion and adjoint order, not a native clock or depth claim.
    w, L = check_rank_tree(8, 4, .02)
    print(f"Full ideal inverse-rank-sort simulation versus exact reduced adjoint: "
          f"{cases} cases passed; example n=8, cap=4, p=.02 gives W/Delta={w:.6f}, L={L:.6f}.")


if __name__ == "__main__":
    test_density_and_clifford()
    test_compiled_three_spin_example()
    test_influence()
    test_rank_tree()
    print("All finite checks passed.")

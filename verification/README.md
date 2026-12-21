# Finite verification

The deterministic check program below supplements the analytic proofs with
small-system regression tests. It requires Python 3.10 or later and NumPy.

```bash
python -m pip install numpy
python verification/check_noise_limited_work.py
```

All reported work is in units of the spin gap. The checking code starts
with the model's one pure ground-state spin and maximally mixed remaining
spins. It does not introduce an initialized helper, a measurement, or a
reset.

## What is checked

| Test | Scope and checks |
| --- | --- |
| Density matrices | 100 four-spin, five-layer circuits with a fixed random seed, including 75 sampled Clifford circuits. For each layer checks the Pauli-channel depolarization convention, trace and positivity, normalized Hilbert–Schmidt contraction, the causal-volume polarization bound, and separate gate work/noise heat accounting. Includes the noiseless and completely depolarizing endpoints. |
| Compiled native example | A three-spin mean-work protocol swapping basis words `011` and `100`, compiled into 45 local one- or two-spin gate layers (including SWAP routing). Every layer is followed by product depolarization on all three sites. Direct matrix multiplication verifies the exact noiseless basis permutation. |
| Influence | 390 repeated-noise tests on 78 monotone rank tables: all sorted unit-variance Rademacher sums on 1–12 bits, with optional leading-rank-bin compression. Checks clipping estimates, the bit-flip influence bound, Walsh Parseval and noise multipliers, and the repeated-noise perturbation inequality. |
| Rank recursion | 40 binary hierarchical rank-sort fixtures on 2, 4, 8, and 16 spins, with small finite code cutoffs. Independently evolve the noisy inverse permutation on full probability vectors and the observable in the exact forward adjoint order; check partial-trace conditional means against the reduced rank-code recursion, error orthogonality, the noiseless root correlation, and the net gate-work identity. |

The sampled Clifford circuits never give positive cumulative work, as
required by the exact Clifford obstruction. The compiled three-spin
example gives positive work even with a small nonzero noise parameter.

## Reference output

```text
Gate/heat/noise identity, HS and causal bounds: 100 circuits passed; 75 Clifford circuits gave no positive cumulative work.
Native three-spin example: 45 charged layers, no helpers; W/Delta=0.250000000 at p=0 and 0.246525253 at p=0.0001.
Walsh/clip/influence and repeated-noise inequalities: 390 cases passed (largest sampled influence 1.175000; uniform bound 19.090355).
Full ideal inverse-rank-sort simulation versus exact reduced adjoint: 40 cases passed; example n=8, cap=4, p=.02 gives W/Delta=0.587868, L=2.055363.
All finite checks passed.
```

## What these tests do not establish

The rank-recursion fixtures treat each logical rank permutation as an
**idealized stage**, not as one admissible native gate layer. They verify
the operator bookkeeping and the noise-before-permutation adjoint order,
not the native circuit depth or a quantitative clock-rate advantage.
The three-spin matrix example is the separate fully compiled local
fixture that charges every primitive layer.

These finite checks neither prove the arbitrary-circuit upper bound nor
the large-system asymptotic lower bound. The general arguments, including
the geometry-dependent routing cost and the uniform influence bound, are
given in the scientific account.

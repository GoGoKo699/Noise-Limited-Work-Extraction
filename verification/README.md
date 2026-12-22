# Finite verification

Run the two fixed-seed programs from the repository root with Python 3.10
or later and NumPy. Keep Python assertions enabled.

```bash
python -m pip install numpy
python verification/check_noise_limited_work.py
python verification/check_parity_work.py
```

All reported work is in units of the spin gap. The two programs use
different initial conditions. Both charge the gates separately from
energy exchanged with the bath.

## One localized pure spin

`check_noise_limited_work.py` starts its circuit tests with one ground-state
spin and all remaining spins maximally mixed.

| Test | Scope and checks |
| --- | --- |
| Density matrices | 100 four-spin, five-layer circuits with a fixed random seed, including 75 sampled Clifford circuits. For each layer checks the Pauli-channel depolarization convention, trace and positivity, normalized Hilbert–Schmidt contraction, the causal-volume polarization bound, and separate gate work/noise heat accounting. Includes the noiseless and completely depolarizing endpoints. |
| Compiled native example | A three-spin mean-work protocol swapping basis words `011` and `100`, compiled into 45 local one- or two-spin gate layers (including SWAP routing). Every layer is followed by product depolarization on all three sites. Direct matrix multiplication verifies the exact noiseless basis permutation. |
| Influence | 390 repeated-noise tests on 78 monotone rank tables: all sorted unit-variance Rademacher sums on 1–12 bits, with optional leading-rank-bin compression. Checks clipping estimates, the bit-flip influence bound, Walsh Parseval and noise multipliers, and the repeated-noise perturbation inequality. |
| Rank recursion | 40 binary hierarchical rank-sort fixtures on 2, 4, 8, and 16 spins, with small finite code cutoffs. Independently evolve the noisy inverse permutation on full probability vectors and the observable in the exact forward adjoint order; check partial-trace conditional means against the reduced rank-code recursion, error orthogonality, the noiseless root correlation, and the net gate-work identity. |

The sampled Clifford circuits never give positive cumulative work, as
required by the exact Clifford obstruction. The compiled three-spin
example gives positive work even with a small nonzero noise parameter.

### Reference output

```text
Gate/heat/noise identity, HS and causal bounds: 100 circuits passed; 75 Clifford circuits gave no positive cumulative work.
Native three-spin example: 45 charged layers, no helpers; W/Delta=0.250000000 at p=0 and 0.246525253 at p=0.0001.
Walsh/clip/influence and repeated-noise inequalities: 390 cases passed (largest sampled influence 1.175000; uniform bound 19.090355).
Full ideal inverse-rank-sort simulation versus exact reduced adjoint: 40 cases passed; example n=8, cap=4, p=.02 gives W/Delta=0.587868, L=2.055363.
All finite checks passed.
```

## A global parity on a line

[`check_parity_work.py`](check_parity_work.py) tests steps of the
[parity-work proof](../science/parity-work.md). It took about two seconds
in a sample run with Python 3.12 and NumPy 2.3. Numerical comparisons use
absolute tolerance `1e-10`.

| Test | Scope and checks |
| --- | --- |
| Gate work and heat | Two layers of adjacent CNOTs gather four-spin parity. With single-site survival factor q, the last merge earns q²/2 and leaves polarization q³ after noise. An idle layer earns zero, then a flip costs q⁴. The program computes energies from density matrices and checks the heat correction after every layer at four noise strengths, including both endpoints. |
| Strip factorization | Three two-layer circuits on eight spins cross the cut between two four-spin strips. Fix the non-core Pauli errors, average the core noise and undo the fixed gates. Compare the full deviation with the tensor product of two isolated deviations in normalized Hilbert–Schmidt norm. As a control, averaging an additional error at the cut gives a residual above `1e-4` in each fixture. |
| Capped moment estimate | On two, three and four spins, test 72 Hermitian contractions with spectra ranging from exact involutions to mixed magnitudes. The core excludes the last spin. For three cap and regularization choices and moment orders 2, 4, 6 and 12, check the matrix reverse Poincaré estimate, time-averaged smoothing, the capped multiplier, the exceptional commutator mass and the final loss inequality. |

### Reference output

```text
Gate work and heat on four spins passed at four noise strengths.
Conditioned strip factorization passed for three circuits and three controls.
Regularized moment and smoothing checks passed for 864 cases.
```

## What these tests do not establish

The rank-recursion fixtures treat each logical rank permutation as an
**idealized stage**, not as one admissible native gate layer. They verify
the operator bookkeeping and the noise-before-permutation adjoint order,
not the native circuit depth or a quantitative clock-rate advantage.
The three-spin matrix example is the separate fully compiled local
fixture that charges every primitive layer.

The parity fixtures sample specific circuits and matrices. The strip
test conditions on noise only for analysis. No error record is supplied
to the controller. The general bounds and the limiting work ratio rely
on the analytic proofs.

# From Watrous to noise-limited work extraction

The selected educational anchor is **John Watrous, _The Theory of Quantum
Information_**, Cambridge University Press, April 2018. The section numbers
and equation locators here refer to the author's 2018 prepublication manuscript,
available through the [author's chapter page](https://cs.uwaterloo.ca/~watrous/TQI/)
and [front matter](https://cs.uwaterloo.ca/~watrous/TQI/TQI.frontmatter.pdf).
The author makes this manuscript available for personal use; this repository
links to it and does not reproduce it.

The book gives the finite-dimensional state and channel foundations,
tensor-product operator calculus, Pauli operators and unital maps.
The local gate-energy objective, geometric causal cone, rank compressor,
bounded-influence argument and matching noisy construction are
research-specific steps supplied in the project's science account. The
[30-milestone map](MILESTONES.md) connects the pieces in order.

## Focused readings from one source

The following pointers use the author's standard-layout chapter PDFs.

| Project use | Anchor sections | What to take from the reading |
|---|---|---|
| Spin registers and density operators, M01–M02 | [Sections 1.1.1–1.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf); [Sections 2.1.2–2.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | Tensor products, normalization, density operators and subsystem reductions. |
| Gate and noise maps, M03–M05 | [Sections 2.2.1–2.2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | Trace-preserving and completely positive maps, unitary channels and replacement. Equations (2.152)–(2.153) define the fully depolarizing replacement. |
| Pauli basis and coefficients, M06–M08 | [Section 1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf); [Section 4.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.4.pdf) | Frobenius norm, unitary invariance and the discrete Weyl operators; Example 4.12 identifies their qubit Pauli representatives up to phases. |
| Adjoint maps, tensor locality, discarded labels, M09–M11 and M25 | [Section 1.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf); [Section 2.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | Map adjoints, product maps and partial trace; ordinary partial trace must be rescaled when used as normalized operator averaging. |
| Unital evolution and the Clifford comparison, M14–M16 | [Section 4.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.4.pdf); [Section 4.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.4.pdf) | Unitary and mixed-unitary maps and operator eigenbases. The Clifford restriction and its work consequence are explained locally. |
| Probability and the Walsh/rank analysis, M17–M24 | [Section 1.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) for probability foundations; [robust sorter](../science/robust-rank-sorter.md) for the new mathematics | Use independent fair bits and conditional averages; no rank-influence theorem is claimed from the anchor. |
| Finite-temperature contrast, M28 | [Section 5.2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf) | Theorem 5.35 gives quantum-relative-entropy monotonicity; the free-energy accounting follows separately in the project. |

These are specific readings, not a prerequisite to finish the entire
textbook. The exact claims and proof hypotheses are in the
[model](../science/model.md), [converse](../science/converse.md) and
[construction](../science/robust-rank-sorter.md).

## Notation translation

| Anchor convention | Project notation | Meaning |
|---|---|---|
| Complex Euclidean spaces and registers | An $`N`$-qubit spin register | One physical spin per lattice site |
| $`\sigma_x,\sigma_y,\sigma_z`$ | $`X,Y,Z`$ | Pauli operators |
| $`\omega=I/d`$ | $`I/2^N`$ | Completely mixed state on the battery |
| $`\Omega(A)=\mathrm{Tr}(A)\omega`$ | $`\mathcal D_p=(1-p)\mathrm{Id}+p\Omega`$ on one spin | Replacement probability $`p`$ |
| $`\lVert A\rVert_2`$ (Frobenius norm) | $`\lVert A\rVert_{2,\tau}`$ with $`\tau(A)=2^{-N}\mathrm{Tr}A`$ | Normalized Hilbert–Schmidt norm on the spin register |
| $`\Phi^*`$ | $`\Phi^\dagger`$ | Adjoint channel as an operator map |

For a Hermitian operator on $`N`$ spins the normalized Frobenius convention is
$`\lVert A\rVert_{2,\tau}=2^{-N/2}\lVert A\rVert_2`$. This convention is
indispensable: each Pauli string has normalized norm one, irrespective of
system size. The matrix-vector representation in Watrous and the operator
notation used here describe the same linear maps.

## 1. Turn the energy task into a polarization task

For a cubic spin lattice with gap $`\Delta`$, the fixed Hamiltonian is

```math
H=\frac{\Delta}{2}\sum_i (I-Z_i).
```

The ground state at one site has $`\langle Z\rangle=1`$; a completely mixed
site has $`\langle Z\rangle=0`$. In the supplied state one spin is ground-state
pure, and the rest are completely mixed. Thus the initial total polarization
is one and the mean energy is $`\Delta(N-1)/2`$.

Noiseless unitaries preserve the eigenvalue list of the density operator
but may redistribute its eigenvectors between energy levels. The
single-spin purity is not newly generated by the circuit; it can instead
be distributed through a nontrivial reallocation of the existing
eigenvalues.

A small example uses three spins. The supplied state has four eigenvalues
equal to $`1/4`$ and four zeros, with mean energy $`\Delta`$. A global
computational-basis permutation may place those four nonzero eigenvalues
on the ground configuration (energy zero) and the three
single-excitation configurations (energy $`\Delta`$). The final mean energy
is then $`3\Delta/4`$ and noiseless work is $`\Delta/4`$. This illustrates
redistributing purity, not a free reset. It does not establish a
nearest-neighbor noisy circuit with a given depth.

Under continuous noise the objective is not simply the initial-minus-final
energy. Write $`L_s`$ for polarization after a layer's noise and $`L'_s`$ after
its gates but before noise. Depolarization of every site gives
$`L_s=rL'_s`$, with $`r=1-p`$. For $`r\gt0`$, the exact accounting is

```math
\begin{aligned}
W_t
 &=\frac{\Delta}{2}\sum_{s=1}^t(L'_s-L_{s-1})\\
 &=\frac{\Delta}{2}\left[L_t-1+
       \frac{p}{r}\sum_{s=1}^{t}L_s\right].
\end{aligned}
```

A negative term really is net work supplied to the gates. Changes
caused by the noise are heat in this model, so they are not counted
as gate work. The case $`r=0`$ is treated directly instead of dividing by
zero. This separation is why a final-energy bound by itself cannot prove
the cumulative-work theorem.

## 2. Why the Pauli basis imposes a causal and noise ceiling

On one spin, replacement maps traceless operators to zero, so
$`\mathcal D_p(X)=rX`$, $`\mathcal D_p(Y)=rY`$,
$`\mathcal D_p(Z)=rZ`$, and $`\mathcal D_p(I)=I`$. Independent
depolarization acts on a product Pauli $`P`$ of weight $`w(P)`$ as

```math
\mathcal D_p^{\otimes N}(P)=r^{w(P)}P.
```

Here weight counts nonidentity sites, not the number of excitations. Let
$`A_s=2^N\rho_s-I`$. It is traceless, starts at the seed Pauli and has
normalized norm one at time zero. Gate conjugation is an isometry,
while each noisy layer scales the normalized norm of any traceless
operator by at most $`r`$. After $`s`$ layers the norm is at most $`r^s`$.

Nearest-neighbor gates spread the support of the seed deviation by
at most one lattice step each layer. Noise does not expand that support.
Inside a radius-$`s`$ ball there are at most $`O_D((s+1)^D)`$ sites. Cauchy–Schwarz
in normalized Pauli coordinates now bounds the total polarization by
the square root of the reachable volume times $`r^s`$. This step controls
arbitrary unitary controls, not just diagonal operators. The
[converse](../science/converse.md) inserts the bound into the full
gate-energy identity and takes the three caps from finite volume,
finite time and finite noise lifetime.

A Clifford-only gate sequence simply conjugates Pauli strings to signed
Pauli strings. The deviation stays proportional to a single string
under this noise model; at most one one-site $`Z`$ term can contribute
positively to the sum. It cannot accumulate the many simultaneous
one-body coefficients needed to extract growing work. The converse shows
that even a transient positive cumulative net-work claim is impossible
in this restricted control class.

## 3. Why the construction compresses ranks instead of copying purity

For the construction one uses the computational basis under the
uniform counting measure. In a block of $`s`$ sites, the observable
$`X_s=s^{-1/2}\sum_i Z_i`$ is a centered sum of independent fair signs.
This notation is a classical representation of a diagonal observable;
the physical input is still the one-pure-spin battery. It is not
an assumption that the actual input state is completely mixed.

Suppose a block retains a code label, and assign to each code word the
conditional mean of the block's normalized magnetization. Because the
underlying rank permutations are bijections, the retained rank bits
are uniform under the counting measure. At a parent block the weighted
sum of the child conditional means is sorted in rank order and quantized
into equal-size bins. The low-order rank bits remain on battery wires as
junk; they are never reset. Only the high-order rank bits need more
processing.

The conditional-mean error at each merge is controlled by the
subgaussian tails inherited from the fair-sign sum, and the code width
is chosen so the total loss is small. The high-order root bit then
correlates with the sign of the full normalized magnetization. Inverting
this reversible sorter makes a seed Pauli spread into an observable with
a large sum of one-body $`Z`$ coefficients. The noiseless rank-sorting
ingredient is inherited from
[Non-Clifford-Work-Extraction](https://github.com/GoGoKo699/Non-Clifford-Work-Extraction);
the new noisy resource law needs more than that noiseless construction.

## 4. Why the code remains useful in the presence of noise

A rank-sorted function $`f`$ of $`q`$ uniform bits is monotone in the integer
label. Write its Walsh expansion

```math
f(x)=\sum_{S\subseteq[q]}\widehat f(S)(-1)^{\sum_{j\in S}x_j}.
```

The independent-bit noise operator multiplies the Fourier coefficient
indexed by $`S`$ by $`r^{|S|}`$ after one layer. For a diagonal operator this is
exactly the Pauli noise action. Let

```math
I(f)=\sum_S |S|\widehat f(S)^2
=\frac14\sum_{j=1}^q\mathbb E
   \bigl[(f(x)-f(x\mathbin{\oplus}e_j))^2\bigr].
```

Then after $`R`$ noisy layers,

```math
\lVert\mathcal D_{p}^{R} f-f\rVert_2^2
\le pR I(f).
```

The diagonal notation on the left suppresses the tensor product over
the register. This follows by comparing each squared Walsh multiplier
change with $`pR|S|`$ and summing via Parseval.

The important additional fact proved in the
[robust sorter](../science/robust-rank-sorter.md) is that $`I(f)`$ remains
bounded for the monotone, centered subgaussian conditional-mean tables,
independently of their width $`q`$. In a clipped monotone table of
range $`2B`$, pairing entries across the $`j`$th most significant bit
bounds the average difference by a quantity proportional to $`B2^{-j}`$.
The squared-difference contribution is therefore small for low-order
bits. Removing the clipping uses the subgaussian tail. Choosing clipping
thresholds growing like the square root of $`j`$ yields a summable
influence bound.

This mechanism is stronger than the crude estimate that every active
code bit receives an independent opportunity for noise; that estimate
would unnecessarily multiply the long routing time by the increasing
code width.

## 5. Turning the ideal sorter into a local noisy circuit

Large-scale routing takes a number of nearest-neighbor SWAP layers of
order the side length. Independent equal-strength depolarization
commutes with site permutations, so a routing interval may be analyzed
as a single product-noise step on relabeled wires. The uniform
influence bound controls its action on the ideal retained observable.
Small rank permutations are synthesized from one- and two-spin gates
on the gathered wires. Noise during these actual synthesis layers
is also counted, using an operator-norm hybrid estimate.

For the forward analysis in the Heisenberg picture, taking a normalized
partial trace over irrelevant junk bits is exact at the point at which
later operations no longer couple them to retained bits. There is no
physical trace-out or reinitialization: the junk stays in the battery.
Centering ensures that errors from different child registers combine
in normalized mean square rather than by their absolute sum.

The reverse physical circuit obeys the stipulated ordering of gates
followed by noise. Its adjoint reverses the order, applying depolarization
before each forward gate. The construction's bookkeeping respects that
order; a noiseless black-box rank permutation with one noisy layer
would not be a sufficient implementation proof.

If a cube of side $`\ell`$ is chosen as a sufficiently small constant
fraction of the geometric, layer-budget and noise lengths, the accumulated
error leaves a positive fraction of the ideal normalized root
correlation. A region of $`n=\ell^D`$ spins contributes polarization
of order $`\sqrt n`$. The heat correction in the exact identity is
also bounded, which establishes the lower bound for actual mean gate work.

Combining the attaining circuit with the converse gives, for fixed
dimension $`D`$ and jointly large available length scale,

```math
W_{\max}=\Theta_D\left(
  \Delta\sqrt{\min\{N,T^D,p^{-D}\}}
\right).
```

At zero noise interpret the noise cap as infinite. This is an
order law with dimension-dependent constants, not an exact finite-size
optimum. It does not claim a cost-free physical controller or
deterministic work stored in a separate battery. The
[verification guide](../verification/README.md) distinguishes numerical
checks of the mechanism from its analytic proof; the
[related-work account](../references/RELATED_WORK.md) identifies the
inherited and new ingredients.

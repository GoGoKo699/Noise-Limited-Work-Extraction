# From Watrous to noise-limited work extraction

What changes when the same amount of order is hidden in the parity of a
whole line instead of one spin? Start with John Watrous,
[*Understanding Quantum Information and Computation*](https://jhwatrous.github.io/UQIC.pdf).
The section and page links refer to the author's 498-page written edition
with a July 2025 preface, accessed 22 December 2026.

## Focused readings

| Read in Watrous | Use in the [30 milestones](MILESTONES.md) |
|---|---|
| [Chapter 9](https://jhwatrous.github.io/UQIC.pdf#page=261) and [§9.4](https://jhwatrous.github.io/UQIC.pdf#page=281) | Describe a pure seed in a mixed register. Trace out a site of a parity state and see why its local order vanishes. |
| [§10.1](https://jhwatrous.github.io/UQIC.pdf#page=294) and [§10.2](https://jhwatrous.github.io/UQIC.pdf#page=302) | Follow gates and noise as composed channels. Compare [replacement](https://jhwatrous.github.io/UQIC.pdf#page=302) with its [Pauli mixture](https://jhwatrous.github.io/UQIC.pdf#page=312). |
| [§14.1](https://jhwatrous.github.io/UQIC.pdf#page=407) and [§14.3](https://jhwatrous.github.io/UQIC.pdf#page=428) | Calculate Pauli weights and see how Cliffords move a single string. |
| [§6.3](https://jhwatrous.github.io/UQIC.pdf#page=183) | Implement a full rank as a reversible map and separate the bits used later from those left idle. |
| [Magic states in §16.2](https://jhwatrous.github.io/UQIC.pdf#page=481) | Place T gates in the Clifford comparison. The noisy work problems allow arbitrary local unitaries and supply no extra states. |

The course supplies the channel and circuit language. The [gate-work identity](../science/converse.md),
[noisy rank analysis](../science/robust-rank-sorter.md) and
[parity moment bound](../science/parity-work.md) are developed in the scientific account.

## Notation translation

| Course concept | Here |
|---|---|
| Mixed state of a register | The uniform state is $`I/2^N`$. Write $`A=2^N\rho-I`$ for the deviation. |
| Pauli matrices | $`X,Y,Z`$ are the one-spin factors in an operator basis. |
| Replacement channel | $`\Omega(B)=\mathrm{Tr}(B)I/2`$ on one spin. Apply it with probability $`p`$. |
| Expectation of an observable | For traceless $`M`$, use $`\mathrm{Tr}(M\rho)=\tau(MA)`$ with $`\tau(B)=2^{-N}\mathrm{Tr}(B)`$. |
| Reduced state | On observables we average over unused wires, dividing an ordinary partial trace by their dimension. |

The inner product $`\langle A,B\rangle=\tau(A^\dagger B)`$ gives every Pauli
string norm one. We write $`\Phi^\dagger`$ for the adjoint defined by this
pairing on a fixed register. This allows the same calculation to follow
a state forward or an observable backward.

## 1. Turn the energy task into a polarization task

For a cubic spin lattice with gap $`\Delta`$, the fixed Hamiltonian is

```math
H=\frac{\Delta}{2}\sum_i (I-Z_i).
```

The ground state at one site has $`\langle Z\rangle=1`$. A completely mixed
site has $`\langle Z\rangle=0`$. In the supplied state one spin is ground-state
pure, and the rest are completely mixed. Thus the initial total polarization
is one and the mean energy is $`\Delta(N-1)/2`$.

Noiseless unitaries preserve the eigenvalue list of the density operator
but may redistribute its eigenvectors between energy levels. The
circuit redistributes the original single-spin purity.

A small example uses three spins. The supplied state has four eigenvalues
equal to $`1/4`$ and four zeros, with mean energy $`\Delta`$. A global
computational-basis permutation may place those four nonzero eigenvalues
on the ground configuration (energy zero) and the three
single-excitation configurations (energy $`\Delta`$). The final mean energy
is then $`3\Delta/4`$ and noiseless work is $`\Delta/4`$. The example leaves the cost of
implementing the permutation with noisy local gates open.

Let $`L_s`$ be polarization after layer $`s`$ and its noise, and
$`\widetilde L_s`$ just before that noise. With $`r=1-p`$,
$`L_s=r\widetilde L_s`$. Sum only the energy drops across gates, retaining
negative terms for energy supplied to the spins. This yields

```math
\begin{aligned}
\frac{2W_t}{\Delta}
 &=\sum_{s=1}^t(\widetilde L_s-L_{s-1})\\
 &= L_t-L_0+p\sum_{s=1}^t\widetilde L_s .
\end{aligned}
```

The final term removes the bath contribution from the endpoint energy
change. The identity holds even at complete replacement. The seed starts
at $`L_0=1`$ and the parity input starts at $`L_0=0`$.

## 2. Why the Pauli basis imposes a causal and noise ceiling

On one spin, replacement maps traceless operators to zero, so
$`\mathcal D_p(X)=rX`$, $`\mathcal D_p(Y)=rY`$,
$`\mathcal D_p(Z)=rZ`$, and $`\mathcal D_p(I)=I`$. Independent
depolarization acts on a product Pauli $`P\,`$ of weight $`w(P)`$ as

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
under this noise model. At most one one-site $`Z`$ term can contribute
positively to the sum. It cannot accumulate the many simultaneous
one-body coefficients needed to extract growing work. The converse shows
that even a transient positive cumulative net-work claim is impossible
for the localized seed under Clifford control.

## 3. Why the construction compresses ranks instead of copying purity

For the construction one uses the computational basis under the
uniform counting measure. In a block of $`s`$ sites, the observable
$`X_s=s^{-1/2}\sum_i Z_i`$ is a centered sum of independent fair signs.
This notation is a classical representation of a diagonal observable.
The physical input is still the one-pure-spin battery. It is not
an assumption that the actual input state is completely mixed.

Suppose a block retains a code label, and assign to each code word the
conditional mean of the block's normalized magnetization. Because the
underlying rank permutations are bijections, the retained rank bits
are uniform under the counting measure. At a parent block the weighted
sum of the child conditional means is sorted in rank order and quantized
into equal-size bins. The low-order rank bits remain on battery wires as
retired labels. They are never reset. Only the high-order rank bits need more
processing.

The conditional-mean error at each merge is controlled by the
subgaussian tails inherited from the fair-sign sum, and the code width
is chosen so the total loss is small. The high-order root bit then
correlates with the sign of the full normalized magnetization. Inverting
this reversible sorter makes a seed Pauli spread into an observable with
a large sum of one-body $`Z`$ coefficients. The noiseless rank-sorting
ingredient is inherited from
[Non-Clifford-Work-Extraction](https://github.com/GoGoKo699/Non-Clifford-Work-Extraction).
Applying it to the noisy lattice requires bounding its sensitivity to replacement.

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
code bit receives an independent opportunity for noise. That estimate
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
partial trace over irrelevant retired bits is exact at the point at which
later operations no longer couple them to retained bits. There is no
physical trace-out or reinitialization. Each wire stays in the battery.
Centering ensures that errors from different child registers combine
in normalized mean square rather than by their absolute sum.

The reverse physical circuit obeys the stipulated ordering of gates
followed by noise. Its adjoint reverses the order, applying depolarization
before each forward gate. The construction's bookkeeping respects that
order. Every layer that implements a rank permutation contributes to the error.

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
checks of the mechanism from its analytic proof. The
[related-work account](../references/RELATED_WORK.md) identifies the
inherited and new ingredients.

## 6. Hide the same spectrum in a parity

Take a line of $`n=2^m`$ spins with initial deviation $`Z^{\otimes n}`$.
Both this operator and a single $`Z_a`$ have eigenvalues $`+1,-1`$ in equal
numbers. Yet tracing out even one site kills the parity term.
For two spins a CNOT turns $`Z_1Z_2`$ into a single target $`Z`$. That layer
extracts $`\Delta/2`$ before noise. The subsequent polarization is
$`1-p`$, so the work identity adds the missing $`p`$ in polarization units.

For sixteen spins, pairing and moving marks inward gives the sequence
of post-gate weights $`8,4,4,2,2,2,2,1`$. The seven intermediate weights
sum to 24. Including the last replacement step gives 25 powers of
$`1-p`$. In general the gather takes $`n/2`$ layers and leaves a single
bias of size

```math
(1-p)^{n(m-1)/2+1}\longrightarrow e^{-c/2}
\qquad\text{when }p=\frac{c}{nm}.
```

Here $`c\gt0`$ is fixed. With a budget of $`\lfloor n\sqrt m\rfloor`$ layers,
the inverse rank circuit has enough time to recover asymptotically all
the work available from that attenuated bias. The error from routing a
label of width $`q=O(\log m)`$ now vanishes even with the estimate
$`O(nqp)`$. In the localized-seed law the active length can be of order
$`1/p`$, where the width-independent influence bound remains essential.

## 7. Why arbitrary branching requires higher moments

The [parity converse](../science/parity-work.md) allows a unitary to create
many Pauli coefficients and later interfere them. On each gate the identity
and traceless sectors stay separate. Their total squared coefficients can
therefore be followed through the layer even if individual terms cancel.
A merger tree inside each interval of time then bounds the accumulated
weight along each surviving path. The proof caps the weight because the
number of distinct tracked marks already suffices.

The second moment alone would pair the final deviation with the
root-mean-square magnetization $`\sqrt n`$. The ergotropy instead depends
on the mean absolute magnetization, asymptotic to $`\sqrt{2n/\pi}`$.
To recover that constant the proof uses the Pauli mixture from §10.2.
Fixing errors near strip boundaries leaves independent interior errors.
Their backward cones stay in separate strips, so the conditional moments
multiply up to a common unitary conjugation. The controller receives no
error information.

Write $`r`$ now for a fixed even moment order. On one strip the proof
follows the sum

```math
\frac{\tau(A^r)}{r}+\eta\frac{\tau(A^2)}2
```

with a small positive $`\eta`$. Each unitary preserves both terms. During
noise, the second term supplies some loss even where the higher power
has little sensitivity to small eigenvalues. If a strip has already
lost enough of its moment, it meets the required bound directly.
Otherwise most eigenvalues have magnitude close to one. Averaging the
observable over a short additional noise interval bounds the error from
the exceptional eigenvalues. This is where capping the weight matters.
The cap limits the error while retaining the merger-tree lower bound.
The extra average is a proof device and costs no physical layers.

Putting the strips together gives the same limiting upper bound
$`e^{-c/2}`$ on each normalized moment norm $`(\tau(A^r))^{1/r}`$.
Hölder's inequality then tests the
magnetization at exponent $`r/(r-1)`$. Taking the large-chain limit first
and only then increasing $`r`$ brings this exponent down to one. This
explains why branching cannot improve the limiting gate-work fraction,
while leaving finite-size differences possible.

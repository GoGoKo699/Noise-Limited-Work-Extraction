# Noise-robust local rank sorter

The lower bound must not assume that a global sorting permutation is a single gate or that its duration is irrelevant. Here the circuit uses only the original spins, and every native gate layer is followed by the product noise of the [model](model.md).

The noiseless conditional-mean rank compression is inherited from [Non-Clifford-Work-Extraction, hierarchical sorter](https://github.com/GoGoKo699/Non-Clifford-Work-Extraction/blob/5e412cb4caf7b2e7934de8221f4a52aa0f418330/science/hierarchical-sorter.md). The new steps are its geometric implementation, a width-independent influence bound for the retained rank labels, and a perturbative control of continuous noise sufficient for a matched work law.

## 1. Ideal rank codes

Choose an axis-aligned active cube of dyadic side $`L=2^k`$, within the battery box and containing the seed. It contains $`n=L^D`$ spins. Split recursively into $`b=2^D`$ equal child cubes, down to single sites. Height h corresponds to side length $`2^h`$. A uniform computational-basis word on a block of s spins has Rademacher signs $`z_i=(-1)^{x_i}`$ and normalized magnetization

```math
X_s=\frac{1}{\sqrt{s}}\sum_{i=1}^{s}z_i.
```

These are probability variables under the uniform word, or equivalently diagonal operators under normalized trace. Each leaf keeps its one-bit label. At height h, each child has a code label with q bits (the code size is identical in all equal-sized child cubes). Let the current code for child i be $`J_i`$ and its exact conditional-mean table be $`f_{h-1}(J_i)=\mathbb E[X_{s/b}\mid J_i]`$. The joint labels of the disjoint children are independent and uniform because they are designated bits of reversible permutations of uniformly distributed words. Their prediction of the parent's normalized sum is

```math
A(J_1,\ldots,J_b)
=b^{-1/2}\sum_{i=1}^{b} f_{h-1}(J_i)
=\mathbb E[X_s\mid J_1,\ldots,J_b].
```

For a fixed integer $`Q\geq4`$, put $`d_h=bq_{h-1}`$ and retain

```math
q_0=1,\qquad
q_h=\min\{d_h,\ Q+4\lceil\log_2(h+1)\rceil\}.
```

Sort the $`2^{d_h}`$ equally likely code words by the prediction A, breaking ties lexicographically. Reversibly replace each full word by its full binary rank. The leading $`q_h`$ bits now give the new code label $`J`$; the remaining rank bits still exist on their own physical wires and are not initialized or erased. Parent conditional-mean table $`f_h(J)`$ is the average of A over this rank interval. It is nondecreasing in the numerical rank label. At leaves the table is decreasing instead, which makes no difference for the influence estimate below.

The prediction and the retained mean at every level are centered and 1-subgaussian:

```math
\mathbb E[A]=\mathbb E[f_h]=0,\qquad
\mathbb E[e^{u A}],\;\mathbb E[e^{u f_h}]\leq e^{u^2/2}
\quad(u\in\mathbb R).
```

Indeed they are conditional expectations of the centered normalized Rademacher sum, which has this moment-generating-function bound; conditional Jensen gives both inequalities. These properties concern the **ideal conditional-mean tables**, not the noisy quantities.

Let $`\delta_h=\mathbb E|X_s-f_h(J)|^2`$ be the mean-square approximation error for a uniform block. Since the children are independent and their residuals have zero mean and are orthogonal to every function of the joint label,

```math
\delta_h=\delta_{h-1}+
\mathbb E\!\left[|A-\mathbb E[A\mid J]|^2\right],\qquad
\delta_0=0.
```

It is zero if the full rank is retained. Otherwise set $`K=2^{q_h}`$ and clip the ordered A values at $`\pm R`$ to obtain $`A_R`$. The ranges of the clipped values in the K consecutive equal-probability rank bins sum to at most $`2R`$. Using the variance bound by a quarter squared range and the subgaussian tail estimate,

```math
\begin{aligned}
\mathbb E|A_R-\mathbb E[A_R\mid J]|^2&\leq R^2/K,\\
\mathbb E|A-A_R|^2&\leq4 e^{-R^2/2}.
\end{aligned}
```

The same bound for the clipped residual of any centered 1-subgaussian variable follows by integrating $`2t\,\Pr(|A|>R+t)`$ over $`t\geq0`$. The conditional-mean residual projection is contractive; bounding the squared norm of the sum by twice the sum of squared norms and choosing $`R=\sqrt{2\ln K}`$ gives

```math
\mathbb E|A-\mathbb E[A\mid J]|^2
\leq\frac{8+4\ln K}{K}\leq\frac{12}{\sqrt{K}}.
```

On each quantizing merge this is at most $`12\,2^{-Q/2}(h+1)^{-2}`$. Therefore $`\delta_h\leq12\,2^{-Q/2}`$ uniformly in h, from summing the convergent series.

By symmetry of the ideal Rademacher inputs and the subsequent equally sized rank bins, the table of A values at every internal node is symmetric about zero. Specifically the sorted list has opposite values at reflected ranks, and bin means inherit this symmetry. Let B be the sign of the top rank half at the root, positive on the upper half. Then B is a function of the full label, retained in its most significant bit, and its correlation with the normalized sum is

```math
\mathbb E[X_n B]
=\mathbb E[A B]
=\mathbb E|A|
\geq \mathbb E|X_n|-\sqrt{\delta_{k-1}}.
```

In particular $`\mathbb E|X_n|\geq1/\sqrt3`$ from $`\mathbb E X_n^2=1`$, $`\mathbb E X_n^4\leq3`$ and Hölder's inequality $`\mathbb E X_n^2\leq (\mathbb E|X_n|)^{2/3}(\mathbb E X_n^4)^{1/3}`$. Fix Q large enough that the last correlation is at least an absolute constant $`c_0>0`$ independent of n. In the final code the B observable is minus the Pauli Z of its top-rank wire.

## 2. Width-independent influence of a sorted label

A long rank code can contain many qubits, so a crude union bound over those bits would lose a logarithmic factor during every long routing stage. The following observation avoids that loss.

**Lemma.** For a monotone, centered 1-subgaussian function f on K binary labels, with $`K=2^q`$ and the uniform distribution, let

```math
\mathcal I(f)
=\frac14\sum_{j=1}^{q}
\mathbb E\!\left[|f(x)-f(x\mathbin{\oplus}2^{q-j})|^2\right].
```

Then $`\mathcal I(f)\leq8(2\ln2+1)`$, independent of q.

**Proof.** It suffices to handle increasing f since replacing f by its negative preserves influence and subgaussianity. Clip f to an increasing table g in $`[-R,R]`$. For the j-th most significant bit, put $`w=K/2^j`$. Its flip pairs each word with that bit zero with a larger word at distance w. The sum of nonnegative g differences over these pairs is bounded by the sum over all translations by w:

```math
\sum_{\substack{0\leq x\lt K\\\text{bit }j=0}}
\left(g(x+w)-g(x)\right)
\leq\sum_{x=0}^{K-w-1}\left(g(x+w)-g(x)\right)
\leq 2Rw.
```

The last bound telescopes: only the top and bottom w entries remain. Each pair contributes twice under the uniform average, so $`\mathbb E|\Delta_j g|\leq4R\,2^{-j}`$, where $`\Delta_j g(x)=g(x)-g(x\mathbin{\oplus}2^{q-j})`$. Since $`|\Delta_j g|\leq2R`$, we also have $`\mathbb E|\Delta_j g|^2\leq8R^2\,2^{-j}`$. By subgaussianity, $`\|f-g\|_2^2\leq4e^{-R^2/2}`$ as above. The bit flip is an isometry of the uniform measure, hence $`\|\Delta_j(f-g)\|_2\leq2\|f-g\|_2`$. Combining squared-norm bounds and taking $`R^2=2j\ln2`$,

```math
\mathbb E|\Delta_j f|^2
\leq32(j\ln2+1)\,2^{-j}.
```

Summing with weight one quarter proves the stated constant. $`\square`$

On diagonal operators, independent depolarization after S layers acts as a Walsh multiplier $`r^{S|J|}`$ on the Walsh character indexed by a subset J of the bit positions. Parseval's identity gives $`\mathcal I(f)=\sum_J |J|\,|\widehat f(J)|^2`$. Because $`1-r^{S|J|}\leq S|J|p`$ and this multiplier difference belongs to $`[0,1]`$,

```math
\left\|(\mathcal D_p^{\otimes q})^S f-f\right\|_{2,\tau}^2
=\sum_J(1-r^{S|J|})^2|\widehat f(J)|^2
\leq Sp\,\mathcal I(f).
```

This is a bound on the distortion of an **ideal** rank observable; the noisy observable need not stay monotone. It is the step that permits order-linear propagation distance at fixed dimensionless noise budget pL.

## 3. Geometric implementation and exact synthesis

Each logical merge acts on only $`d_h=bq_{h-1}=O_{D,Q}(\log(h+1))`$ retained rank wires. Gather these wires to a consecutive segment of a Hamiltonian path of their parent cube, using SWAP gates. Leave all other wire labels physically present, and never use them as inputs to future rank permutations.

The following routing fact gives the time bound.

**Routing lemma.** Every known permutation of the wire labels in a side-ell, D-dimensional cube can be routed in at most $`(2^D-1)\ell`$ nearest-neighbor disjoint SWAP layers.

For one dimension, odd-even transposition sorting of the destination labels routes the permutation in at most ell layers. For higher D, regard each slice perpendicular to the first coordinate as its own lower-dimensional cube, with $`\ell^{D-1}`$ sites. A bipartite multigraph connects each source slice to each destination slice, with one edge for each wire that must move between them. Every source and destination slice has degree $`\ell^{D-1}`$. By Hall's theorem this regular bipartite multigraph decomposes into that many perfect matchings (remove a perfect matching and repeat). Assign one color to each matching, and a distinct coordinate inside the slice to each color. First route within each source slice to put the wire of each color at its assigned coordinate. Then every first-coordinate line contains exactly one wire for each destination slice, so a one-dimensional routing on each line moves it to its destination slice. Finally route within each destination slice to restore the specified target positions. The resulting depth bound obeys $`R_D(\ell)\leq2R_{D-1}(\ell)+\ell`$, proving the lemma.

At level h, the route within each parent cube needs $`O_D(2^h)`$ layers, performed in parallel across disjoint parents. The rank word is then replaced by its full rank with an exact permutation on the d retained inputs.

For completeness, any permutation of d bits can be synthesized without clean or dirty auxiliary wires. Decompose it into fewer than $`2^d`$ transpositions. To exchange two arbitrary words, take a Gray-code path between them and perform the adjacent-word exchanges in forward order and then in reverse order excluding the last exchange; this exchanges the endpoints only and uses at most $`2d-1`$ exchanges. Each adjacent-word exchange is a multiply-controlled X with zero controls handled by local X flips. Conjugating the target by Hadamards converts this to the corresponding multiply-controlled phase, which is exactly

```math
\exp\left(i\pi\prod_{j=1}^d\frac{I-Z_j}{2}\right).
```

Expanding the commuting Z-string terms in the exponent gives at most $`2^d`$ commuting Pauli-string phase rotations, including a physically irrelevant global phase. Each can be implemented with a CNOT parity ladder, a one-qubit Z rotation and the reverse ladder. On the contiguous segment, moving nonadjacent operands together with SWAPs and returning them afterward costs polynomial time in d. Everything acts within these d wires. Since the model permits arbitrary single-spin and nearest-neighbor two-spin unitaries, these are exact gates, without an approximation precision resource or additional spins.

Thus the synthesis depth $`G_h`$ per level is bounded by a polynomial in h (constants depend on fixed D and Q), because d is $`O_{D,Q}(\log(h+1))`$. Synchronous parallel execution across equal-size disjoint blocks, with padding by idle layers where required, leaves the full forward circuit depth bounded by

```math
\sum_{h=1}^{k}\left[R_D(2^h)+G_h\right]+O_D(L)
\leq B_{D,Q}L.
```

The final $`O_D(L)`$ term routes the root's highest rank wire to the seed site within the active cube and applies one X gate, so the expectation of the seed Z after the ideal forward sorting equals the positive correlation with B. There is a known path of length at most $`D(L-1)`$ from the top-bit site to the seed, for example; moving that wire by successive SWAPs suffices. This final route moves only labels and also requires no extra wire.

The classical specification uses finite rank tables (polynomial in height for fixed D and Q), exact tie-breaking and rational conditional means of unnormalized integer magnetizations. Each block of a given height has the same scale factor, which cancels in sorting. The argument charges all quantum gate layers, not classical compilation time.

## 4. Perturbation under noise before the forward gates

The physical work circuit is the inverse of this *forward* sort-and-route circuit, with the customary depolarization after every physical layer. Let $`\mathcal E`$ be its full noisy channel on the active spins, using the same noise on idle wires. The adjoint $`\mathcal E^\dagger`$ applies the forward circuit in its original order, but the product depolarization now occurs **before** every forward layer. This follows by reversing the order of the physical channel and using self-adjointness of depolarization. Forward unitary conjugation in this adjoint is precisely the mapping of a uniform basis word's observable values into reversible rank order.

Use a normalized trace on the active cube. We wish to compare the seed polarization coefficient of the final adjoint image of $`X_n`$ with that of the ideal sorting circuit. At each level, work only with the retained rank labels in this operator comparison. The reduced observable is the normalized partial trace over all forgotten rank labels, or equivalently the orthogonal Hilbert-Schmidt projection onto operators on the retained labels. This is a mathematical projection, not a physical discard: the forgotten wires remain in the circuit. Since they are never involved in subsequent rank permutations, and SWAP-only routing moves labels without mixing information, a forgotten label can be traced out at the moment it ceases to be retained. Product noise on that label preserves trace. Partial trace commutes with future label-routing up to relabeling, and commutes with the subsequent gates acting only on the retained labels. The root coefficient is therefore unchanged by these analytical projections, even for correlated or off-diagonal noisy observables.

Let $`g_{h-1}`$ denote the reduced actual observable of a child block in this noisy adjoint order, and let $`f_{h-1}`$ be the ideal conditional mean. Their traces are zero since unitaries, depolarization and normalized partial trace preserve the trace. At each merge the input observable is the normalized sum of the embedded child observables. Under normalized trace, centered operators on distinct children are mutually orthogonal, so its error obeys

```math
\left\|b^{-1/2}\sum_{i=1}^{b}
(g_{h-1}^{(i)}-f_{h-1}^{(i)})\right\|_{2,\tau}^2
=b^{-1}\sum_{i=1}^{b}
\|g_{h-1}^{(i)}-f_{h-1}^{(i)}\|_{2,\tau}^2.
```

The bound is therefore no larger than the maximum squared child error. In particular, no extra error proportional to the number of blocks or wires is accumulated by this normalized summation.

During the route, the product noise commutes with any SWAP of two spins on which it is identical (including prior noise on idle sites), so all routing noise can be collected into a product-noise power on the appropriate labels. Apply the influence lemma to each **ideal** child table and again use orthogonality. If the routing depth is S, the additional root-mean-square error is at most $`C\sqrt{p S}`$ for an absolute constant C. Applying the same noisy route to the pre-existing error cannot increase it, by Hilbert-Schmidt contraction.

During the compiled rank permutation acting on the d retained inputs, replace the actual noisy gates successively by their noiseless versions. The ideal input is a normalized sum of child means, which has Hilbert-Schmidt norm at most one. The ideal intermediate unitary conjugations preserve this norm even though they may be nondiagonal. A single d-spin product-noise step differs from identity in induced Hilbert-Schmidt norm by at most

```math
\|\mathcal D_p^{\otimes d}-\mathrm{Id}\|_{2\to2}
=1-r^d\leq dp.
```

All preceding and following noisy steps are contractions; the telescoping hybrid therefore contributes at most $`p\,d_h\,G_h`$. The final normalized partial trace onto retained leading rank bits is again contractive. It maps the ideal sorted table to its equal-bin conditional mean exactly. Consequently, if $`e_h`$ bounds the maximum child error at height h, then

```math
e_0=0,\qquad
e_h\leq e_{h-1}+C_D\sqrt{p\,2^h}+p\,d_h\,G_h.
```

Summing the geometric square-root terms and polynomial synthesis terms, and including the final root-to-seed routing and its one sign flip (again by influence applied to the ideal root table), gives

```math
e_{\rm root}\leq C_{D,Q}\sqrt{pL}+
p\,P_{D,Q}(\log_2 L),
```

where P is some fixed polynomial, not a function of p or L otherwise. This estimate is valid for $`p=0`$ with zero perturbation as well. It does not assume that intermediate actual observables remain diagonal, that their noise is restricted to the used gates, or that a rank permutation occurs as an instantaneous global gate.

## 5. From the root coefficient to extracted work

The normalized trace of the active seed deviation against the adjoint image of its magnetization exactly gives the post-noise final polarization:

```math
L_t=\sqrt n\,\tau\!\left[Z_a\,\mathcal E^\dagger(X_n)\right].
```

Here $`\tau`$ is on the active cube (inactive spins remain maximally mixed). In the ideal case the sign flip at the routed root makes $`\tau[Z_a\mathcal E^\dagger_{\rm ideal}(X_n)]=\mathbb E[X_n B]\geq c_0`$. The difference in the coefficient has absolute value at most $`e_{\rm root}`$ by Cauchy-Schwarz and the exact reduced-label argument. Thus

```math
L_t\geq\sqrt n\,(c_0-e_{\rm root}).
```

Now choose a small constant $`c_*\gt0`$ depending only on D and fixed Q, with $`pL\leq c_*`$. Along the large-L regime, $`pP_{D,Q}(\log_2 L)\leq(c_*/L)P_{D,Q}(\log_2 L)=o(1)`$. Taking $`c_*`$ sufficiently small makes the first perturbation term less than $`c_0/4`$, and then for all sufficiently large L the second term is also less than $`c_0/4`$. We get $`L_t\geq (c_0/2)L^{D/2}`$ after at most $`B_{D,Q}L`$ physical layers.

This polarization guarantee alone is not yet a work guarantee. The exact [gate-work identity](converse.md#exact-gate-work-identity) and its causal bound control all positive and negative contributions from the intermediate layers:

```math
\begin{aligned}
p\sum_{s=1}^{t}|\widetilde L_s|
&\leq p\sum_{s=1}^{t}(2s+1)^{D/2}
\leq p\,t(2t+1)^{D/2}\\
&\leq K_{D,Q}\,pL\,L^{D/2}.
\end{aligned}
```

We may shrink $`c_*`$ further to make $`K_{D,Q}c_*\lt c_0/4`$. The cumulative gate work then satisfies

```math
W_t\geq \frac{\Delta}{2}\left[
(c_0/4)L^{D/2}-1\right]
=\Omega_D(\Delta L^{D/2})
```

uniformly for all sufficiently large L. No assumption about the sign of the intermediate heat exchange is needed.

Finally choose the largest dyadic side L at most

```math
\min\left\{L_{\rm box},\,T/B_{D,Q},\,c_*/p\right\},
```

omitting the last restriction for zero noise. An axis-aligned cube of that side containing the seed exists anywhere within the box. For jointly large $`m=\min\{L_{\rm box},T,p^{-1}\}`$, the selected side is within a constant factor of m from below, with constants depending only on fixed D and Q. The time and noise conditions above hold and the bound is $`\Omega_D(\Delta m^{D/2})`$. This matches the all-unitary converse in joint order, including the noiseless endpoint. It is not a claim of finite-parameter optimality or of a physically efficient work-storage apparatus.


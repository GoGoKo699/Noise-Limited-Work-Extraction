# How much work survives parity gathering?

A localized pure spin can start spreading its bias immediately. A parity battery has the same spectrum, yet every proper marginal is maximally mixed. How much of the available work survives the trip from a global correlation to local energy?

## The sharp limit on a line

Use the [gate and noise convention](model.md) on an open chain of $`n=2^m`$ equal-gap spins. Change the input to the parity state. With $`M=\sum_i Z_i`$ and gap $`\Delta\gt0`$, set

```math
\rho_0=2^{-n}(I+Z^{\otimes n}),
\qquad H=\frac{\Delta}{2}(nI-M).
```

Allow at most $`T=\lfloor n\sqrt m\rfloor`$ layers of disjoint one-site or adjacent two-site unitaries. Each layer ends with independent replacement by $`I/2`$ at every site with probability $`p=c/(nm)`$, including idle sites. Fix $`c\gt0`$ and take $`m`$ large enough for $`p\lt1`$. No helpers, measurements, resets or noise records are available. The objective sums the mean energy decrease at the gates, including any negative increments.

**Theorem.** If $`W^*`$ denotes optimal net mean gate work and $`W_{\mathrm{erg}}`$ denotes unrestricted noiseless ergotropy, then

```math
\lim_{m\to\infty}\frac{W^*}{W_{\mathrm{erg}}}=e^{-c/2}.
```

An $`O(n)`$-depth gather followed by an inverse rank sorter attains the limit. No circuit, even one that branches coherently and never gathers onto a single site, improves its leading fraction. Exact finite-size optimality for such circuits remains open.

The [companion project](https://github.com/GoGoKo699/Non-Clifford-Work-Extraction) develops the sharp gathering cost and its conversion into work. Its native T budget is a separate constraint. This page proves the upper bound for arbitrary local unitaries. The [source comparison](../references/RELATED_WORK.md#parity-on-a-noisy-line) identifies the companion proofs.

## Benchmark and accounting

Use normalized trace $`\tau`$ on the system in question, deviation $`A=2^n\rho-I`$ on the full chain and normalized Schatten norms $`\|A\|_r=(\tau|A|^r)^{1/r}`$. Initially the deviation has equally many eigenvalues of each sign, all of magnitude one. Assigning the positive ones to the largest half of the magnetizations, splitting zero ties evenly, gives

```math
W_{\mathrm{erg}}=\frac{\Delta}{2}\tau|M|
=\frac{\Delta}{2}\mathbb E|S_n|,
```

where $`S_n`$ is a sum of independent fair signs. Its absolute first moment is asymptotic to $`\sqrt{2n/\pi}`$.

Write $`L_t=\tau(M A_t)`$ after the noise and $`\widetilde L_t`$ before it. The [gate-work identity](converse.md#exact-gate-work-identity) now starts at zero polarization. Identity padding to depth $`T`$ contributes exactly zero gate work. Thus

```math
\frac{2W_{\mathrm{gates}}}{\Delta}
=L_T+p\sum_{t=1}^T\widetilde L_t.
```

The sum corrects for bath heat. Since the noise is a mixture of Pauli conjugations, the deviation has 2-norm at most one throughout. The correction has magnitude at most $`pT\sqrt n=o(\sqrt n)`$. It suffices to control terminal polarization.

## Attaining the limit

A Pauli of weight $`w`$ acquires a factor $`(1-p)^w`$ per noise step. Recursively combine dyadic halves at the center of their parent using SWAPs and CNOTs. An interval of length $`b`$ finishes at time $`b/2`$. Each of the first $`m-1`$ scales contributes $`n/2`$ to the sum of weights, and the terminal singleton adds one. The deviation is now $`\alpha_n Z_j`$ at the chosen central site, where

```math
\alpha_n=(1-p)^{n(m-1)/2+1}\longrightarrow e^{-c/2}.
```

For sixteen sites the weights after the eight layers are $`8,4,4,2,2,2,2,1`$. The intermediate sum is 24 and the noisy exponent is 25.

Use the [local rank sorter](robust-rank-sorter.md) on the entire line, keeping at most $`q=\lceil6\log_2(m+1)\rceil`$ leading bits at each merge. Keep the full rank when it fits. The per-merge conditional-mean estimate there gives total mean-square error at most $`12m\,2^{-q/2}=o(1)`$. Consequently the ideal upper-half sign correlates with $`M/\sqrt n`$ by at least $`\mathbb E|S_n|/\sqrt n-o(1)`$.

The exact auxiliary-free synthesis on at most $`2q`$ adjacent labels per block costs polynomial depth in $`m`$ over all heights. Routing costs $`O(n)`$. In the adjoint of the physical inverse sorter, noise acts **before** each forward layer. Retire unused labels by normalized partial trace in the analysis, as justified in the sorter proof. Centered child errors combine in root mean square on disjoint blocks. Each step changes an ideal reduced observable of 2-norm at most one by at most $`1-(1-p)^{2q}\le2qp`$ in that norm. Thus even the direct perturbation estimate gives $`O(nqp)=o(1)`$ here. By linearity in the gathered bias we obtain

```math
L_{\mathrm{out}}\ge\alpha_n(\mathbb E|S_n|-o(\sqrt n)).
```

Apply the same heat estimate at the actual stopping depth. The total depth is eventually below $`T`$.

## Why a quadratic estimate falls short

A quadratic bound on the deviation would give $`|L_T|\le\sqrt n\,\|A_T\|_2`$. Even a sharp bound $`e^{-c/2}+o(1)`$ on this norm would miss the desired ratio by a factor $`\sqrt{\pi/2}`$. We will prove the same bound on $`\|A_T\|_r`$ for **every fixed even** $`r\ge2`$.

### Isolating many short pieces of the line

Take $`b=2^{\lfloor\log_2 m\rfloor}`$ equal strips of length $`\ell=n/b`$ and $`d=\lfloor\ell/m\rfloor`$. Study just the first $`d`$ layers. This still gives $`\log_2 d=m-O(\log m)`$. The middle $`\ell-2d`$ sites of a strip form its core. Represent each replacement event by a uniformly chosen Pauli conjugation and condition on the random unitaries outside the cores during these layers. This is an averaging device. The circuit receives no record.

Include the fixed Paulis in the unitary layers. In the interaction picture, each remaining Pauli error at time $`t`$ is conjugated back through the **fixed** prefix of length $`t`$. Writing $`V_t`$ for the fixed prefix and $`F_t`$ for all core errors in layer $`t`$, the exact trajectory unitary is

```math
V_d(V_d^\dagger F_d V_d)\cdots(V_1^\dagger F_1 V_1).
```

This identity holds even for noncommuting errors. Every such backward cone is inside its own strip. Deleting all inter-strip gates changes none of these pulled-back errors. The initial parity factors over strips, and the remaining independent averages factor as well. Thus, up to a common final conjugation, the conditioned deviation at $`d`$ is a tensor product of isolated-strip deviations. Each strip starts with its full parity and has noise only on its core.

### Tracking squared Pauli coefficients in one strip

Use normalized trace on this strip. Within each gate layer, partition Pauli labels by which gates have a nonidentity restriction, including idle singletons. Conjugation is unitary within each sector.

The total squared coefficient mass in the sector is preserved, so we can couple its incoming and outgoing masses by any transport plan with those marginals. Core noise only removes mass, diagonally in these labels. This constructs paths of nonnegative mass, with terminal total $`\tau A_d^2`$ in the strip. The paths surviving to $`d`$ use at most the actual mass on each label at every earlier instant, including partway through a noise step. This coupling uses the actual coefficients after interference. For instance, in a nonzero sector one can couple the incoming and outgoing coefficients by multiplying their squared masses and dividing by the sector total.

### Charging a capped weight

Fix an integer $`R>4`$. For a full interval $`a\lt t\le Ra`$, $`a=1,R,R^2,\ldots`$, $`Ra\le d`$, starting at the first remaining site, mark inputs spaced $`2a`$ apart after excluding $`d+Ra`$ sites at each end. There are $`K_a=\lceil(\ell-2d-2Ra)/(2a)\rceil`$ marks. Follow one occupied successor per gate and coalesce tracked inputs of a gate by sending them through that same successor. Their paths stay in the core and are distinct at $`a`$. A merge of $`s_v`$ marks occurs at $`t_v\ge a(s_v-1)+1`$ by the cone diameter.

If $`f`$ trees remain at $`Ra`$, write $`w_t`$ for the core weight and $`K=K_a`$. Each merger saves one track starting at its own layer. The tracked count is at most both $`w_t`$ and $`K`$. The forest has $`K-f`$ mergers, so summing the tracked count gives

```math
\begin{aligned}
 \sum_{a\lt t\le Ra}\min(w_t,K)
 &\ge a(R-1)f+\sum_v(t_v-a-1)\\
 &\ge a\big[(R+1)f+K\log_2(K/f)-2K\big]\\
 &\ge aK(\log_2 R-2).
\end{aligned}
```

A site after $`t\ge1`$ steps has a backward cone of at most $`2t`$ consecutive inputs. The first backward step adds at most one site and each later step adds at most one per end. This gives the merge-time estimate since $`s_v`$ tracked inputs span at least $`2a(s_v-1)+1`$ sites. The sum of $`s_v`$ over mergers counts leaf depths. Kraft's sum over the forest is $`f`$, so $`\sum_v s_v\ge K\log_2(K/f)`$. The last line uses $`x-\log_2 x\ge0`$ at $`x=(R+1)f/K`$.

## From Pauli weight to spectral loss

On one strip let $`E_i`$ average conjugation by $`U\in\{I,X_i,Y_i,Z_i\}`$, uniformly. Set $`\mathcal L=\sum_{i\in\mathrm{core}}(\mathrm{Id}-E_i)`$, $`P_u=e^{-u\mathcal L}`$. A noise step is $`P_\lambda`$, $`\lambda=-\ln(1-p)`$. The eigenvalue of $`\mathcal L`$ on a Pauli is its core weight. In this section $`A`$ is any Hermitian contraction, $`D_r(A)=\tau(A^{r-1}\mathcal L A)`$, and $`\langle A,B\rangle=\tau(A^\dagger B)`$. Define

```math
\Gamma(F)=\tfrac{1}{2}\sum_{i\in\mathrm{core}}\mathbb E_U(F-UFU^\dagger)^2
 \qquad(F=F^\dagger).
```

For fixed even $`r\ge2`$, $`0\lt\eta\lt1`$ and any $`K>0`$, we claim

```math
\begin{aligned}
&D_r(A)+\eta D_2(A)\\
&\ge (1-\eta/2)\langle A,\min(\mathcal L,K)A\rangle\\
&\quad -C_{r,\eta}K(1-\tau A^2).
\end{aligned}
```

The minimum acts on the eigenvalues of the superoperator. For a Pauli expansion $`A=\sum_Q a_Q Q`$, the quadratic form is exactly $`\sum_Q\min(w(Q),K)|a_Q|^2`$, with $`w(Q)`$ the core weight. The constant is independent of the strip, the core and the cap. This uniformity permits $`K`$ to change with time.

### A smooth comparison observable

The map $`P_u`$ commutes with Pauli conjugation and averages unitaries. The inequality $`(P_u X)^2\le P_u(X^2)`$ for Hermitian $`X`$ therefore gives $`\Gamma(P_u F)\le P_u\Gamma(F)`$. Differentiate $`P_v[(P_{u-v}F)^2]`$ and integrate to get

```math
\begin{aligned}
P_u(F^2)-(P_uF)^2
 &=2\int_0^u P_v\Gamma(P_{u-v}F)\,\mathrm{d} v\\
 &\ge 2u\,\Gamma(P_uF).
\end{aligned}
```

For $`F=A`$, the left side is at most $`I`$. Take $`h=\eta/K`$ and $`G=h^{-1}\int_0^h P_u A\,\mathrm{d} u`$. For any vector $`\xi`$, $`\langle \xi,\Gamma(F)\xi\rangle^{1/2}`$ is the norm of the stacked weighted differences $`(F-UFU^\dagger)\xi`$. Its triangle inequality gives

```math
\|\Gamma(G)\|_\infty^{1/2}\le h^{-1}\int_0^h (2u)^{-1/2}\,\mathrm{d} u=\sqrt{2/h}.
```

### Charging exceptional eigenvalues

For Hermitian $`X,Y`$, expand each commutator and use cyclicity of the trace to get

```math
\langle X,\mathcal L Y\rangle
=\frac12\sum_i\mathbb E_U
\tau\!\left([X,U]^\dagger[Y,U]\right).
```

In an eigenbasis of $`A`$ with eigenvalues $`x_j`$, let $`\Pi`$ select $`|x_j|\lt a=1-\eta/(2r)`$. In the sum with measure $`\tfrac{1}{2N}\sum_i\mathbb E_U\sum_{j,k}`$, where $`N`$ is the strip Hilbert dimension, $`D_r+\eta D_2`$ sums $`b_{jk}|[A,U]_{jk}|^2`$, with

```math
b_{jk}=\eta+\frac{x_j^{r-1}-x_k^{r-1}}{x_j-x_k}
```

using the derivative at equality. This coefficient is at least $`\eta`$ everywhere and at least $`1`$ off the exceptional rows and columns. Indeed the quotient there is at least $`a^{r-2}`$ by the mean value theorem for equal signs and a weighted average for opposite signs. Bernoulli's inequality gives $`a^{r-2}\ge1-\eta`$.

Apply $`b|z|^2\ge2\mathrm{Re}(\bar z y)-|y|^2/b`$ with the two commutators of $`A,G`$ against $`U`$. Only exceptional pairs can require an extra penalty, at most $`1/\eta`$ times their squared $`G`$-commutator mass. That mass on exceptional pairs is at most $`2\tau(\Pi\Gamma(G))`$, by summing rows and columns. Indeed $`[G,U][G,U]^\dagger=(G-UGU^\dagger)^2`$, and $`U`$ is Hermitian. As $`\tau\Pi\le (1-\tau A^2)/(1-a^2)`$, the result is at least

```math
2\langle A,\mathcal L G\rangle -\langle G,\mathcal L G\rangle
 -\frac{4K(1-\tau A^2)}{\eta^2(1-a^2)} .
```

The multiplier of the map from $`A`$ to $`G`$ is $`g(w)=(1-e^{-hw})/(hw)`$, extended at zero. It lies in $`[0,1]`$. Here $`wg=(1-e^{-hw})/h`$ is increasing and at least $`w(1-hw/2)`$ for $`w\le K`$. Therefore $`w(2g-g^2)\ge wg\ge(1-\eta/2)\min(w,K)`$, proving the claim.

## Why branching cannot raise the limit

For the next estimate $`r`$, $`\eta`$ and $`R`$ are fixed as $`m\to\infty`$. Return to the strips above and write $`B`$ for a strip's final deviation at layer $`d`$. We need the following uniform bound for each strip and conditioning of the boundary errors

```math
1-\tau B^r\ \ge\
 \frac{rc}{2b}\left[
 \frac{1-\eta/2}{1+\eta r/2}
 \left(1-\frac{2}{\log_2 R}\right)-o(1)\right].
```

If $`1-\tau B^r>m^{-1/2}`$, this follows at once since $`b\asymp m`$. Otherwise $`\tau A^2\ge \tau B^2\ge\tau B^r\ge1-m^{-1/2}`$ at every earlier instant, by contraction and $`\|B\|_\infty\le1`$.

### Integrate over the noise steps

During a noise interval $`\partial_u A=-\mathcal L A`$, so cyclicity makes $`D_r+\eta D_2`$ the negative derivative of $`\tau A^r/r+\eta\tau A^2/2`$. The unitary layers preserve this potential. All losses are nonnegative. Its total loss is at most $`(1/r+\eta/2)(1-\tau B^r)`$, since $`1-\tau B^2\le1-\tau B^r`$.

Use the moment estimate on each full interval $`(a,Ra]`$ with $`K=K_a`$. At every point of each noise step the capped quadratic form dominates the capped weight summed over terminal surviving paths with their masses. These paths have total mass $`\tau B^2\ge1-m^{-1/2}`$. The forest bound therefore bounds the integrated loss below by

```math
\begin{aligned}
&\lambda\sum_a aK_a\,H_m,\\
H_m&=(1-\eta/2)(1-m^{-1/2})(\log_2 R-2)\\
&\quad-C_{r,\eta}(R-1)m^{-1/2}.
\end{aligned}
```

Uniformly, $`aK_a=\ell/2+O(d)`$. There are $`\lfloor\log_R d\rfloor`$ full intervals, and $`\lambda\sim c/(nm)`$. Thus $`\lambda\sum_a aK_a\sim c/(2b\log_2 R)`$. Comparing both bounds on the loss proves the claimed strip estimate.

### Recover the absolute first moment

Conditional strip moments multiply. Apply $`1-x\le e^{-x}`$ to the strip estimate and take the $`r`$-th root to bound the conditioned norm by

```math
\exp\!\left[-\frac{c}{2}\frac{1-\eta/2}{1+\eta r/2}
 \left(1-\frac{2}{\log_2 R}\right)+o(1)\right].
```

Averaging the boundary errors and evolving through the remaining layers preserve this upper bound by convexity and unitary invariance. After taking the limit superior in $`m`$, send $`R\to\infty`$ and $`\eta\downarrow0`$. This gives $`\limsup_m\|A_T\|_r\le e^{-c/2}`$ for each fixed even $`r`$, uniformly over circuits.

Hölder with $`s=r/(r-1)`$, followed by the central limit theorem, gives

```math
\limsup_m\frac{|L_T|}{\sqrt n}
 \le e^{-c/2}(\mathbb E|Z|^s)^{1/s},\qquad Z\sim\mathcal N(0,1).
```

The fourth moments of $`S_n/\sqrt n`$ are bounded, so the moments here converge. Now let $`r\to\infty`$. The right side tends to $`e^{-c/2}\sqrt{2/\pi}`$. The gate-work identity and inverse rank circuit give the matching work ratio.

The [finite checks](../verification/README.md) exercise gate and heat bookkeeping, the strip factorization and the moment inequality. The proof above supplies the asymptotic guarantee.

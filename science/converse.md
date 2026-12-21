# Causal and noise converse

The [model](model.md) measures cumulative gate work, not the net initial-to-final energy drop. The following bound therefore uses the polarization at every layer, including before the noise.

## Exact gate-work identity

Put $`M=\sum_i Z_i`$ and write

```math
L_s=\mathrm{Tr}(M\rho_s),\qquad
\widetilde L_s=\mathrm{Tr}(M\widetilde\rho_s).
```

We have $`L_0=1`$ and $`L_s=r\widetilde L_s`$, since every single-site $`Z`$ observable is attenuated by $`r=1-p`$ during noise. Summing the net energy transferred at the gates yields a division-free identity:

```math
\begin{aligned}
W_t
&=\frac{\Delta}{2}\sum_{s=1}^{t}
(\widetilde L_s-L_{s-1})\\
&=\frac{\Delta}{2}\left[
L_t-1+p\sum_{s=1}^{t}\widetilde L_s\right].
\end{aligned}
```

It holds also at $`p=0`$ and $`p=1`$. The heat into the battery from the bath over these layers is precisely $`(\Delta p/2)\sum_{s=1}^{t}\widetilde L_s`$, which need not have a fixed sign. Counting only positive gate increments or treating this heat as additional work would define different objectives.

## Two restrictions on polarization

Let $`\tau(A)=2^{-N}\mathrm{Tr}(A)`$ denote normalized trace. Equip operators with the Hilbert-Schmidt inner product and norm

```math
\langle A,B\rangle_\tau=\tau(A^\dagger B),\qquad
\|A\|_{2,\tau}=\sqrt{\tau(A^\dagger A)}.
```

Write the state deviations from the maximally mixed state as

```math
A_s=2^N\rho_s-I,\qquad \widetilde A_s=2^N\widetilde\rho_s-I.
```

All deviations are traceless; initially $`A_0=Z_a`$, so $`\|A_0\|_{2,\tau}=1`$.

**Noise contraction.** Unitaries preserve this norm. The product noise is self-adjoint in this inner product and multiplies a Pauli string of weight w (the number of nonidentity factors) by $`r^w`$. Since no traceless operator has an identity coefficient,

```math
\|A_s\|_{2,\tau}\leq r^s,\qquad
\|\widetilde A_s\|_{2,\tau}\leq r^{s-1}\quad(s\geq1).
```

The convention $`r^0=1`$ applies even when r is zero.

**Causal support.** A disjoint nearest-neighbor layer can expand the deviation support by at most one lattice step. The replacement noise cannot expand this support because it is local and unital. Thus both deviations at step s are supported within the radius-s lattice ball around the seed, containing at most $`V_s=\min\{N,(2s+1)^D\}`$ sites. The single-site $`Z_i`$ are orthonormal under normalized trace, so Cauchy-Schwarz gives

```math
|L_s|\leq \sqrt{V_s}\,r^s,\qquad
|\widetilde L_s|\leq\sqrt{V_s}\,r^{s-1}.
```

Combining both restrictions gives a finite-parameter envelope:

```math
W_t\leq\frac{\Delta}{2}\left[
-1+\sqrt{V_t}\,r^t+
p\sum_{s=1}^{t}\sqrt{V_s}\,r^{s-1}\right]
\qquad(t\geq1).
```

## Size, time and noise ceilings

As $`r^t+p\sum_{s=1}^{t}r^{s-1}=1`$, and the volumes are nondecreasing, the envelope immediately gives

```math
W_t\leq\frac{\Delta}{2}\left(\sqrt{\min\{N,(2t+1)^D\}}-1\right).
```

For $`p>0`$, use $`r^s\leq e^{-ps}`$ and set $`b=D/2`$. The endpoint satisfies

```math
(2t+1)^b e^{-pt}
\leq C_b p^{-b},
```

for a constant depending only on b. The heat correction is bounded the same way. In particular,

```math
p\sum_{s=1}^{\infty}(2s+1)^b e^{-p(s-1)}
\leq C'_b p^{-b}.
```

To see this, substitute $`x_s=p(s-1)`$ and use $`p\leq1`$, so that the left side is at most $`p^{-b}\sum_{s\geq1}p(2x_s+3)^b e^{-x_s}`$. On each interval $`[x_s,x_s+p]`$ the integrand $`(2x+3)^b e^{-x}`$ is at least $`e^{-1}(2x_s+3)^b e^{-x_s}`$, so the sum is bounded by e times its finite integral over the half line. The endpoint bound follows from the finite supremum of this same integrand.

These estimates hold uniformly for every permitted number of layers, so maximizing over the stopping budget gives the theorem's upper bound when $`m\geq1`$. At $`p=0`$ the heat term vanishes, leaving just the size and time ceilings. At $`p=1`$, the entire state is maximally mixed after the first layer. The first layer's only potentially active gate involving the seed acts on at most two spins. The seed alone is in its ground state; the two-spin input $`|0\rangle\!\langle0|\otimes I/2`$ has eigenvalues $`(1/2,1/2,0,0)`$ already occupying the two lowest energies (one of the two degenerate first excited levels). In either case no unitary can lower its energy. Thus actually $`W^*(N,T,1)=0`$. Likewise the optimum is zero when $`T=0`$.

## Exact Clifford-only obstruction

A Clifford circuit conjugates one Pauli string to a single signed Pauli string. Starting from $`Z_a`$, every post-noise deviation in a Clifford-only circuit is therefore proportional to such a string, with coefficient of absolute value at most $`r^s`$ after s noise layers; before the noise at layer s the bound is $`r^{s-1}`$.

A single Pauli string overlaps positively with at most one term in M. We obtain $`L_t\leq r^t`$ and $`\widetilde L_s\leq r^{s-1}`$. The exact gate-work identity then implies

```math
W_t\leq\frac{\Delta}{2}
\left[r^t-1+p\sum_{s=1}^{t}r^{s-1}\right]=0.
```

The empty circuit attains this bound. Therefore the Clifford-only optimum is zero at every noise strength, volume and time budget. In the unrestricted setting, the remaining issue is to attain the causal-volume square-root scale despite the repeated noise; the [robust rank sorter](robust-rank-sorter.md) supplies this construction.


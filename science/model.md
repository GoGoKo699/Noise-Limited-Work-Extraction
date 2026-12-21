# Model and matched work law

Consider a cubic box of side length $`L_{\rm box}`$ in a fixed spatial dimension $`D\geq1`$, with open nearest-neighbor edges and one spin per site. The number of spins is $`N=L_{\rm box}^{D}`$, and the battery Hamiltonian and initial state are

```math
H=\frac{\Delta}{2}\sum_{i=1}^{N}(I-Z_i),\qquad
\rho_0=\frac{I+Z_a}{2^N},\qquad \Delta>0.
```

The designated site a is initially in its ground state, and every other spin is maximally mixed and uncorrelated with it. The initial mean energy is $`\Delta(N-1)/2`$. In particular, the seed does not itself supply an excited spin to discharge; the resource is its purity in the surrounding maximally mixed battery.

A layer is a product of arbitrary one-spin unitaries and two-spin unitaries on disjoint nearest-neighbor pairs, with identity on idle spins. Every layer is followed by the same independent replacement noise on **all** spins, including idle spins:

```math
\mathcal D_p(\sigma)=(1-p)\sigma+p\,\frac{I}{2}\mathrm{Tr}(\sigma),
\qquad 0\leq p\leq1,\qquad r=1-p.
```

Thus the states immediately before and after the noise following layer s are

```math
\widetilde\rho_s=U_s\rho_{s-1}U_s^\dagger,\qquad
\rho_s=\mathcal D_p^{\otimes N}(\widetilde\rho_s).
```

The initial state and the spin Hamiltonian are fixed. External coherent drives implement the gates at that Hamiltonian, and may exchange mean energy with the battery. There are no auxiliary qubits, measurements, resets, postselection, feedback, or fresh purity supplies. All native local layers, including routing, sign flips and synthesis of large logical permutations, count against the integer budget T. Off-line classical specification of the circuit is allowed. No explicit work-storage device or model of the energetic cost of the controller is supplied.

## Work versus heat

The work credited to the gates is their cumulative **net mean energy decrease** at the fixed Hamiltonian, excluding energy exchanged with the replacement bath:

```math
W_t=\sum_{s=1}^{t}
\mathrm{Tr}\!\left[H(\rho_{s-1}-\widetilde\rho_s)\right].
```

In particular, a gate that increases the battery's energy makes a negative contribution; it cannot be omitted from the account. We use a stopping budget (one may apply any predetermined number of layers $`0\leq t\leq T`$):

```math
W^*(N,T,p)=\sup_{0\leq t\leq T,\;U_1,\ldots,U_t} W_t.
```

The empty circuit attains zero. This work measure differs from the initial-to-final energy drop because the latter also contains heat. No record of stochastic noise events is available. The bath's exchanges are not counted as gate work, and the model claims mean energy transfer, not deterministic work or a complete engine efficiency.

## Main theorem

Fix the integer dimension D. Define

```math
m=\min\{L_{\rm box},\,T,\,p^{-1}\},
\qquad p^{-1}=+\infty\quad\text{when }p=0.
```

There are constants $`0\lt c_D\leq C_D\lt\infty`$ and $`m_D`$, independent of the gap, noise strength, system size, time budget and seed location, such that for all admissible parameters with $`m\geq m_D`$,

```math
c_D\,\Delta\,m^{D/2}
\;\leq\;
W^*(N,T,p)
\;\leq\;
C_D\,\Delta\,m^{D/2}.
```

Equivalently, in this joint large-scale regime,

```math
W^*(N,T,p)=
\Theta_D\!\left(\Delta\sqrt{\min\{N,T^D,p^{-D}\}}\right).
```

This is an order law, not an exact finite-size expression or optimal prefactor. The upper bound applies to arbitrary allowed unitaries; the lower bound is attained by an explicit family of local circuits on the supplied spins.

The finite-volume scale $`L_{\rm box}`$ truncates the causal region, the layer budget truncates its linear reach, and the noise limits the useful linear propagation scale to order $`p^{-1}`$. The square root of the accessible volume reflects the norm of the sum of orthogonal single-site polarization observables, rather than a count of excited spins that can be harvested independently.

Under the same model, the optimum restricted to Clifford gate layers is exactly zero for all N, T, p. This is a separation from that restricted gate set, not a comparison with all classical control protocols.

- [All-unitary upper bound and Clifford obstruction](converse.md)
- [Local noise-robust rank-sorter construction](robust-rank-sorter.md)

## Fixed positive temperature is different

The diverging scale relies on the maximally mixed background. For comparison, replace both the background and each single-site replacement state by the same Gibbs state $`\gamma_\beta=e^{-\beta H_1}/\mathrm{Tr}(e^{-\beta H_1})`$, with $`H_1=\Delta(I-Z)/2`$ and fixed $`\beta>0`$, while retaining a pure ground-state seed and the gate-work convention. The relative entropy to the product Gibbs state is nonnegative, nonincreasing across each noise layer, and changes across a unitary layer by exactly $`\beta`$ times the battery energy change. Hence cumulative gate work in that **different** model obeys

```math
W_t\leq \beta^{-1}\mathrm{D}(\rho_0\Vert\gamma_\beta^{\otimes N})
=\beta^{-1}\ln(1+e^{-\beta\Delta}),
```

where $`\mathrm{D}`$ denotes quantum relative entropy. At fixed positive inverse temperature the right side is independent of volume. The present infinite-temperature result is not a finite-temperature crossover theorem.


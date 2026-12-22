# Noise-limited work in 30 milestones

This project-defined map follows the scientific story from a single purity defect to its attainable mean work under continuously noisy local control. It consists of exactly **12 background/preliminaries** and **18 narrative/innovation** milestones. The first phase builds the state, work, geometric and operator-function language. The second develops the localized-seed work law and then uses global parity to ask how much of the noiseless work survives transport on a line.

The single educational anchor is John Watrous's *Understanding Quantum Information and Computation*. The [Watrous bridge](WATROUS_BRIDGE.md) gives focused source pointers, notation and the missing steps from those foundations to this result. The canonical scientific pages give exact statements and proofs.

| Phase | Milestones | Role in the scientific story |
|---|---|---|
| Background/preliminaries | M01–M05 | State, energy, locality and noise model |
| Background/preliminaries | M06–M12 | Operator calculus, statistical representation and full operational question |
| Narrative/innovation | M13–M16 | Universal converse and the exact Clifford comparison |
| Narrative/innovation | M17–M21 | Rank compression, stability and the bounded-influence mechanism |
| Narrative/innovation | M22–M27 | Physical implementation, cumulative gate work and the matching law |
| Narrative/innovation | M28–M30 | Global parity, branching and the sharp work fraction |

## Phase I — background and preliminaries

### M01 Spin energy and polarization

**Central question.** Why does increasing a spin's Z polarization lower its mean energy?

**Understanding target.** Identify the ground and excited levels of an equal-gap spin and express the energy of a lattice as a constant minus half the gap times its total Z polarization.

**Prerequisites and story role.** None within this map.

**Conceptual connection.** Distinguish a polarization observable from a pure-state projector. This establishes the quantity that work extraction must increase.

**Canonical sources.** [model](../science/model.md) and [Watrous, §14.1](https://jhwatrous.github.io/UQIC.pdf#page=407).

### M02 The localized purity resource

**Central question.** What is supplied, and what is not supplied?

**Understanding target.** Write the density matrix for a ground-state seed surrounded by maximally mixed spins. Compare its initial polarization of one with the zero polarization of a full parity input.

**Prerequisites and story role.** [M01](#m01-spin-energy-and-polarization).

**Conceptual connection.** Both states have half their eigenvalues zero and the remaining half equal. Tracing out one spin removes the parity bias. There is no further pure workspace hidden in the background.

**Canonical sources.** [Model](../science/model.md), [parity input](../science/parity-work.md) and [Watrous, §9.4](https://jhwatrous.github.io/UQIC.pdf#page=281).

### M03 Gate work versus bath heat

**Central question.** What counts as extracted work when noise occurs between gate layers?

**Understanding target.** Distinguish energy transferred during a prescribed unitary gate from energy changed by a subsequent noise channel, including negative gate-energy contributions.

**Prerequisites and story role.** [M01](#m01-spin-energy-and-polarization), [M02](#m02-the-localized-purity-resource).

**Conceptual connection.** To determine gate work from the endpoint energy change, subtract the contribution of the bath.

**Canonical sources.** [model](../science/model.md), [converse](../science/converse.md) and [Watrous, §10.1](https://jhwatrous.github.io/UQIC.pdf#page=294).

### M04 Geometry and disjoint gate layers

**Central question.** What restricts the spread of the seed?

**Understanding target.** Describe the cubic lattice, disjoint gates, nearest-neighbor restriction and layer budget. A spin can interact with at most one other spin in a layer.

**Prerequisites and story role.** [M02](#m02-the-localized-purity-resource), [M03](#m03-gate-work-versus-bath-heat).

**Conceptual connection.** Relate each layer to the distance a signal can travel. Include routing and synthesis layers.

**Canonical sources.** [model](../science/model.md) and [Watrous, §3.1](https://jhwatrous.github.io/UQIC.pdf#page=69).

### M05 Independent depolarizing channels

**Central question.** What does each noise round do to a spin?

**Understanding target.** Read the local channel as a mixture of leaving the state unchanged and replacing it with the completely mixed state, and tensor it across all sites, including idle sites.

**Prerequisites and story role.** [M02](#m02-the-localized-purity-resource), [M04](#m04-geometry-and-disjoint-gate-layers).

**Conceptual connection.** The map is unital and erases polarization without introducing a new purity resource. Uniformly averaging the four Pauli conjugations realizes complete replacement. Mixing that average with the identity gives the prescribed replacement probability.

**Canonical sources.** [model](../science/model.md) and [Watrous, §§10.1–10.2](https://jhwatrous.github.io/UQIC.pdf#page=294).

### M06 Pauli products as operator coordinates

**Central question.** How can one follow the whole state without tracking every entry of its density matrix?

**Understanding target.** Expand an operator in products of I, X, Y and Z and identify the weight of a string as the count of its nonidentity factors.

**Prerequisites and story role.** [M02](#m02-the-localized-purity-resource), [M05](#m05-independent-depolarizing-channels).

**Conceptual connection.** A polarized one-spin term and a many-spin correlation are different Pauli coordinates, although both contribute to the global operator deviation.

**Canonical sources.** [model](../science/model.md), [converse](../science/converse.md) and [Watrous, §14.1](https://jhwatrous.github.io/UQIC.pdf#page=407).

### M07 Normalized Hilbert-Schmidt geometry

**Central question.** Why does a dimension-independent inner product matter?

**Understanding target.** Use the normalized trace inner product and norm to make every Pauli string unit length. Connect the coefficient sum of squares to Hilbert–Schmidt norm preservation under unitary conjugation.

**Prerequisites and story role.** [M06](#m06-pauli-products-as-operator-coordinates).

**Conceptual connection.** The initial deviation has exactly one unit-norm Pauli coefficient. Spreading it cannot inflate its norm under a unitary. Do not substitute trace distance or the spectral norm.

**Canonical sources.** [converse](../science/converse.md) and [Watrous, §14.1](https://jhwatrous.github.io/UQIC.pdf#page=407).

### M08 The noise multiplier

**Central question.** How does Pauli weight affect its survival?

**Understanding target.** Derive the multiplier for independent depolarization on a Pauli string, and see why the contraction on the traceless subspace is at most 1-p.

**Prerequisites and story role.** [M05](#m05-independent-depolarizing-channels), [M06](#m06-pauli-products-as-operator-coordinates), [M07](#m07-normalized-hilbert-schmidt-geometry).

**Conceptual connection.** Identity is unaffected, but the resource is a traceless deviation. This separates a fixed mixed baseline from the part that carries usable purity.

**Canonical sources.** [converse](../science/converse.md) and [Watrous, §10.2](https://jhwatrous.github.io/UQIC.pdf#page=312).

### M09 Adjoint order and observable evolution

**Central question.** Why can the inverse circuit be studied through a forward observable calculation?

**Understanding target.** Use the trace pairing to move a channel from the state to an observable and reverse a product of maps. Track where the noise appears in this reversed order.

**Prerequisites and story role.** [M03](#m03-gate-work-versus-bath-heat), [M05](#m05-independent-depolarizing-channels), [M07](#m07-normalized-hilbert-schmidt-geometry).

**Conceptual connection.** The adjoint of gates-then-noise is noise-then-adjoint-gates, not a freely rearrangeable sequence. This is the foundation for the later noisy construction.

**Canonical sources.** [constructive proof](../science/robust-rank-sorter.md) and [Watrous, §10.1](https://jhwatrous.github.io/UQIC.pdf#page=294).

### M10 Diagonal operators under uniform labels

**Central question.** What classical probability model describes a diagonal operator?

**Understanding target.** Represent diagonal observables as functions on binary basis labels with the uniform counting measure. Recognize normalized magnetization as a centered sum of independent fair signs.

**Prerequisites and story role.** [M06](#m06-pauli-products-as-operator-coordinates), [M07](#m07-normalized-hilbert-schmidt-geometry).

**Conceptual connection.** The counting measure is a mathematical inner product, not the physical input state. Its squared deviations and Fourier coefficients will control the circuit.

**Canonical sources.** [constructive proof](../science/robust-rank-sorter.md) and [Watrous, Chapter 9](https://jhwatrous.github.io/UQIC.pdf#page=261).

### M11 Conditional means and reversible labels

**Central question.** Why can information be ignored analytically without physical erasure?

**Understanding target.** Interpret equal-size conditional-mean bins and normalized partial trace as orthogonal averaging on an observable, while a reversible permutation retains all original basis labels.

**Prerequisites and story role.** [M09](#m09-adjoint-order-and-observable-evolution), [M10](#m10-diagonal-operators-under-uniform-labels).

**Conceptual connection.** Identify the retired bits. Explain why the observable calculation can average them out while the circuit keeps them on the battery.

**Canonical sources.** [constructive proof](../science/robust-rank-sorter.md) and [Watrous, §9.4](https://jhwatrous.github.io/UQIC.pdf#page=281).

### M12 The complete noisy control question

**Central question.** What are the exact input, operations, objective and resources in the optimization?

**Understanding target.** Combine the localized-purity input, every-layer depolarization, depth cap, spatial locality, no-extra-qubit restriction and cumulative net mean gate work into one operational model. Identify the different initial deviation and the fixed noise and depth scaling used for parity on a line.

**Prerequisites and story role.** [M01](#m01-spin-energy-and-polarization)–[M11](#m11-conditional-means-and-reversible-labels).

**Conceptual connection.** Separate finite-size, finite-time and finite-noise limits. State what would invalidate the theorem, such as hidden clean qubits, adaptive resets or switching to final-energy accounting.

**Canonical sources.** [Model](../science/model.md), [parity setting](../science/parity-work.md) and [Watrous, §10.1](https://jhwatrous.github.io/UQIC.pdf#page=294).

## Phase II — narrative and innovation

### M13 Exact cumulative-work identity

**Central question.** How does the polarization in intermediate states determine the total charged work?

**Understanding target.** Derive net gate work as the sum of pre-noise minus prior post-noise polarizations, and telescope after substituting the local depolarization relation. Treat zero surviving polarization directly at complete replacement.

**Prerequisites and story role.** [M03](#m03-gate-work-versus-bath-heat), [M05](#m05-independent-depolarizing-channels), [M12](#m12-the-complete-noisy-control-question).

**Conceptual connection.** The sum of pre-noise polarizations weighted by the replacement probability removes the bath contribution for either input.

**Canonical sources.** [converse](../science/converse.md).

### M14 The causal-volume bound

**Central question.** How many useful one-body Pauli coefficients can exist after s layers?

**Understanding target.** Show that support stays inside the seed's radius-s light cone and bound the sum of its one-body Z coefficients by Cauchy–Schwarz using the accessible volume and normalized deviation norm.

**Prerequisites and story role.** [M04](#m04-geometry-and-disjoint-gate-layers), [M06](#m06-pauli-products-as-operator-coordinates)–[M08](#m08-the-noise-multiplier), [M12](#m12-the-complete-noisy-control-question).

**Conceptual connection.** Combine the geometry and norm contraction to see why the maximum polarization is at most a square-root volume times an exponential decay.

**Canonical sources.** [converse](../science/converse.md).

### M15 Three competing work ceilings

**Central question.** How do the volume, time and noise caps appear together?

**Understanding target.** Insert the causal-polarization bound into the cumulative-work identity. Recognize a geometric sum for finite size, a truncated polynomial sum for short time and an exponentially damped sum for noise lifetime.

**Prerequisites and story role.** [M13](#m13-exact-cumulative-work-identity), [M14](#m14-the-causal-volume-bound).

**Conceptual connection.** The bound concerns all permitted unitaries and arbitrary stopping depth within the budget. Explain why the exponent is D/2 in the length scale.

**Canonical sources.** [converse](../science/converse.md).

### M16 Clifford rigidity

**Central question.** Why cannot Clifford gates exploit the accessible region in the same way?

**Understanding target.** Use the fact that a Clifford permutes signed Pauli strings. The single initial Pauli remains a scaled single Pauli, so positive total polarization never exceeds the scalar decay envelope.

**Prerequisites and story role.** [M06](#m06-pauli-products-as-operator-coordinates)–[M08](#m08-the-noise-multiplier), [M13](#m13-exact-cumulative-work-identity).

**Conceptual connection.** Turn that tighter envelope into nonpositive cumulative work, even when individual gates can transfer energy. The zero-length protocol attains zero for the local seed. Gathering parity starts from a different initial polarization.

**Canonical sources.** [converse](../science/converse.md) and [Watrous, §14.3](https://jhwatrous.github.io/UQIC.pdf#page=428).

### M17 Noiseless spectral rearrangement

**Central question.** How can redistribution of a fixed spectrum release work at all?

**Understanding target.** Explain the explicit three-spin example in the bridge and how assigning the positive spectrum to lower-energy basis labels decreases mean energy. General normalized magnetization of the favorable half is order one.

**Prerequisites and story role.** [M02](#m02-the-localized-purity-resource), [M10](#m10-diagonal-operators-under-uniform-labels), [M11](#m11-conditional-means-and-reversible-labels).

**Conceptual connection.** A global sorting construction suggests square-root work on a large volume, but implementation locality and interleaved noise have not yet been paid.

**Canonical sources.** [constructive proof](../science/robust-rank-sorter.md).

### M18 A tree of conditional-mean rank codes

**Central question.** How is global magnetization compressed into an ordered root bit?

**Understanding target.** Describe the dyadic blocks, equal-weight child sums and reversible sorting by conditional mean, retaining leading rank bits while keeping retired bits in the supplied battery.

**Prerequisites and story role.** [M10](#m10-diagonal-operators-under-uniform-labels), [M11](#m11-conditional-means-and-reversible-labels), [M17](#m17-noiseless-spectral-rearrangement).

**Conceptual connection.** Relate the retained code to a uniform table of conditional means. The inherited noiseless sorter replaces one global rank operation by small local merges.

**Canonical sources.** [constructive proof](../science/robust-rank-sorter.md) and [Watrous, §6.3](https://jhwatrous.github.io/UQIC.pdf#page=183).

### M19 Quantization error over many levels

**Central question.** Why does repeated rank binning not lose the entire signal?

**Understanding target.** Use conditional-mean orthogonality and subgaussian tails to understand per-level squared-error control with the chosen code widths. Connect centered independent child signals to the root's correlation with the ideal magnetization.

**Prerequisites and story role.** [M10](#m10-diagonal-operators-under-uniform-labels), [M11](#m11-conditional-means-and-reversible-labels), [M18](#m18-a-tree-of-conditional-mean-rank-codes).

**Conceptual connection.** A small enough sum of levelwise mean-square losses preserves a constant fraction of the order-one normalized signal. Width grows only logarithmically in tree height.

**Canonical sources.** [constructive proof](../science/robust-rank-sorter.md).

### M20 Walsh coefficients and noise stability

**Central question.** Which features of a diagonal code determine its noise sensitivity?

**Understanding target.** Express a rank-code function in orthogonal sign characters, identify the weight of each character and relate the sum of weighted squared coefficients to mean-square differences after bit flips.

**Prerequisites and story role.** [M08](#m08-the-noise-multiplier), [M10](#m10-diagonal-operators-under-uniform-labels), [M18](#m18-a-tree-of-conditional-mean-rank-codes).

**Conceptual connection.** The product depolarizing map is diagonal in this basis. Parseval connects repeated noise to one weighted coefficient sum rather than to a worst-case bit count.

**Canonical sources.** [constructive proof](../science/robust-rank-sorter.md) and [Watrous, §14.1](https://jhwatrous.github.io/UQIC.pdf#page=407).

### M21 Uniform influence of ordered subgaussian tables

**Central question.** How can the growing number of rank bits have bounded total influence?

**Understanding target.** Understand how monotonicity of clipped sorted values bounds differences under binary shifts, and how subgaussian tails permit removing the clipping. The bit-index contributions are summable.

**Prerequisites and story role.** [M19](#m19-quantization-error-over-many-levels), [M20](#m20-walsh-coefficients-and-noise-stability).

**Conceptual connection.** Recognize the crucial distinction between an arbitrary q-bit function and a rank-ordered subgaussian one. A width-independent influence bound eliminates a spurious logarithmic penalty.

**Canonical sources.** [constructive proof](../science/robust-rank-sorter.md).

### M22 Routing compressed labels on a lattice

**Central question.** How do small code registers meet without assuming nonlocal gates?

**Understanding target.** Explain nearest-neighbor SWAP routing inside each dyadic cube, including the recursive slice-permutation construction. Pay order-side-length routing depth at each scale.

**Prerequisites and story role.** [M04](#m04-geometry-and-disjoint-gate-layers), [M18](#m18-a-tree-of-conditional-mean-rank-codes).

**Conceptual connection.** Product noise commutes with equal-strength site permutations. Long transport of useful bits is exactly the noise interval controlled by the influence bound.

**Canonical sources.** [constructive proof](../science/robust-rank-sorter.md).

### M23 Synthesis on gathered wires

**Central question.** What happens during the rank permutations themselves?

**Understanding target.** Distinguish an abstract reversible rank permutation from its compiled local one-/two-qubit gates. Understand why a polynomial in tree height is a permissible depth expense for fixed dimension and code parameters.

**Prerequisites and story role.** [M04](#m04-geometry-and-disjoint-gate-layers), [M18](#m18-a-tree-of-conditional-mean-rank-codes), [M22](#m22-routing-compressed-labels-on-a-lattice).

**Conceptual connection.** Use a hybrid perturbation estimate during the small gathered computation. Counting only the ideal high-level permutation would underestimate both elapsed time and accumulated noise.

**Canonical sources.** [constructive proof](../science/robust-rank-sorter.md) and [Watrous, §6.3](https://jhwatrous.github.io/UQIC.pdf#page=183).

### M24 Combining routing and computation errors

**Central question.** How do errors from all the tree branches and levels stay bounded?

**Understanding target.** Follow the weighted centered child sums, normalized partial trace over obsolete labels, and separate perturbations for routing and synthesis. Sum contributions across the dyadic levels.

**Prerequisites and story role.** [M09](#m09-adjoint-order-and-observable-evolution), [M11](#m11-conditional-means-and-reversible-labels), [M19](#m19-quantization-error-over-many-levels), [M21](#m21-uniform-influence-of-ordered-subgaussian-tables)–[M23](#m23-synthesis-on-gathered-wires).

**Conceptual connection.** Causal routing costs grow geometrically while rank-computation costs grow polynomially in height. The resulting error is small at a sufficiently small constant fraction of the inverse noise length.

**Canonical sources.** [constructive proof](../science/robust-rank-sorter.md) and [Watrous, §9.4](https://jhwatrous.github.io/UQIC.pdf#page=281).

### M25 Reverse the sorter to spread one purity defect

**Central question.** Why does a forward compressed magnetization translate into physical polarization from the supplied seed?

**Understanding target.** Connect the retained root sign bit with the designated seed, then reverse the sorter and use the adjoint noise ordering to evaluate its output polarization. Root routing and sign convention are part of the gate implementation.

**Prerequisites and story role.** [M02](#m02-the-localized-purity-resource), [M09](#m09-adjoint-order-and-observable-evolution), [M18](#m18-a-tree-of-conditional-mean-rank-codes), [M24](#m24-combining-routing-and-computation-errors).

**Conceptual connection.** The physical circuit spreads the original seed's deviation to create many local polarization coefficients.

**Canonical sources.** [constructive proof](../science/robust-rank-sorter.md).

### M26 The net work of the attaining circuit

**Central question.** Can the noisy circuit's output polarization still pay for its unfavorable intermediate steps?

**Understanding target.** Use the causal bound to control the entire cumulative heat correction for the chosen active region and depth. Compare it with the positive final polarization signal.

**Prerequisites and story role.** [M13](#m13-exact-cumulative-work-identity)–[M15](#m15-three-competing-work-ceilings), [M24](#m24-combining-routing-and-computation-errors), [M25](#m25-reverse-the-sorter-to-spread-one-purity-defect).

**Conceptual connection.** When the product of noise strength and active side length is sufficiently small, the final polarization exceeds the worst possible correction by an amount of order the square root of active volume.

**Canonical sources.** [constructive proof](../science/robust-rank-sorter.md), [converse](../science/converse.md).

### M27 One matching spatiotemporal law

**Central question.** How do the upper and lower constructions meet?

**Understanding target.** Choose a dyadic side within constant factors of the available geometric, depth and noise lengths. Translate the active volume to the claimed asymptotic work order and state the joint regime.

**Prerequisites and story role.** [M15](#m15-three-competing-work-ceilings), [M16](#m16-clifford-rigidity), [M22](#m22-routing-compressed-labels-on-a-lattice)–[M26](#m26-the-net-work-of-the-attaining-circuit).

**Conceptual connection.** Explain why this order law leaves the prefactor open. Replacing the mixed background and the replacement state by a common positive-inverse-temperature Gibbs state gives a volume-independent free-energy ceiling.

**Canonical sources.** [model](../science/model.md), [converse](../science/converse.md), [constructive proof](../science/robust-rank-sorter.md).

### M28 Gathering a global parity

**Central question.** Why can a chain with the same spectrum as a local seed lose a finite share of its available work before the inverse sorter begins?

**Understanding target.** Trace the marks in the sixteen-spin gather. Sum 24 intermediate weights and include the last singleton to get 25 noise factors. For $`n=2^m`$ the corresponding exponent is $`n(m-1)/2+1`$. Derive the limit $`e^{-c/2}`$ at $`p=c/(nm)`$.

**Prerequisites and story role.** [M08](#m08-the-noise-multiplier), [M13](#m13-exact-cumulative-work-identity) and [M25](#m25-reverse-the-sorter-to-spread-one-purity-defect) connect noise exposure to usable work.

**Conceptual connection.** The surviving site supplies a weak seed. The sharper rank approximation loses a vanishing fraction of its work in this regime. The finite calculation tests the gathering cost, leaving arbitrary branching to the converse.

**Canonical sources.** [Gathering and sorting](../science/parity-work.md#attaining-the-limit), [worked example](WATROUS_BRIDGE.md#6-hide-the-same-spectrum-in-a-parity) and [four-spin gate-work check](../verification/README.md#a-global-parity-on-a-line).

### M29 Following weight through coherent branching

**Central question.** How can a circuit that never produces a singleton still incur the leading transport cost?

**Understanding target.** Condition on boundary Pauli errors and pull the independent interior errors back inside their strips. Couple incoming and outgoing squared Pauli coefficients within each gate sector. Follow spaced marks through the occupied gates and use backward cones to bound how early they can merge.

**Prerequisites and story role.** [M05](#m05-independent-depolarizing-channels)–[M08](#m08-the-noise-multiplier), [M14](#m14-the-causal-volume-bound) and [M28](#m28-gathering-a-global-parity) extend the geometric idea to a superposition of strings.

**Conceptual connection.** The coupling uses the coefficients after interference. A cap at the initial number of tracked marks still counts every surviving mark. Adding the bounds over disjoint intervals of time recovers the leading cost without giving the controller any error record.

**Canonical sources.** [Watrous, Pauli mixture in §10.2](https://jhwatrous.github.io/UQIC.pdf#page=312), [tracking surviving paths](../science/parity-work.md#tracking-squared-pauli-coefficients-in-one-strip) and [strip check](../verification/README.md#a-global-parity-on-a-line).

### M30 From spectral loss to the sharp work fraction

**Central question.** Why does the seed law give a work scale while the parity argument recovers an exact limiting fraction?

**Understanding target.** Compare root-mean-square magnetization with mean absolute magnetization. Explain how the capped weight controls loss of each fixed even moment, why conditional strip moments multiply and how Hölder's inequality approaches the absolute first moment after the large-chain limit.

**Prerequisites and story role.** [M13](#m13-exact-cumulative-work-identity)–[M15](#m15-three-competing-work-ceilings) and [M25](#m25-reverse-the-sorter-to-spread-one-purity-defect)–[M29](#m29-following-weight-through-coherent-branching) join the two work calculations.

**Conceptual connection.** The localized seed has a work scale set by accessible volume. For full parity at fixed $`c\gt0`$, the heat correction at depth $`\lfloor n\sqrt m\rfloor`$ is negligible compared with noiseless ergotropy. Gathering followed by inverse sorting attains the upper limit $`e^{-c/2}`$ for general local unitaries. Finite-size optimality remains a separate question.

**Canonical sources.** [Seed model](../science/model.md), [rank sorter](../science/robust-rank-sorter.md), [parity theorem](../science/parity-work.md) and [related work](../references/RELATED_WORK.md).

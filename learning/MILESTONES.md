# Project understanding map: 30 milestones

This project-defined map follows the scientific story from a single purity defect to its attainable mean work under continuously noisy local control. It consists of exactly **12 background/preliminaries** and **18 narrative/innovation** milestones. The first phase builds the state, work, geometric and operator-function language. The second phase establishes the converse, the robust constructive mechanism and the resulting joint resource law.

The single educational anchor is John Watrous's *The Theory of Quantum Information*. The [Watrous bridge](WATROUS_BRIDGE.md) gives focused source pointers, notation and the missing steps from those foundations to this result. The canonical scientific pages give exact statements and proofs.

| Phase | Milestones | Role in the scientific story |
|---|---|---|
| Background/preliminaries | M01–M05 | State, energy, locality and noise model |
| Background/preliminaries | M06–M12 | Operator calculus, statistical representation and full operational question |
| Narrative/innovation | M13–M16 | Universal converse and the exact Clifford comparison |
| Narrative/innovation | M17–M21 | Rank compression, stability and the bounded-influence mechanism |
| Narrative/innovation | M22–M27 | Physical implementation, cumulative gate work and the matching law |
| Narrative/innovation | M28–M30 | Scope, attribution, finite verification and synthesis |

## Phase I: background/preliminaries

### M01 Spin energy and polarization

**Central question.** Why does increasing a spin's Z polarization lower its mean energy?

**Understanding target.** Identify the ground and excited levels of an equal-gap spin and express the energy of a lattice as a constant minus half the gap times its total Z polarization.

**Prerequisites and story role.** None within this map.

**Conceptual connection.** Distinguish a polarization observable from a pure-state projector. This establishes the quantity that work extraction must increase.

**Canonical sources.** [model](../science/model.md); [Watrous, Chapter 1, mathematical preliminaries](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf).

### M02 The localized purity resource

**Central question.** What is supplied, and what is not supplied?

**Understanding target.** Describe the input (one ground-state pure spin and all others maximally mixed), its tensor-product density operator, and its initial total polarization of one.

**Prerequisites and story role.** [M01](#m01-spin-energy-and-polarization).

**Conceptual connection.** Explain why the global density operator has half its eigenvalues zero and why the other half are equal. There is no further pure workspace hidden in the background.

**Canonical sources.** [model](../science/model.md); [Watrous, Chapter 2, states and channels](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf).

### M03 Gate work versus bath heat

**Central question.** What counts as extracted work when noise occurs between gate layers?

**Understanding target.** Distinguish energy transferred during a prescribed unitary gate from energy changed by a subsequent noise channel, including negative gate-energy contributions.

**Prerequisites and story role.** [M01](#m01-spin-energy-and-polarization), [M02](#m02-the-localized-purity-resource).

**Conceptual connection.** A lower final energy does not determine total gate work in this setting; the bath contribution must not be silently counted.

**Canonical sources.** [model](../science/model.md); [converse](../science/converse.md); [Watrous, Chapter 2, states and channels](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf).

### M04 Geometry and disjoint gate layers

**Central question.** What restricts the spread of the seed?

**Understanding target.** Understand the fixed-dimensional cubic lattice, disjoint one-/two-site gates, nearest-neighbor restriction and total layer budget; a spin can interact with at most one other spin in a layer.

**Prerequisites and story role.** [M02](#m02-the-localized-purity-resource), [M03](#m03-gate-work-versus-bath-heat).

**Conceptual connection.** Connect layer count to causal distance rather than to the number of gates or the number of spins; count routing and synthesis layers.

**Canonical sources.** [model](../science/model.md); [Watrous, Chapter 1, mathematical preliminaries](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf).

### M05 Independent depolarizing channels

**Central question.** What does each noise round do to a spin?

**Understanding target.** Read the local channel as a mixture of leaving the state unchanged and replacing it with the completely mixed state, and tensor it across all sites, including idle sites.

**Prerequisites and story role.** [M02](#m02-the-localized-purity-resource), [M04](#m04-geometry-and-disjoint-gate-layers).

**Conceptual connection.** The map is unital and erases polarization without introducing a new purity resource. Replacement probability p is not an error amplitude or an abstract runtime parameter.

**Canonical sources.** [model](../science/model.md); [Watrous, Chapter 2, states and channels](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf).

### M06 Pauli products as operator coordinates

**Central question.** How can one follow the whole state without tracking every entry of its density matrix?

**Understanding target.** Expand an operator in products of I, X, Y and Z and identify the weight of a string as the count of its nonidentity factors.

**Prerequisites and story role.** [M02](#m02-the-localized-purity-resource), [M05](#m05-independent-depolarizing-channels).

**Conceptual connection.** A polarized one-spin term and a many-spin correlation are different Pauli coordinates, although both contribute to the global operator deviation.

**Canonical sources.** [model](../science/model.md); [converse](../science/converse.md); [Watrous, Chapter 4, unital channels and the Weyl/Pauli basis](https://cs.uwaterloo.ca/~watrous/TQI/TQI.4.pdf).

### M07 Normalized Hilbert–Schmidt geometry

**Central question.** Why does a dimension-independent inner product matter?

**Understanding target.** Use the normalized trace inner product and norm to make every Pauli string unit length. Connect the coefficient sum of squares to operator norm preservation under unitary conjugation.

**Prerequisites and story role.** [M06](#m06-pauli-products-as-operator-coordinates).

**Conceptual connection.** The initial deviation has exactly one unit-norm Pauli coefficient; spreading it cannot inflate its norm under a unitary. Do not substitute trace distance or the spectral norm.

**Canonical sources.** [converse](../science/converse.md); [Watrous, Chapter 1, mathematical preliminaries](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf).

### M08 The noise multiplier

**Central question.** How does Pauli weight affect its survival?

**Understanding target.** Derive the multiplier for independent depolarization on a Pauli string, and see why the contraction on the traceless subspace is at most 1-p.

**Prerequisites and story role.** [M05](#m05-independent-depolarizing-channels), [M06](#m06-pauli-products-as-operator-coordinates), [M07](#m07-normalized-hilbert-schmidt-geometry).

**Conceptual connection.** Identity is unaffected, but the resource is a traceless deviation; this separates a fixed mixed baseline from the part that carries usable purity.

**Canonical sources.** [converse](../science/converse.md); [Watrous, Chapter 4, unital channels and the Weyl/Pauli basis](https://cs.uwaterloo.ca/~watrous/TQI/TQI.4.pdf).

### M09 Adjoint order and observable evolution

**Central question.** Why can the inverse circuit be studied through a forward observable calculation?

**Understanding target.** Use the trace pairing to move a channel from the state to an observable and reverse a product of maps. Track where the noise appears in this reversed order.

**Prerequisites and story role.** [M03](#m03-gate-work-versus-bath-heat), [M05](#m05-independent-depolarizing-channels), [M07](#m07-normalized-hilbert-schmidt-geometry).

**Conceptual connection.** The adjoint of gates-then-noise is noise-then-adjoint-gates, not a freely rearrangeable sequence. This is the foundation for the later noisy construction.

**Canonical sources.** [constructive proof](../science/robust-rank-sorter.md); [Watrous, Chapter 1, mathematical preliminaries](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf).

### M10 Diagonal operators under uniform labels

**Central question.** What classical probability model describes a diagonal operator?

**Understanding target.** Represent diagonal observables as functions on binary basis labels with the uniform counting measure. Recognize normalized magnetization as a centered sum of independent fair signs.

**Prerequisites and story role.** [M06](#m06-pauli-products-as-operator-coordinates), [M07](#m07-normalized-hilbert-schmidt-geometry).

**Conceptual connection.** The counting measure is a mathematical inner product, not the physical input state. Its squared deviations and Fourier coefficients will control the circuit.

**Canonical sources.** [constructive proof](../science/robust-rank-sorter.md); [Watrous, Chapter 1, mathematical preliminaries](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf).

### M11 Conditional means and reversible labels

**Central question.** Why can information be ignored analytically without physical erasure?

**Understanding target.** Interpret equal-size conditional-mean bins and normalized partial trace as orthogonal averaging on an observable, while a reversible permutation retains all original basis labels.

**Prerequisites and story role.** [M09](#m09-adjoint-order-and-observable-evolution), [M10](#m10-diagonal-operators-under-uniform-labels).

**Conceptual connection.** Separate kept code bits from junk bits; a dropped term in an observable analysis is not a reset or a physical discard of a battery qubit.

**Canonical sources.** [constructive proof](../science/robust-rank-sorter.md); [Watrous, Chapter 2, states and channels](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf).

### M12 The complete noisy control question

**Central question.** What are the exact input, operations, objective and resources in the optimization?

**Understanding target.** Combine the localized-purity input, every-layer depolarization, depth cap, spatial locality, no-extra-qubit restriction and cumulative net mean gate work into one operational model.

**Prerequisites and story role.** [M01](#m01-spin-energy-and-polarization)–[M11](#m11-conditional-means-and-reversible-labels).

**Conceptual connection.** Separate finite-size, finite-time and finite-noise limits. State what would invalidate the theorem, such as hidden clean qubits, adaptive resets or switching to final-energy accounting.

**Canonical sources.** [model](../science/model.md); [Watrous, Chapter 2, states and channels](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf).

## Phase II: narrative/innovation

### M13 Exact cumulative-work identity

**Central question.** How does the polarization in intermediate states determine the total charged work?

**Understanding target.** Derive net gate work as the sum of pre-noise minus prior post-noise polarizations, and telescope after substituting the local depolarization relation. Treat zero surviving polarization directly at complete replacement.

**Prerequisites and story role.** [M03](#m03-gate-work-versus-bath-heat), [M05](#m05-independent-depolarizing-channels), [M12](#m12-the-complete-noisy-control-question).

**Conceptual connection.** Explain why the time integral of post-noise polarization is the correction to the endpoint energy; no term may be interpreted as free work from the bath.

**Canonical sources.** [converse](../science/converse.md); [Watrous, Chapter 2, states and channels](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf).

### M14 The causal-volume bound

**Central question.** How many useful one-body Pauli coefficients can exist after s layers?

**Understanding target.** Show that support stays inside the seed's radius-s light cone and bound the sum of its one-body Z coefficients by Cauchy–Schwarz using the accessible volume and normalized deviation norm.

**Prerequisites and story role.** [M04](#m04-geometry-and-disjoint-gate-layers), [M06](#m06-pauli-products-as-operator-coordinates)–[M08](#m08-the-noise-multiplier), [M12](#m12-the-complete-noisy-control-question).

**Conceptual connection.** Combine the geometry and norm contraction to see why the maximum polarization is at most a square-root volume times an exponential decay.

**Canonical sources.** [converse](../science/converse.md); [Watrous, Chapter 4, unital channels and the Weyl/Pauli basis](https://cs.uwaterloo.ca/~watrous/TQI/TQI.4.pdf).

### M15 Three competing work ceilings

**Central question.** How do the volume, time and noise caps appear together?

**Understanding target.** Insert the causal-polarization bound into the cumulative-work identity. Recognize a geometric sum for finite size, a truncated polynomial sum for short time and an exponentially damped sum for noise lifetime.

**Prerequisites and story role.** [M13](#m13-exact-cumulative-work-identity), [M14](#m14-the-causal-volume-bound).

**Conceptual connection.** The bound concerns all permitted unitaries and arbitrary stopping depth within the budget. Explain why the exponent is D/2 in the length scale.

**Canonical sources.** [converse](../science/converse.md); [Watrous, Chapter 4, unital channels and the Weyl/Pauli basis](https://cs.uwaterloo.ca/~watrous/TQI/TQI.4.pdf).

### M16 Clifford rigidity

**Central question.** Why cannot Clifford gates exploit the accessible region in the same way?

**Understanding target.** Use the fact that a Clifford permutes signed Pauli strings. The single initial Pauli remains a scaled single Pauli, so positive total polarization never exceeds the scalar decay envelope.

**Prerequisites and story role.** [M06](#m06-pauli-products-as-operator-coordinates)–[M08](#m08-the-noise-multiplier), [M13](#m13-exact-cumulative-work-identity).

**Conceptual connection.** Turn that tighter envelope into nonpositive cumulative work, even when individual gates can transfer energy. The zero-length protocol attains zero.

**Canonical sources.** [converse](../science/converse.md); [Watrous, Chapter 4, unital channels and the Weyl/Pauli basis](https://cs.uwaterloo.ca/~watrous/TQI/TQI.4.pdf).

### M17 Noiseless spectral rearrangement

**Central question.** How can redistribution of a fixed spectrum release work at all?

**Understanding target.** Explain the explicit three-spin example in the bridge and how assigning the positive spectrum to lower-energy basis labels decreases mean energy. General normalized magnetization of the favorable half is order one.

**Prerequisites and story role.** [M02](#m02-the-localized-purity-resource), [M10](#m10-diagonal-operators-under-uniform-labels), [M11](#m11-conditional-means-and-reversible-labels).

**Conceptual connection.** A global sorting construction suggests square-root work on a large volume, but implementation locality and interleaved noise have not yet been paid.

**Canonical sources.** [constructive proof](../science/robust-rank-sorter.md); [Watrous, Chapter 1, mathematical preliminaries](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf).

### M18 A tree of conditional-mean rank codes

**Central question.** How is global magnetization compressed into an ordered root bit?

**Understanding target.** Describe the dyadic blocks, equal-weight child sums and reversible sorting by conditional mean, retaining leading rank bits while keeping junk in the supplied battery.

**Prerequisites and story role.** [M10](#m10-diagonal-operators-under-uniform-labels), [M11](#m11-conditional-means-and-reversible-labels), [M17](#m17-noiseless-spectral-rearrangement).

**Conceptual connection.** Relate the retained code to a uniform table of conditional-means; the inherited noiseless sorter replaces one global rank operation by small local merges.

**Canonical sources.** [constructive proof](../science/robust-rank-sorter.md); [Watrous, Chapter 1, mathematical preliminaries](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf).

### M19 Quantization error over many levels

**Central question.** Why does repeated rank binning not lose the entire signal?

**Understanding target.** Use conditional-mean orthogonality and subgaussian tails to understand per-level squared-error control with the chosen code widths. Connect centered independent child signals to the root's correlation with the ideal magnetization.

**Prerequisites and story role.** [M10](#m10-diagonal-operators-under-uniform-labels), [M11](#m11-conditional-means-and-reversible-labels), [M18](#m18-a-tree-of-conditional-mean-rank-codes).

**Conceptual connection.** A small enough sum of levelwise mean-square losses preserves a constant fraction of the order-one normalized signal. Width grows only logarithmically in tree height.

**Canonical sources.** [constructive proof](../science/robust-rank-sorter.md); [Watrous, Chapter 1, mathematical preliminaries](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf).

### M20 Walsh coefficients and noise stability

**Central question.** Which features of a diagonal code determine its noise sensitivity?

**Understanding target.** Express a rank-code function in orthogonal sign characters, identify the weight of each character and relate the sum of weighted squared coefficients to mean-square differences after bit flips.

**Prerequisites and story role.** [M08](#m08-the-noise-multiplier), [M10](#m10-diagonal-operators-under-uniform-labels), [M18](#m18-a-tree-of-conditional-mean-rank-codes).

**Conceptual connection.** The product depolarizing map is diagonal in this basis. Parseval connects repeated noise to one weighted coefficient sum rather than to a worst-case bit count.

**Canonical sources.** [constructive proof](../science/robust-rank-sorter.md); [Watrous, Chapter 4, unital channels and the Weyl/Pauli basis](https://cs.uwaterloo.ca/~watrous/TQI/TQI.4.pdf).

### M21 Uniform influence of ordered subgaussian tables

**Central question.** How can the growing number of rank bits have bounded total influence?

**Understanding target.** Understand how monotonicity of clipped sorted values bounds differences under binary shifts, and how subgaussian tails permit removing the clipping. The bit-index contributions are summable.

**Prerequisites and story role.** [M19](#m19-quantization-error-over-many-levels), [M20](#m20-walsh-coefficients-and-noise-stability).

**Conceptual connection.** Recognize the crucial distinction between an arbitrary q-bit function and a rank-ordered subgaussian one; a width-independent influence bound eliminates a spurious logarithmic penalty.

**Canonical sources.** [constructive proof](../science/robust-rank-sorter.md); [Watrous, Chapter 1, mathematical preliminaries](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf).

### M22 Routing compressed labels on a lattice

**Central question.** How do small code registers meet without assuming nonlocal gates?

**Understanding target.** Explain nearest-neighbor SWAP routing inside each dyadic cube, including the recursive slice-permutation construction. Pay order-side-length routing depth at each scale.

**Prerequisites and story role.** [M04](#m04-geometry-and-disjoint-gate-layers), [M18](#m18-a-tree-of-conditional-mean-rank-codes).

**Conceptual connection.** Product noise commutes with equal-strength site permutations; long transport of useful bits is exactly the noise interval controlled by the influence bound.

**Canonical sources.** [constructive proof](../science/robust-rank-sorter.md); [Watrous, Chapter 2, states and channels](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf).

### M23 Synthesis on gathered wires

**Central question.** What happens during the rank permutations themselves?

**Understanding target.** Distinguish an abstract reversible rank permutation from its compiled local one-/two-qubit gates; understand why a polynomial in tree height is a permissible depth expense for fixed dimension and code parameters.

**Prerequisites and story role.** [M04](#m04-geometry-and-disjoint-gate-layers), [M18](#m18-a-tree-of-conditional-mean-rank-codes), [M22](#m22-routing-compressed-labels-on-a-lattice).

**Conceptual connection.** Use a hybrid perturbation estimate during the small gathered computation. Counting only the ideal high-level permutation would underestimate both elapsed time and accumulated noise.

**Canonical sources.** [constructive proof](../science/robust-rank-sorter.md); [Watrous, Chapter 1, mathematical preliminaries](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf).

### M24 Combining routing and computation errors

**Central question.** How do errors from all the tree branches and levels stay bounded?

**Understanding target.** Follow the weighted centered child sums, normalized partial trace over obsolete labels, and separate perturbations for routing and synthesis; sum contributions across the dyadic levels.

**Prerequisites and story role.** [M09](#m09-adjoint-order-and-observable-evolution), [M11](#m11-conditional-means-and-reversible-labels), [M19](#m19-quantization-error-over-many-levels), [M21](#m21-uniform-influence-of-ordered-subgaussian-tables)–[M23](#m23-synthesis-on-gathered-wires).

**Conceptual connection.** Causal routing costs grow geometrically while rank-computation costs grow polynomially in height. The resulting error is small at a sufficiently small constant fraction of the inverse noise length.

**Canonical sources.** [constructive proof](../science/robust-rank-sorter.md); [Watrous, Chapter 1, mathematical preliminaries](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf).

### M25 Reverse the sorter to spread one purity defect

**Central question.** Why does a forward compressed magnetization translate into physical polarization from the supplied seed?

**Understanding target.** Connect the retained root sign bit with the designated seed, then reverse the sorter and use the adjoint noise ordering to evaluate its output polarization. Root routing and sign convention are part of the gate implementation.

**Prerequisites and story role.** [M02](#m02-the-localized-purity-resource), [M09](#m09-adjoint-order-and-observable-evolution), [M18](#m18-a-tree-of-conditional-mean-rank-codes), [M24](#m24-combining-routing-and-computation-errors).

**Conceptual connection.** The physical circuit does not compress a supply of many pure spins; it spreads the original seed's deviation to create many local polarization coefficients.

**Canonical sources.** [constructive proof](../science/robust-rank-sorter.md); [Watrous, Chapter 2, states and channels](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf).

### M26 The net work of the attaining circuit

**Central question.** Can the noisy circuit's output polarization still pay for its unfavorable intermediate steps?

**Understanding target.** Use the causal bound to control the entire cumulative heat correction for the chosen active region and depth. Compare it with the positive final polarization signal.

**Prerequisites and story role.** [M13](#m13-exact-cumulative-work-identity)–[M15](#m15-three-competing-work-ceilings), [M24](#m24-combining-routing-and-computation-errors), [M25](#m25-reverse-the-sorter-to-spread-one-purity-defect).

**Conceptual connection.** Endpoint polarization alone is insufficient: after the correction is charged, a small enough constant noise length still yields square-root active-volume net work.

**Canonical sources.** [constructive proof](../science/robust-rank-sorter.md); [converse](../science/converse.md); [Watrous, Chapter 2, states and channels](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf).

### M27 One matching spatiotemporal law

**Central question.** How do the upper and lower constructions meet?

**Understanding target.** Choose a dyadic side within constant factors of the available geometric, depth and noise lengths; translate the active volume to the claimed asymptotic work order and state the joint regime.

**Prerequisites and story role.** [M15](#m15-three-competing-work-ceilings), [M16](#m16-clifford-rigidity), [M22](#m22-routing-compressed-labels-on-a-lattice)–[M26](#m26-the-net-work-of-the-attaining-circuit).

**Conceptual connection.** Understand that fixed dimension changes the exponent, not the existence of a noise cap; the result is a matching order law, not a universal numerical prefactor.

**Canonical sources.** [model](../science/model.md); [converse](../science/converse.md); [constructive proof](../science/robust-rank-sorter.md); [Watrous, Chapter 4, unital channels and the Weyl/Pauli basis](https://cs.uwaterloo.ca/~watrous/TQI/TQI.4.pdf).

### M28 Infinite-temperature meaning and finite-temperature contrast

**Central question.** What physical conclusions follow from this model, and what does not follow?

**Understanding target.** Differentiate the maximally mixed background from a fixed positive-inverse-temperature Gibbs background. Understand the contrasting free-energy bound under Gibbs-preserving noise and why no controller energetics or explicit work-storage mechanism is proved.

**Prerequisites and story role.** [M03](#m03-gate-work-versus-bath-heat), [M05](#m05-independent-depolarizing-channels), [M27](#m27-one-matching-spatiotemporal-law).

**Conceptual connection.** The unbounded-in-size/noise-limit scaling refers to the stated mean gate-energy accounting at infinite temperature; it is not an unqualified claim of extracting work from a thermal bath.

**Canonical sources.** [model](../science/model.md); [converse](../science/converse.md); [Watrous, Chapter 5, quantum relative entropy](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf).

### M29 Attribution and reproducibility

**Central question.** Which scientific ingredients were established before, and which checks test this work?

**Understanding target.** Distinguish the inherited noiseless rank sorter, the new interleaved-noise geometric work law and its noise-stability mechanism. Identify exactly what finite simulations verify and what requires the analytical proofs.

**Prerequisites and story role.** [M17](#m17-noiseless-spectral-rearrangement)–[M28](#m28-infinite-temperature-meaning-and-finite-temperature-contrast).

**Conceptual connection.** Reject both an attribution of the entire sorter to the new theorem and a claim that numerical examples prove an asymptotic converse. Read the related-work model comparisons with their limits.

**Canonical sources.** [related work](../references/RELATED_WORK.md); [verification](../verification/README.md).

### M30 The complete scientific story

**Central question.** What resource does a single pure spin actually unlock in the stated noisy lattice?

**Understanding target.** Integrate input purity, local propagation, Pauli contraction, exact energy accounting, the Clifford obstruction, noisy rank compression and the matching asymptotic upper/lower scaling into one coherent explanation.

**Prerequisites and story role.** [M01](#m01-spin-energy-and-polarization)–[M29](#m29-attribution-and-reproducibility).

**Conceptual connection.** State the target law and the assumptions sustaining it, compare geometry/time/noise regimes and explain the scope boundary without claiming a complete engine or deterministic work yield.

**Canonical sources.** [model](../science/model.md); [converse](../science/converse.md); [constructive proof](../science/robust-rank-sorter.md); [related work](../references/RELATED_WORK.md); [verification](../verification/README.md).


# Learning route

A single pure spin and a chain with full parity bias have the same density
matrix spectrum. Only the first input has any local polarization. How much
work can gates recover in each case when noise follows every layer?

Use John Watrous's [*Understanding Quantum Information and Computation*](https://jhwatrous.github.io/UQIC.pdf)
for the state, channel and circuit background. The [Watrous bridge](WATROUS_BRIDGE.md)
connects those ideas to both work problems.

| Question | Where to start |
|---|---|
| How are work, heat and noise defined? | [Model](../science/model.md) and [30 milestones](MILESTONES.md), M01–M12 |
| How far can a local seed spread? | [Causal bound](../science/converse.md), M13–M16 |
| How can a circuit turn one pure spin into many small biases? | [Robust rank sorter](../science/robust-rank-sorter.md), M17–M27 |
| Why does global parity lose a definite fraction of its work on a line? | [Parity work](../science/parity-work.md), M28–M30 |
| Which ingredients come from previous work? | [Related work](../references/RELATED_WORK.md) |
| Which statements can be checked on small instances? | [Verification guide](../verification/README.md) |

The first 12 milestones develop the input, geometry and operator tools.
The next 18 build the localized-seed work law and explain why a sharp
parity bound requires information about the spectrum beyond its second moment.

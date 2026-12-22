# Noise-Limited Work Extraction

**How far can one pure spin unlock work in a noisy quantum lattice?** A ground-state spin surrounded by maximally mixed equal-gap spins is a localized resource. Collective reversible control can redistribute its purity to reduce the mean energy of many spins, but the circuit must propagate that resource before noise destroys it.

Consider a fixed spatial dimension $`D`$, a cubic box of $`N=L_{\mathrm{box}}^D`$ spins and a single supplied ground-state spin, all other spins initially maximally mixed. Each layer of disjoint one-spin or nearest-neighbor two-spin unitary gates is followed by independent single-spin depolarization of strength $`p`$, including on idle sites. Work means **net mean energy decrease caused by the gates**, not by the noise.

The optimal cumulative mean gate work, allowing at most $`T`$ layers, obeys the matching law

```math
W^*(N,T,p)=\Theta_D\!\left(\Delta\sqrt{\min\{N,T^D,p^{-D}\}}\right).
```

Here $`\Delta>0`$ is the energy gap and the order holds as $`\min\{L_{\mathrm{box}},T,p^{-1}\}\to\infty`$ for fixed $`D`$ (interpret inverse noise as infinite when $`p=0`$). Constants may depend on spatial dimension. This is a scaling law, not the exact optimum at small finite parameters.

| Limiting resource | Optimal work scale |
| --- | --- |
| Finite box | $`\Delta\sqrt N`$ |
| Time budget | $`\Delta T^{D/2}`$ |
| Persistent noise | $`\Delta p^{-D/2}`$ |

The converse applies to arbitrary allowed unitaries. A constructive circuit attains the scale using only the supplied spins, without measurements, resets or additional workspace. It reverses a local reversible rank-compression circuit. The new ingredient is a bound on the sensitivity of monotone compressed rank codes to noise, independent of their bit width. This makes a ballistic-depth construction possible even with depolarization after every native layer.

**For this localized input, Clifford-only control cannot extract positive net gate work**, even with unrestricted depth. A single Pauli deviation remains a single attenuated Pauli under Clifford control. The unrestricted circuit can distribute its overlap over many local energy observables.

## What if the same purity is hidden in a parity?

One pure spin and the state $`2^{-n}(I+Z^{\otimes n})`$ have the same spectrum. In the parity state every proper subset is maximally mixed. How much work survives the time spent making that bias visible?

On an open line of $`n=2^m`$ spins, fix $`c\gt0`$, replace each spin independently with probability $`c/(nm)`$ after every layer, and allow $`\lfloor n\sqrt m\rfloor`$ layers. The [optimal fraction of noiseless ergotropy](science/parity-work.md) converges to **$`e^{-c/2}`$**. A linear-depth circuit attains it.

[Non-Clifford Work Extraction](https://github.com/GoGoKo699/Non-Clifford-Work-Extraction) supplies the parity benchmark, exact gathering cost and reversible rank construction. Here the noisy circuit analysis and a bound on every fixed even moment show why coherent branching cannot improve the limiting fraction. The native T gate budget in the companion problem is separate.

## Read the science

| Question | Scientific account |
| --- | --- |
| What input, controls and work are counted? | [Model and theorem](science/model.md) |
| Why is a growing causal region insufficient without a surviving purity signal? | [All-unitary converse and Clifford limit](science/converse.md) |
| How does a circuit attain the scale under noise? | [Robust rank sorter](science/robust-rank-sorter.md) |
| Can branching avoid the cost of gathering a parity? | [Sharp work limit on the line](science/parity-work.md) |
| How does this relate to earlier work? | [Related work](references/RELATED_WORK.md) |

## Learn the project

Start with the [learning guide](learning/README.md), then follow the [30 milestones](learning/MILESTONES.md).

## Reproduce the finite checks

```bash
python -m pip install numpy
python verification/check_noise_limited_work.py
python verification/check_parity_work.py
```

See the [verification guide](verification/README.md) for the checks and their limits.

## Scope

The bath model is infinite-temperature replacement noise. The work quantity is ideal mean energy transfer through unitary gate controls, with every negative gate contribution included. There is no explicit work-storage system or controller efficiency estimate, and no deterministic work or practical device-performance claim. At fixed positive temperature, replacing **both** the background and bath by the corresponding Gibbs state instead gives a finite free-energy bound from the single purity defect. See the [model](science/model.md).

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).


# Path-State-Dependent Aging-Direction Sensitivity in CMOS NOR2 Chains

Research data and reproducibility materials accompanying the IEEE Access publication (2026).

**Maohan Sun — First and Corresponding Author**

[Published Article](https://doi.org/10.1109/ACCESS.2026.3753436) |
[IEEE DataPort](https://doi.org/10.21227/f9f2-9s58)

## Research Overview

This study investigates how circuit path states affect the relative delay sensitivity to nMOS and pMOS threshold-voltage perturbations in CMOS NOR2 gate chains.

Transistor-level SPICE simulations are used to examine the effects of circuit configuration, chain length, and transistor-stack position on aging-direction sensitivity.

## Key Findings

- The dominant side of delay degradation can change with circuit path states and chain length.
- The proposed stage-level model correctly predicts the dominant aging direction in 316 of 320 held-out cases.
- Cross-simulator verification supports the numerical consistency of the reported results.

## Research Methodology

1. Transistor-level CMOS circuit modeling.
2. Controlled threshold-voltage perturbations.
3. Propagation-delay extraction and sensitivity analysis.
4. Stage-level predictive modeling.
5. Independent numerical verification and cross-simulator comparison.

## Data and Reproducibility

The archived reproducibility materials are available through IEEE DataPort:

**DOI: [10.21227/f9f2-9s58](https://doi.org/10.21227/f9f2-9s58)**

The archive includes SPICE netlists, simulation scripts, verification programs, and numerical results for selected test conditions.

The original archived materials and accompanying documentation should be consulted for the simulation environment, model requirements, and execution procedures.

This GitHub repository currently serves as an index to the published article and its archived research materials.

## Scope and Limitations

The threshold-voltage perturbations are controlled numerical probes. They are not calibrated predictions of physical BTI degradation or device lifetime.

## Related Research

**Characterization-History Dependence of Threshold-Voltage Sensitivity in NOR2 Gate Chains**

[Open Data and Reproducibility Materials](https://doi.org/10.5281/zenodo.23911543)

**GF180MCU Ring-Oscillator Test Chip**

[Source Code and Technical Documentation](https://github.com/maohansun/-tt-gf180-ro-aging)

## Citation

Path-State-Dependent Aging-Direction Sensitivity in CMOS NOR2 Chains. IEEE Access, 2026.

DOI: 10.1109/ACCESS.2026.3753436

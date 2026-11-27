
# Path-State-Dependent Aging-Direction Sensitivity in CMOS NOR2 Chains

**IEEE Access, 2026**

Maohan Sun, Jinghua Sun, and Tianrun Wang

Maohan Sun — First and Corresponding Author

[Published Article](https://doi.org/10.1109/ACCESS.2026.3753436) |
[IEEE DataPort](https://doi.org/10.21227/f9f2-9s58) |
[Research Data](NOR2_Supplementary_Data_FINAL7_SUBMISSION_CLEAN/) |
[Source Code and Netlists](SCI1_Reproducibility/) |
[Reproduction Guide](SCI1_Reproducibility/selected_domain/README_REPRODUCE.md)

## Research Overview

This study investigates how circuit path states affect the relative delay sensitivity to nMOS and pMOS threshold-voltage perturbations in CMOS NOR2 gate chains.

Transistor-level SPICE simulations examine the effects of circuit configuration, chain length, and transistor-stack position on aging-direction sensitivity.

## Key Findings

- The dominant side of delay degradation can change with circuit path states and chain length.
- The stage-level model correctly predicts the dominant aging direction in 316 of 320 held-out cases.
- Cross-simulator verification supports the numerical consistency of the reported results.

## Repository Contents

| Resource | Contents |
|---|---|
| [Research Dataset](NOR2_Supplementary_Data_FINAL7_SUBMISSION_CLEAN/) | 41 scientific CSV files, data index, column dictionary, and original documentation |
| [Selected-Domain Reproduction](SCI1_Reproducibility/selected_domain/) | 198 original SPICE input decks covering 66 selected path points |
| [Python Simulation Tools](SCI1_Reproducibility/selected_domain/tools/) | Original simulation and model-preparation programs |
| [Supplementary Evidence](SCI1_Reproducibility/derived_evidence/) | Calibration, multicycle verification, analysis scripts, and numerical evidence |
| [Reproducibility Documentation](SCI1_Reproducibility/README.md) | File provenance, integrity verification, and reproduction scope |

## Reproducing the Results

The IEEE DataPort archive contains the numerical data underlying the manuscript figures, tables, and supplementary analyses.

The accompanying source-code package provides original SPICE netlists and Python tools for selected-domain numerical reproduction.

### Requirements

- Python 3.6 or later
- ngspice-46
- Appropriate PTM 45 nm and 65 nm model libraries

Third-party PTM model libraries must be obtained separately.

### Source Deck Verification

```bash
cd SCI1_Reproducibility/selected_domain
python tools/verify_source_decks.py
```

For model preparation, portable netlist generation, and simulation execution, follow the original [reproduction instructions](SCI1_Reproducibility/selected_domain/README_REPRODUCE.md).

SHA-256 manifests are retained to support file-integrity verification.

## Scope and Limitations

The selected-domain reproduction package covers 66 author-selected path points rather than every simulation reported in the article.

Threshold-voltage perturbations represent controlled numerical probes, not silicon-calibrated predictions of physical BTI degradation or device lifetime.

## Related Research

- [Characterization-History Dependence of Threshold-Voltage Sensitivity in NOR2 Gate Chains](https://github.com/maohansun/nor2-history-sensitivity)
- [GF180MCU Ring-Oscillator Test Chip](https://github.com/maohansun/-tt-gf180-ro-aging)

## Citation

Sun, M., Sun, J., and Wang, T. (2026).
Path-State-Dependent Aging-Direction Sensitivity in CMOS NOR2 Chains.
IEEE Access.

DOI: 10.1109/ACCESS.2026.3753436

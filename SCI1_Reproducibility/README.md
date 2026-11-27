# SCI1 selected-domain reproducibility materials

Original author-side source decks, simulation runner, and derived evidence for **Path-State-Dependent Aging-Direction Sensitivity in CMOS NOR2 Chains** (IEEE Access, 2026).

- Article: https://doi.org/10.1109/ACCESS.2026.3753436
- Numerical data: https://doi.org/10.21227/f9f2-9s58 (also in the repository's DataPort dataset directory).
- [Selected-domain reproduction instructions](selected_domain/README_REPRODUCE.md)
- [Original supplementary evidence instructions](derived_evidence/README.txt)

## Contents and provenance

`selected_domain/` is the unpacked original `V2_REPRODUCIBILITY_PACKAGE.zip`: 198 original SPICE input decks for 66 author-selected path points, five Python tools, frozen selection and reference results. All original files, including its SHA-256 manifest, are unchanged. The original nested ZIP SHA-256 is `3c0c518e23cd3118aa3d865bd1cc630e153eb6e49580f371b022b4deb19e250b`.

`derived_evidence/` contains original S15/S16 and R2.3 scripts, inputs, outputs and multicycle evidence. Its `SHA256SUMS.txt` is a newly derived subset of the original release manifest, retaining the hashes for the 11 included original files. `ORIGINAL_RELEASE_SHA256SUMS.txt` preserves the full original manifest for provenance only; it is not a manifest for this GitHub directory. The submitted supplementary DOCX is not reproduced here, and the nested ZIP is represented by its extracted contents. The source outer ZIP SHA-256 is `d45e85139cefb9ebd02c7fbcf621de9fd00a12679b0e4604f7d79136b92780a3`.

## Quick integrity check

From `selected_domain/` run `python tools/verify_source_decks.py`. On a Unix-like system, run `sha256sum -c SHA256SUMS.txt` separately in `selected_domain/` and `derived_evidence/`.

Follow the original reproduction instructions for model preparation, portable deck generation and simulator execution. Python 3.6+ and ngspice-46 are specified by the original package. Third-party PTM models must be obtained separately; no commercial simulator or PTM model library is redistributed.

## Scope

The selected-domain package covers 66 author-selected path points and 198 source decks, not every registered simulation input or every figure. Original source decks contain author-machine paths and must be rebound using the provided portable preparation tools. The archive documents author-side verification, not independent third-party reproduction or silicon-calibrated BTI lifetime prediction.

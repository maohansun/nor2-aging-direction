# NOR2 selected-domain reproducibility package

**Scope:** Manuscript `Access-2026-49004`, the 66 author-selected path points (132 registered directional edge responses, including eight identical main-map/8-ns-L0S0 tPHL pairs, i.e. 124 non-duplicate edge responses), 198 archived simulator-input decks (fresh/nMOS-only/pMOS-only), and S0/S1/S2 numerical refinement. This is **not** executable coverage of all 4,850 registered inputs or all figures and transfer campaigns.

**Status:** The 198 source decks and the model-regeneration procedure were verified against the official PTM downloads, and a clean-directory S0 pilot (3 points, 9 decks, 6 edges) passed on the authors' machine. No independent third-party execution has been performed; this package therefore documents an author-side reproduction, not an independent one. No silicon-aging model or HSPICE executable is included.

## Contents

- `source_decks/`: 198 **byte-identical original** source decks with their original absolute author-machine `.include` paths; use for provenance, not directly on another machine.
- `selection_frozen_original.csv`: the frozen 66-point selection and 198 source SHA256 values (original selection SHA256 `70f90cb054968e8694a8e982f2c539369abac45113ccfe1739b8b1d1611ba99d`).
- `model_reconstruction_spec.json`: the two required frozen fresh-card hashes and **only** the numeric VTH0 patches (20 modified model cards) and fresh-shaper model-name patches (2 files); no third-party PTM contents.
- `model_reference_mapping.json`: maps absolute original `.include` paths to expected locally recreated files and SHA256 hashes.
- `tools/regenerate_ptm_models.py`: local model regeneration, strict fail-closed SHA checks (2 originals + 22 generated files).
- `tools/prepare_portable_runtime.py`: SHA-validates all 198 source decks, replaces **only** the `.include` paths in portable copies, and creates a rebased selection file plus the original Step-2 runner with just the selection-SHA literal updated. Source and portable deck hashes are both recorded. Portably rebound decks are **NOT** byte-identical to the archived source decks; their difference is explicitly tracked.
- `tools/nor2_r1_step2_ORIGINAL.py`: original selected-domain ngspice-46 A/B simulator runner. The program reads a `.measure`-printed A run and full-precision B RAW crossings, retains RAW SHA256 and deletes RAW unless `--keep-raw` is used.
- `expected_selected_results/`: author-audited selected-domain numerical results. They are source/evidence references, not a third-party execution receipt.

## Requirements and licenses

- Python 3.6 or later; standard library only.
- ngspice-46. The author Step-2 logs showed runtime **SPARSE 1.3** as the direct linear solver; the binary was compiled with KLU support but the Step-2 run **did not use KLU**. EQCC's separately registered `ngspice-46-KLU` records are a different campaign.
- The two fresh base cards are derived from the official PTM downloads, which the reader obtains directly from the PTM project page (https://mec.umn.edu/ptm, University of Minnesota; previously ptm.asu.edu): "45nm PTM — HP" (`45nm_HP.pm`) and "65nm PTM — model" (`65nm_bulk.pm`). Download the files themselves (do not copy text from a browser preview).
  - `45nm_HP.pm` SHA256: `c9ed2e513523c57a76912a35b2860cb85e4aaa3402b69757d84efa9cc2fb8410` (11,225 bytes).
  - `65nm_bulk.pm` SHA256: `80ad3c0ea55ff0eaf345fe382b89c78ff2770f7eff8dfac4082a801c78b59e86` (9,932 bytes).
- The frozen base cards differ from these downloads **only by whitespace in the two `+vth0` lines** (`+vth0    =` → `+vth0 =`); all parameter values are identical. `tools/prepare_fresh_from_official_ptm.py` applies exactly this normalization and verifies the results against the frozen bases:
  - PTM45 fresh SHA256: `2c3578e3f3357dee3819d8fd90124e0f6ee6064e3a3b2f2f456898bd7befe890`.
  - PTM65 fresh SHA256: `951e5f68d6ab774be0874d5380f752eeb4a61e1ff7826896c8a81979d513f625`.
- If a download hash differs (e.g., the PTM site later revises a file), the script **stops**; do not substitute other model cards. The PTM page states no redistribution terms, so no PTM content is included in this package.
- Third-party PTM model cards, locally regenerated derivative model cards, private raw traces, commercial PrimeSim HSPICE, and confidential/licensed material are **NOT** distributed here.

## Local preflight (no simulation)

Run from the unpacked package directory:

```bash
python3 tools/verify_source_decks.py
python3 tools/prepare_fresh_from_official_ptm.py \
    --ptm45-official /PATH/TO/45nm_HP.pm \
    --ptm65-official /PATH/TO/65nm_bulk.pm \
    --output-dir ./fresh_from_official
python3 tools/regenerate_ptm_models.py \
    --ptm45 ./fresh_from_official/PTM45_fresh.lib \
    --ptm65 ./fresh_from_official/PTM65_fresh.lib \
    --output-dir ./models_generated
python3 tools/prepare_portable_runtime.py \
    --models ./models_generated \
    --out-dir ./runtime_portable
python3 runtime_portable/nor2_r1_step2_PORTABLE.py verify \
    --selection ./runtime_portable/selection_portable.csv \
    --out-root ./check_outputs
```

All five commands must pass before any simulator run. Each script stops on hash mismatch. `runtime_portable/` embeds paths to the local `models_generated/` and should **not** be relocated without regenerating it. The portable runner and rebased selection are derived rather than original, and their corresponding SHA256s are reported in `PORTABLE_STAGING_RECEIPT.json`.

## Simulator execution (optional)

Start with the S0 pilot:

```bash
python3 runtime_portable/nor2_r1_step2_PORTABLE.py pilot \
    --selection ./runtime_portable/selection_portable.csv \
    --out-root ./sim_output \
    --ngspice /PATH/TO/ngspice \
    --authorized-by external_independent_reproduction \
    --jobs 2
```

If the pilot meets the original S0 replay gates, the larger 594-job selected-domain run may be attempted:

```bash
python3 runtime_portable/nor2_r1_step2_PORTABLE.py run \
    --selection ./runtime_portable/selection_portable.csv \
    --out-root ./sim_output \
    --ngspice /PATH/TO/ngspice \
    --authorized-by external_independent_reproduction \
    --jobs 2
```

The runner's built-in summary reports the upper-middle value for even-sized groups; Supplementary Table S14 reports the **conventional** median (mean of the two middle values). Apply the frozen class rule: 2-ns main-map labels use the **printed** `.measure` difference and closed band B; 8-ns labels use the archived full-precision rule. S0 must pass for an edge before that edge participates in S1/S2 stability testing; if >5% S0 fails, fail-closed. S0 is the F198 replay gate; S1 and S2 are tolerance/max-step *sensitivity* checks, not independent proofs of mathematical convergence.

**Scope and non-independence:** 198 decks correspond to 66 selected points, with 132 recorded edge responses. Eight main-map/8-ns L0S0 tPHL pairs share identical Ddir under S0/S1/S2 and are not additional independent validation. The subset contains 51 near-zero **edge records** (one per preselected near-zero point), not 102.

## Integrity checks

1. `sha256sum -c SHA256SUMS.txt` verifies every file in this package; no PTM model-card content is included.
2. Model regeneration must reproduce all 24 pinned model-card hashes (2 fresh and 22 generated files) before any simulation.
3. A simulator run by a third party with a documented ngspice installation would constitute an independent numerical reproduction; the authors' own runs do not.

The originally posted 44-file DataPort numerical archive (DOI `10.21227/f9f2-9s58`) is unchanged. This source package is separate from it.

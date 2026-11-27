Supplementary ZIP for "Path-State-Dependent Aging-Direction Sensitivity in CMOS NOR2 Chains"
(IEEE Access resubmission, Access-2026-49004)

1. Scope
The numerical dataset deposited under DOI 10.21227/f9f2-9s58 (44 files) is unchanged and is
not duplicated here. This ZIP contains the Supplementary Material document and the derived
evidence registered in Supplementary Table S17. SHA256SUMS.txt lists every file in this ZIP;
verify with:  sha256sum -c SHA256SUMS.txt

2. Derived evidence (Supplementary Table S17)
Table S14  66-point reproducibility package (198 original state decks, runner, verification
           scripts and a per-deck SHA-256 manifest). Third-party PTM model cards are not
           redistributed; the package describes how to regenerate them from the public PTM files.
Table S15  build_S15_single_chain_calibration.py -> S15_single_chain_calibration.csv (28 rows).
           Inputs: M2_STAGE_DJ.csv, M2_STAGE_DJ_DECIMAL_AUDIT.csv (included) and
           S5_campaign_endpoint_Ddir_700.csv from the deposited archive (or the archive ZIP itself).
           python3 build_S15_single_chain_calibration.py M2_STAGE_DJ.csv \
               M2_STAGE_DJ_DECIMAL_AUDIT.csv S5_campaign_endpoint_Ddir_700.csv
Table S16  nor2_m4_cycle_pilot.py is the runner that was executed on the authors' machine; it is
           kept byte-for-byte as an execution record (SHA-256 registered in Table S17). Its
           absolute deck and ngspice paths refer to that machine; the 30 decks it uses are among
           the 198 decks of the Table S14 package, so a re-run requires editing those paths.
           NOR2_M4_CYCLE_20261023T021911Z_EVIDENCE.tar.gz holds the variant decks, logs, manifest
           and per-cycle values it produced.
           python3 build_S16_multicycle_check.py NOR2_M4_CYCLE_20261023T021911Z_EVIDENCE.tar.gz
           regenerates S16_multicycle_check.csv (20 rows) without simulation.
R2.3       derive_R2_3_increment_ratios_135.py -> derived_R2_3_increment_ratios_135.csv.

Both build scripts use the Python 3.6+ standard library only and stop if any input SHA-256
differs from the pinned value.

3. Classification note for Table S16
Cycles 2-5 are classified from printed .measure values with B = max(0.0005 ps, Q_DDIR).
The cycle-1 class is the frozen archived class. For 8-ns records this is the full-precision
archived D_dir classified with B = 0.0005 ps; it can therefore differ from the printed-value
class stored by the runner in M4_SUMMARY.json (P08 tPHL: printed -0.001 ps is unresolved,
archived -0.0014 ps is nMOS-dominant). Table S16 and S16_multicycle_check.csv use the frozen class.

4. Limits
All results are circuit simulations with static threshold probes. Equality of cycles 2-5 holds
at the printed .measure precision for the ten selected path points only. The author-side
package check is not an independent third-party reproduction.

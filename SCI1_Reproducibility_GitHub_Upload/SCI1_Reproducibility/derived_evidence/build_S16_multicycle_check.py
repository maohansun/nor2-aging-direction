#!/usr/bin/env python3
"""Build S16_multicycle_check.csv (Supplementary Table S16) from the M4 evidence archive.

Input : NOR2_M4_CYCLE_20261023T021911Z_EVIDENCE.tar.gz (SHA-256 pinned below), produced by
        nor2_m4_cycle_pilot.py. No simulator is called; Python 3.6+ standard library only.
Rules : D_dir and the cycle-2..5 classes are taken from the printed .measure values in
        M4_CYCLE_VALUES.csv (B = max(0.0005 ps, Q_DDIR)). The cycle-1 class is the frozen
        archived class: for 2-ns main-map records it equals the printed-value class (the
        cycle-1 gate requires exact equality); for 8-ns records it is the full-precision
        archived D_dir in M4_MANIFEST.json classified with B = 0.0005 ps.
Usage : python3 build_S16_multicycle_check.py EVIDENCE.tar.gz [OUTPUT.csv]
"""
import csv, hashlib, io, json, sys, tarfile
from decimal import Decimal

PIN = "b72da8aea1292be3f972ed5d25d32f9d414e46e3e488812bbf3c9a8c5521ade4"
FIELDS = ["point", "acquisition_family", "topology", "technology", "VDD_V", "temperature_C", "N", "edge",
          "Ddir_cycle1_ps", "Ddir_cycle2_ps", "Ddir_cycle3_ps", "Ddir_cycle4_ps", "Ddir_cycle5_ps",
          "max_absolute_delta_cycles2to5_ps", "frozen_cycle1_class", "cycle2_class", "cycle3_class",
          "cycle4_class", "cycle5_class", "cycle1_to2_class_changed", "note"]


def stop(msg):
    sys.exit("STOP: " + msg)


def classify(d, b):
    return "pMOS" if d > b else ("nMOS" if d < -b else "unresolved")


def main(tar_path, out_path):
    with open(tar_path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != PIN:
            stop("evidence archive SHA-256 mismatch")
    with tarfile.open(tar_path) as t:
        def member(suffix):
            name = next(n for n in t.getnames() if n.endswith(suffix))
            return t.extractfile(name).read().decode("utf-8")
        values = list(csv.DictReader(io.StringIO(member("M4_CYCLE_VALUES.csv"))))
        selection = json.loads(member("M4_MANIFEST.json"))["selection"]
    if len(values) != 100 or len(selection) != 10:
        stop("unexpected record count")
    idx = {(r["point"].split("_")[0], r["edge"], int(r["cycle"])): r for r in values}
    rows = []
    for i, s in enumerate(selection, 1):
        pid = "P%02d" % i
        for edge in ("tphl", "tplh"):
            recs = [idx[(pid, edge, k)] for k in range(1, 6)]
            if any(r["set"] != s["set"] for r in recs):
                stop("set mismatch " + pid)
            vals = [float(r["Ddir_ps"]) for r in recs]
            classes = [r["cls"] for r in recs]
            if s["set"] == "NOR2_8NS":
                classes[0] = classify(Decimal(s["Ddir_%s_archived_ps" % edge]), Decimal("0.0005"))
            if len(set(classes[1:])) != 1:
                stop("class not constant over cycles 2-5 " + pid + edge)
            step = max(abs(vals[j] - vals[j - 1]) for j in range(2, 5))
            rows.append(dict(
                point=pid, acquisition_family=s["set"],
                topology="NAND2" if s["family_code"] == "ND" else "NOR2",
                technology=s["node"], VDD_V=s["VDD"], temperature_C=s["temp_C"], N=s["N"], edge=edge,
                **{"Ddir_cycle%d_ps" % k: format(v, ".12g") for k, v in enumerate(vals, 1)},
                max_absolute_delta_cycles2to5_ps=format(step, ".12g"),
                frozen_cycle1_class=classes[0], cycle2_class=classes[1], cycle3_class=classes[2],
                cycle4_class=classes[3], cycle5_class=classes[4],
                cycle1_to2_class_changed="YES" if classes[0] != classes[1] else "NO",
                note="M4_SELECTED_10_NOT_FULL_MAP;PRINTED_PRECISION"))
    if len(rows) != 20 or sum(r["cycle1_to2_class_changed"] == "YES" for r in rows) != 4:
        stop("unexpected output counts")
    with open(out_path, "w", newline="", encoding="utf8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    with open(out_path, "rb") as f:
        print("S16_ROWS=20 CHANGED_1TO2=4 SHA256=" + hashlib.sha256(f.read()).hexdigest())


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2] if len(sys.argv) == 3 else "S16_multicycle_check.csv")

#!/usr/bin/env python3
# NOR2 M4 cycle-stability pilot (Python 3.6+, stdlib only)
#
# Purpose: for 10 frozen F198 path points (7 main-map 2-ns, 3 transfer 8-ns incl. 1 NAND2), re-run the
# ORIGINAL fresh / nMOS-only / pMOS-only decks with only (i) the transient stop time extended to cover five
# input cycles and (ii) per-cycle copies of the original tphl/tplh .measure statements appended
# (RISE/FALL index k = 1..5). Models, stimulus, options, step settings and measurement definitions are unchanged.
# Cycle 1 must reproduce the archived D_dir (gate). Cycles 2..5 show whether D_dir and its class settle.
#
# Guarantees: original decks are only read and verified by SHA-256; all variants, logs and results are written
# to a new directory; no RAW file is written (ngspice -b without -r); any deck/solver hash mismatch -> STOP.
import argparse, csv, hashlib, json, os, re, subprocess, sys, tarfile, time, concurrent.futures
from decimal import Decimal
SEL = json.loads(r"""[{"set": "MAIN_MAP_2NS", "role": "TARGET_NEAR_ZERO", "node": "PTM45", "VDD": "0.95", "temp_C": "125.0", "N": "9", "config": "L0S0_2ns", "family_code": "MAIN", "Ddir_tphl_archived_ps": "-0.001", "Ddir_tplh_archived_ps": "0.605", "fresh_deck": "/home/eda/EQCC_ROUTE_A_FINAL_26-34/05_decks/sim1/S1R001039_fresh.sp", "n_deck": "/home/eda/EQCC_ROUTE_A_FINAL_26-34/05_decks/sim1/S1R001040_n_only.sp", "p_deck": "/home/eda/EQCC_ROUTE_A_FINAL_26-34/05_decks/sim1/S1R001041_p_only.sp", "fresh_sha256": "8c088505dc3f1b476ba9554f3e55c932e9184f80fb518709443b56c9bf0f0ca8", "n_sha256": "c69a997a32de26d9dce796210a4534a153992ebd4006c998d51394fe90769a23", "p_sha256": "3924da16ed92d01c712c84e4eadd65709fe3425459d31a6b1f6f568d2f57cbf7"}, {"set": "MAIN_MAP_2NS", "role": "TARGET_NEAR_ZERO", "node": "PTM65", "VDD": "0.75", "temp_C": "85.0", "N": "5", "config": "L0S0_2ns", "family_code": "MAIN", "Ddir_tphl_archived_ps": "0.033", "Ddir_tplh_archived_ps": "1.639", "fresh_deck": "/home/eda/EQCC_ROUTE_A_FINAL_26-34/05_decks/sim1/S1R000046_fresh.sp", "n_deck": "/home/eda/EQCC_ROUTE_A_FINAL_26-34/05_decks/sim1/S1R000047_n_only.sp", "p_deck": "/home/eda/EQCC_ROUTE_A_FINAL_26-34/05_decks/sim1/S1R000048_p_only.sp", "fresh_sha256": "3e20f6f8eb2c3b4946b1235d5fddd8e7fbfa6e432efa2abb5b2c084b478a96e4", "n_sha256": "a6bfc8ff5a000c18e5fef718b65d8d584c74a21c56eb1f6f058df66a09533ef1", "p_sha256": "51eab16d2ef56209624fd920d032cdd4eb1e5c156869ef75c2ac04ac97408c8e"}, {"set": "MAIN_MAP_2NS", "role": "TARGET_NEAR_ZERO", "node": "PTM65", "VDD": "0.85", "temp_C": "25.0", "N": "9", "config": "L0S0_2ns", "family_code": "MAIN", "Ddir_tphl_archived_ps": "0.016", "Ddir_tplh_archived_ps": "0.659", "fresh_deck": "/home/eda/EQCC_ROUTE_A_FINAL_26-34/05_decks/sim1/S1R000220_fresh.sp", "n_deck": "/home/eda/EQCC_ROUTE_A_FINAL_26-34/05_decks/sim1/S1R000221_n_only.sp", "p_deck": "/home/eda/EQCC_ROUTE_A_FINAL_26-34/05_decks/sim1/S1R000222_p_only.sp", "fresh_sha256": "ff6836f35b539af5c79f962bc2dd03399e02350e618afdbcdb6eca28a0b1f4a7", "n_sha256": "7d9fc49b9bca48dbe92468c5272215edff2c6484528bc743d5956e0bd7e91939", "p_sha256": "446a891c2c899303b7d290303af11f37dd01a646054ab880aaf1b70182b2366d"}, {"set": "MAIN_MAP_2NS", "role": "TARGET_NEAR_ZERO", "node": "PTM45", "VDD": "0.95", "temp_C": "25.0", "N": "15", "config": "L0S0_2ns", "family_code": "MAIN", "Ddir_tphl_archived_ps": "-0.244", "Ddir_tplh_archived_ps": "-0.002", "fresh_deck": "/home/eda/EQCC_ROUTE_A_FINAL_26-34/05_decks/sim1/S1R000964_fresh.sp", "n_deck": "/home/eda/EQCC_ROUTE_A_FINAL_26-34/05_decks/sim1/S1R000965_n_only.sp", "p_deck": "/home/eda/EQCC_ROUTE_A_FINAL_26-34/05_decks/sim1/S1R000966_p_only.sp", "fresh_sha256": "544194f99f8eee4699979497f9afb63461bd04affd24f468cf26e4a982131815", "n_sha256": "50d37d4cd26279b640c35bc97170bbe043de628c9d1423cd25ca6fa5b1f65ef9", "p_sha256": "28c03acbdc087d5bfd7539c5e94540c72f200590f36754a204804e0dd6a22c3b"}, {"set": "MAIN_MAP_2NS", "role": "TARGET_NEAR_ZERO", "node": "PTM45", "VDD": "0.80", "temp_C": "125.0", "N": "5", "config": "L0S0_2ns", "family_code": "MAIN", "Ddir_tphl_archived_ps": "-0.031", "Ddir_tplh_archived_ps": "1.154", "fresh_deck": "/home/eda/EQCC_ROUTE_A_FINAL_26-34/05_decks/sim1/S1R000718_fresh.sp", "n_deck": "/home/eda/EQCC_ROUTE_A_FINAL_26-34/05_decks/sim1/S1R000719_n_only.sp", "p_deck": "/home/eda/EQCC_ROUTE_A_FINAL_26-34/05_decks/sim1/S1R000720_p_only.sp", "fresh_sha256": "70092aac31b588cfe59812568efb97565416e5bb52b3481597319e9c26f521d4", "n_sha256": "36a873eff2cba15190c4b759a6c34598bb3bdd98f161c95cecac65d234dc43ea", "p_sha256": "cfa109db14bf2d7eedb21ac2127fad74a2b8b18680e6255a07dd9b8cccae893f"}, {"set": "MAIN_MAP_2NS", "role": "CONTROL_FAR", "node": "PTM65", "VDD": "0.75", "temp_C": "85.0", "N": "15", "config": "L0S0_2ns", "family_code": "MAIN", "Ddir_tphl_archived_ps": "2.277", "Ddir_tplh_archived_ps": "3.413", "fresh_deck": "/home/eda/EQCC_ROUTE_A_FINAL_26-34/05_decks/sim1/S1R000061_fresh.sp", "n_deck": "/home/eda/EQCC_ROUTE_A_FINAL_26-34/05_decks/sim1/S1R000062_n_only.sp", "p_deck": "/home/eda/EQCC_ROUTE_A_FINAL_26-34/05_decks/sim1/S1R000063_p_only.sp", "fresh_sha256": "00d9e13cb82dcc52b6829e4c4d76b31b860fe9d6d8b7b8abbcc1ee315f013df7", "n_sha256": "8bc324e721cbb5ca19f1cff6d049190515a3dc96c81cc7986d002c9ffc9e6193", "p_sha256": "1b6f00f555d4920bf771166a37e4f7f063cc0a8f008d12e54398a7f0e1076b4c"}, {"set": "MAIN_MAP_2NS", "role": "CONTROL_FAR", "node": "PTM45", "VDD": "0.75", "temp_C": "125.0", "N": "15", "config": "L0S0_2ns", "family_code": "MAIN", "Ddir_tphl_archived_ps": "2.885", "Ddir_tplh_archived_ps": "3.996", "fresh_deck": "/home/eda/EQCC_ROUTE_A_FINAL_26-34/05_decks/sim1/S1R000628_fresh.sp", "n_deck": "/home/eda/EQCC_ROUTE_A_FINAL_26-34/05_decks/sim1/S1R000629_n_only.sp", "p_deck": "/home/eda/EQCC_ROUTE_A_FINAL_26-34/05_decks/sim1/S1R000630_p_only.sp", "fresh_sha256": "5e601b0a91b113927e71a85a5bf86f82db209498d0d23c38e98fce68116c9002", "n_sha256": "2cba551c33400ad13ddc92ad19e311a4eafcb345f4b739aa344249baf128dd63", "p_sha256": "87d3cc99b336963f90abbf72ac43f1d4d635ceb2ffb6514bf06081c90c59ddd7"}, {"set": "NOR2_8NS", "role": "TARGET_NEAR_ZERO", "node": "PTM45", "VDD": "0.95", "temp_C": "125.0", "N": "9", "config": "L0S0", "family_code": "FS", "Ddir_tphl_archived_ps": "-0.0014021216893525667", "Ddir_tplh_archived_ps": "0.6860686012334412", "fresh_deck": "/sim11_data/V03_MANUAL_VM/20_item10_deck_parser_runplan_r2/decks/V03FS_L0S0_0199.sp", "n_deck": "/sim11_data/V03_MANUAL_VM/20_item10_deck_parser_runplan_r2/decks/V03FS_L0S0_0200.sp", "p_deck": "/sim11_data/V03_MANUAL_VM/20_item10_deck_parser_runplan_r2/decks/V03FS_L0S0_0201.sp", "fresh_sha256": "fc912bd615a4cdeaba457ef7e4fb21a1eb2d97536ceeefe807831bcbe0e17c68", "n_sha256": "ba4b1dde4366399335d5408506b5413f6bc5f7285288b76a1478562bef73bdbe", "p_sha256": "492afef5b6239dddfc7e04a4a94357e04be79bf4d7d1a3bb9546183526c53b33"}, {"set": "NOR2_8NS", "role": "TARGET_NEAR_ZERO", "node": "PTM65", "VDD": "0.75", "temp_C": "25.0", "N": "5", "config": "L0S0", "family_code": "ND", "Ddir_tphl_archived_ps": "-0.003946559140635187", "Ddir_tplh_archived_ps": "0.9237650604103997", "fresh_deck": "/sim11_data/V03_MANUAL_VM/20_item10_deck_parser_runplan_r2/decks/V03ND_0004.sp", "n_deck": "/sim11_data/V03_MANUAL_VM/20_item10_deck_parser_runplan_r2/decks/V03ND_0005.sp", "p_deck": "/sim11_data/V03_MANUAL_VM/20_item10_deck_parser_runplan_r2/decks/V03ND_0006.sp", "fresh_sha256": "0ea2cf0b00bd6ed731424e535bee9bd6fe7c855615fac41eb183bd5d16a7a127", "n_sha256": "5026e35f9d031a804f95098d3e2cd464f6d2599a8e78ca47b76a765f787130a0", "p_sha256": "da383743d9c6fce430bf084a52245106e75e3d358070a0ef4e6402b460e33add"}, {"set": "NOR2_8NS", "role": "CONTROL_FAR", "node": "PTM65", "VDD": "0.95", "temp_C": "125.0", "N": "13", "config": "L0S0", "family_code": "FS", "Ddir_tphl_archived_ps": "1.0677547990781449", "Ddir_tplh_archived_ps": "2.2598241262816856", "fresh_deck": "/sim11_data/V03_MANUAL_VM/20_item10_deck_parser_runplan_r2/decks/V03FS_L0S0_0100.sp", "n_deck": "/sim11_data/V03_MANUAL_VM/20_item10_deck_parser_runplan_r2/decks/V03FS_L0S0_0101.sp", "p_deck": "/sim11_data/V03_MANUAL_VM/20_item10_deck_parser_runplan_r2/decks/V03FS_L0S0_0102.sp", "fresh_sha256": "5a74967cc52352e92425b4cca7841dc854d3794266c48cd90d4241362fe2c1b8", "n_sha256": "7b40c12d12174342b918f73e7393d9a81746ff7102ea19bf5c0afd8e92690490", "p_sha256": "859acfcb5576c370a107c819b583a57243a57ad4b5a8d79ff73b0534caab9d6a"}]""")
NGSPICE_SHA = "adf27e44d69688337bb1ccad342445759293100d1ee0547e838ae4325a6648f9"
STOP = {"6n": "46n", "17n": "89n"}          # 2-ns map: period 10 ns; 8-ns transfer: period 18 ns
CYCLES = 5
def die(m): sys.stderr.write("STOP: %s\n" % m); sys.exit(3)
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()
def log(m): sys.stderr.write("[%s] %s\n" % (time.strftime("%Y-%m-%dT%H:%M:%S"), m)); sys.stderr.flush()
ap = argparse.ArgumentParser()
ap.add_argument("--ngspice", default="/home/eda/local/bin/ngspice")
ap.add_argument("--jobs", type=int, default=3)
ap.add_argument("--dry-run", action="store_true", help="verify and build variants only; no simulation")
a = ap.parse_args()
if not os.path.isfile(a.ngspice) or sha(a.ngspice) != NGSPICE_SHA: die("ngspice missing or SHA mismatch: %s" % a.ngspice)
stamp = time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
OUT = os.path.join(os.path.expanduser("~"), "NOR2_M4_CYCLE_%s" % stamp); os.makedirs(os.path.join(OUT, "runs"))
MEAS = re.compile(r"^\.measure tran (tphl|tplh) (TRIG .*RISE=1.*|TRIG .*FALL=1.*)$", re.M)
TRAN = re.compile(r"^\.tran 0\.1p (6n|17n) 0 0\.1p[ \t]*$", re.M)
jobs = []
for i, s in enumerate(SEL):
    pid = "P%02d_%s_%s_%s_%gV_%gC_N%s" % (i + 1, s["set"][:4], s["family_code"], s["node"], float(s["VDD"]), float(s["temp_C"]), s["N"])
    for st in ("fresh", "n", "p"):
        src, want = s[st + "_deck"], s[st + "_sha256"]
        if not os.path.isfile(src) or sha(src) != want: die("deck missing or SHA mismatch: %s" % src)
        t = open(src).read()
        tr = TRAN.findall(t); ms = MEAS.findall(t)
        if len(tr) != 1 or sorted(m[0] for m in ms) != ["tphl", "tplh"]: die("unexpected .tran/.measure layout in %s" % src)
        if not t.rstrip().endswith(".end") or t.count("\n.end\n") + t.rstrip().endswith("\n.end") < 1: die("no final .end in %s" % src)
        v = TRAN.sub(lambda m: ".tran 0.1p %s 0 0.1p" % STOP[m.group(1)], t, count=1)
        add = []
        for name, body in ms:
            for k in range(1, CYCLES + 1):
                add.append(".measure tran m4_%s_c%d %s" % (name, k, body.replace("RISE=1", "RISE=%d" % k).replace("FALL=1", "FALL=%d" % k)))
        v = v.rstrip()[: -len(".end")].rstrip() + "\n* M4 per-cycle measures (appended)\n" + "\n".join(add) + "\n.end\n"
        d = os.path.join(OUT, "runs", "%s_%s" % (pid, st)); os.makedirs(d)
        open(os.path.join(d, "deck.sp"), "w").write(v)
        jobs.append(dict(pid=pid, state=st, dir=d, src=src, src_sha=want, variant_sha=sha(os.path.join(d, "deck.sp")), stop=STOP[tr[0]]))
log("verified %d original decks and built %d variants in %s" % (len(jobs), len(jobs), OUT))
json.dump(dict(stamp=stamp, ngspice=a.ngspice, ngspice_sha256=NGSPICE_SHA, cycles=CYCLES, jobs=jobs, selection=SEL),
          open(os.path.join(OUT, "M4_MANIFEST.json"), "w"), indent=1)
if a.dry_run:
    print("M4_DRY_RUN=PASS_%d_VARIANTS OUT=%s" % (len(jobs), OUT)); sys.exit(0)
def run(j):
    t0 = time.time()
    p = subprocess.run([a.ngspice, "-b", "-o", "run.log", "deck.sp"], cwd=j["dir"], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    open(os.path.join(j["dir"], "stdout.txt"), "wb").write(p.stdout)
    j.update(rc=p.returncode, wall_s=round(time.time() - t0, 1)); return j
done = 0
with concurrent.futures.ThreadPoolExecutor(max_workers=a.jobs) as ex:
    for j in ex.map(run, jobs):
        done += 1; log("%d/%d runs  %s_%s rc=%s %.0fs" % (done, len(jobs), j["pid"], j["state"], j["rc"], j["wall_s"]))
VAL = re.compile(r"^\s*(m4_t(?:phl|plh)_c\d|tphl|tplh)\s*=\s*([-+]?\d\.\d+e[-+]\d+)", re.M)
def q_ps(sv):   # half of the last printed unit, in ps
    e = Decimal(sv).as_tuple().exponent
    return Decimal(5) * Decimal(10) ** (e - 1) * Decimal("1e12")
res = {}
for j in jobs:
    lg = os.path.join(j["dir"], "run.log"); txt = open(lg, errors="replace").read() if os.path.isfile(lg) else ""
    vals = dict(VAL.findall(txt))
    j.update(log_sha=sha(lg) if txt else None, sparse="Using SPARSE 1.3" in txt,
             orig_eq_c1=all(vals.get(n) is not None and vals.get(n) == vals.get("m4_%s_c1" % n) for n in ("tphl", "tplh")))
    res[(j["pid"], j["state"])] = vals
rows, summ = [], []
for i, s in enumerate(SEL):
    pid = [j["pid"] for j in jobs if j["src"] == s["fresh_deck"]][0]
    for e in ("tphl", "tplh"):
        D = []; ok = True
        for k in range(1, CYCLES + 1):
            vn, vp, vf = (res[(pid, st)].get("m4_%s_c%d" % (e, k)) for st in ("n", "p", "fresh"))
            if vn is None or vp is None: ok = False; D.append(None); continue
            d = (Decimal(vp) - Decimal(vn)) * Decimal("1e12"); B = max(Decimal("0.0005"), q_ps(vp) + q_ps(vn))
            c = "pMOS" if d > B else ("nMOS" if d < -B else "unresolved")
            D.append((d, B, c))
            rows.append(dict(point=pid, set=s["set"], family=s["family_code"], edge=e, cycle=k, fresh_s=vf, n_s=vn, p_s=vp,
                             Ddir_ps=str(d), B_ps=str(B), cls=c))
        arch = Decimal(s["Ddir_%s_archived_ps" % e])
        if not ok: summ.append(dict(point=pid, edge=e, decision="EXTRACTION_FAILED")); continue
        d1 = D[0][0]
        gate = abs(d1 - arch) < Decimal("1e-9") if s["set"] == "MAIN_MAP_2NS" else abs(d1 - arch) <= D[0][1] + Decimal("1e-6")
        later = D[1:]; cls = [x[2] for x in D]
        step = max(abs(later[k][0] - later[k - 1][0]) for k in range(1, len(later)))
        Bmax = max(x[1] for x in later)
        stable = len(set(c for c in cls[1:])) == 1 and step <= Bmax
        dec = "CYCLE1_GATE_FAIL" if not gate else ("STABLE_FROM_CYCLE2" if stable else "DRIFT_AFTER_CYCLE2")
        summ.append(dict(point=pid, set=s["set"], family=s["family_code"], role=s["role"], edge=e, archived_ps=str(arch),
                         D_ps=[str(x[0]) for x in D], classes=cls, cycle1_gate=gate, abs_D2_minus_D1_ps=str(abs(D[1][0] - d1)),
                         max_step_cycles2to5_ps=str(step), B_max_ps=str(Bmax), class_change_1_to_2=cls[0] != cls[1], decision=dec))
with open(os.path.join(OUT, "M4_CYCLE_VALUES.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["point"]); w.writeheader(); w.writerows(rows)
cnt = {}
for x in summ: cnt[x["decision"]] = cnt.get(x["decision"], 0) + 1
rec = dict(stamp=stamp, runs=len(jobs), rc_nonzero=sum(1 for j in jobs if j.get("rc")), sparse_logs=sum(1 for j in jobs if j.get("sparse")),
           orig_measure_equals_cycle1=sum(1 for j in jobs if j.get("orig_eq_c1")), decisions=cnt, point_edges=summ, jobs=jobs,
           note="Static VTH0 probes; multi-cycle stability concerns the stimulus-history response, not BTI steady state.")
json.dump(rec, open(os.path.join(OUT, "M4_SUMMARY.json"), "w"), indent=1)
for x in summ:
    print("%-36s %-4s %-20s gate=%s 1->2=%s  D=%s" % (x["point"], x["edge"], x["decision"], x.get("cycle1_gate"), x.get("class_change_1_to_2"),
          ",".join("%.4f" % float(v) for v in x.get("D_ps", []))))
print("M4_RUNS=%d RC_NONZERO=%d SPARSE13=%d ORIG_EQ_C1=%d DECISIONS=%s" % (rec["runs"], rec["rc_nonzero"], rec["sparse_logs"], rec["orig_measure_equals_cycle1"], json.dumps(cnt)))
dest = "/mnt/hgfs/Downloads" if os.path.isdir("/mnt/hgfs/Downloads") else os.path.expanduser("~")
tgz = os.path.join(dest, os.path.basename(OUT) + "_EVIDENCE.tar.gz")
with tarfile.open(tgz, "w:gz") as t:
    for n in ("M4_MANIFEST.json", "M4_SUMMARY.json", "M4_CYCLE_VALUES.csv"): t.add(os.path.join(OUT, n), arcname=os.path.basename(OUT) + "/" + n)
    for j in jobs:
        for n in ("deck.sp", "run.log"):
            p = os.path.join(j["dir"], n)
            if os.path.isfile(p): t.add(p, arcname=os.path.basename(OUT) + "/runs/" + os.path.basename(j["dir"]) + "/" + n)
print("EXPORT=" + tgz); print("EXPORT_SHA256=" + sha(tgz))

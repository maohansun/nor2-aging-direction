#!/usr/bin/env python3
"""NOR2 resubmission (Access-2026-49004) -- Step 2: tolerance/time-step sensitivity of near-zero records.

Implements R1_STEP2_FROZEN_PLAN_CN.md. Modes (see plan amendment A1 for the A/B run split):

  verify  -- NO simulation. Checks the frozen selection (SHA256), every deck's SHA256, and the deck
             body (.temp, VDD, model includes, .tran, .measure) against the selected operating point.
             Writes VERIFY.csv and VERIFY_SUMMARY.json. Exit 0 only if every check passes.

  pilot   -- Requires --authorized-by. S0-only replay of the first target point of each family
             (MAIN, FS, ND), to confirm the replay gate before the full run. No decision is made.

  run     -- Requires --authorized-by and a passing verify (re-done internally). For each of the 198
             decks runs ngspice under S0 (byte-identical replay), S1 (reltol=1e-4, 0.05 ps) and
             S2 (reltol=1e-4, 0.025 ps). Each deck/setting is run twice: A = production command form
             (ngspice -b -o log deck; .measure printed values), B = same deck plus one .save line with
             -r rawfile (full-precision crossings; ngspice cannot run .measure with -b -r). B must agree
             with A's printed values within half a printed unit.

Original decks are only read. All outputs go to a new directory. Python 3.6+, standard library only.
"""
import argparse, array, csv, datetime, hashlib, json, math, os, re, shutil, subprocess, sys, platform
from decimal import Decimal

SELECTION_SHA = "70f90cb054968e8694a8e982f2c539369abac45113ccfe1739b8b1d1611ba99d"
SETTINGS = [("S0", None, None), ("S1", "1e-4", "0.05p"), ("S2", "1e-4", "0.025p")]
EDGES = ("tphl", "tplh")


def now():
    return datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None).isoformat() + "Z"


def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def stop(msg):
    sys.stderr.write("STOP: %s\n" % msg)
    sys.exit(3)


SUFFIX = {"f": 1e-15, "p": 1e-12, "n": 1e-9, "u": 1e-6, "m": 1e-3, "k": 1e3, "meg": 1e6, "g": 1e9}


def spice_num(s):
    s = s.strip().lower().rstrip("s").rstrip("v")
    m = re.fullmatch(r"([-+]?[0-9.]+(?:e[-+]?\d+)?)(meg|[fpnumkg])?", s)
    if not m:
        raise ValueError("bad number %r" % s)
    return float(m.group(1)) * (SUFFIX[m.group(2)] if m.group(2) else 1.0)


# ---------------------------------------------------------------- deck parsing
MEAS_RE = re.compile(r"^\s*\.meas(?:ure)?\s+tran\s+(\w+)\s+TRIG\s+(.+?)\s+TARG\s+(.+?)\s*$", re.I)


def parse_cond(s):
    toks = s.split()
    node = toks[0]
    m = re.fullmatch(r"v\((.+)\)", node, re.I)
    if not m:
        raise ValueError("unsupported measure node %r" % node)
    d = {"node": m.group(1).lower()}
    for t in toks[1:]:
        k, _, v = t.partition("=")
        k = k.upper()
        if k == "VAL":
            d["val"] = spice_num(v)
        elif k in ("RISE", "FALL", "CROSS"):
            d["dir"], d["k"] = k, int(v)
        elif k == "TD":
            d["td"] = spice_num(v)
        else:
            raise ValueError("unsupported measure token %r" % t)
    if "val" not in d or "dir" not in d:
        raise ValueError("incomplete measure condition %r" % s)
    return d


def parse_deck(text):
    info = {"temp": None, "vdd": None, "includes": [], "tran": None, "tran_idx": None, "meas": {}, "x_lines": 0,
            "subckts": set()}
    for i, l in enumerate(text.splitlines()):
        s = l.strip()
        lo = s.lower()
        if lo.startswith(".temp"):
            info["temp"] = float(s.split()[1])
        m = re.match(r"^\.param\s+vdd\s*=\s*(\S+)", lo)
        if m:
            info["vdd"] = spice_num(m.group(1))
        m = re.match(r'^\.(include|inc|lib)\s+["\']?([^"\'\s]+)', s, re.I)
        if m:
            info["includes"].append(m.group(2))
        if lo.startswith(".tran"):
            info["tran"], info["tran_idx"] = s, i
        m = MEAS_RE.match(s)
        if m and m.group(1).lower() in EDGES:
            info["meas"][m.group(1).lower()] = (parse_cond(m.group(2)), parse_cond(m.group(3)))
        if lo.startswith("x"):
            info["x_lines"] += 1
            info["subckts"].add(s.split()[-1].lower())
    return info


# ---------------------------------------------------------------- verify
def load_selection(path):
    if sha_file(path) != SELECTION_SHA:
        stop("selection SHA256 mismatch: %s" % path)
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def verify(sel):
    rows, ok_all = [], True
    for r in sel:
        trip = []
        for k, st in (("fresh", "fresh"), ("n", "n_only"), ("p", "p_only")):
            p, want = r[k + "_deck"], r[k + "_sha256"]
            row = dict(set=r["set"], role=r["role"], family_code=r["family_code"], config=r["config"], node=r["node"],
                       VDD=r["VDD"], temp_C=r["temp_C"], N=r["N"], state=st, deck=p)
            fails = []
            if not os.path.isfile(p):
                fails.append("MISSING")
                info = None
            else:
                got = sha_file(p)
                if got != want:
                    fails.append("SHA_MISMATCH")
                with open(p, "rb") as f:
                    info = parse_deck(f.read().decode("utf-8", "replace"))
                if info["temp"] is None or abs(info["temp"] - float(r["temp_C"])) > 1e-9:
                    fails.append("TEMP %s" % info["temp"])
                if info["vdd"] is None or abs(info["vdd"] - float(r["VDD"])) > 1e-9:
                    fails.append("VDD %s" % info["vdd"])
                other = "PTM45" if r["node"] == "PTM65" else "PTM65"
                inc = " ".join(info["includes"])
                if r["node"] not in inc or other in inc:
                    fails.append("NODE_IN_INCLUDES")
                if set(info["meas"]) != set(EDGES):
                    fails.append("MEASURES %s" % sorted(info["meas"]))
                if not re.fullmatch(r"\.tran\s+0\.1p\s+\S+\s+0\s+0\.1p", info["tran"] or "", re.I):
                    fails.append("TRAN_FORMAT %r" % info["tran"])
                for inc_path in info["includes"]:
                    if not os.path.isfile(inc_path):
                        fails.append("INCLUDE_MISSING %s" % inc_path)
            row.update(includes=";".join(info["includes"]) if info else "", tran=info["tran"] if info else "",
                       x_lines=info["x_lines"] if info else "", subckts=";".join(sorted(info["subckts"])) if info else "",
                       checks="PASS" if not fails else "FAIL: " + " | ".join(fails))
            trip.append((row, info))
            rows.append(row)
        # triplet consistency: same tran/meas; fresh/n/p includes must differ pairwise
        infos = [t[1] for t in trip]
        if all(infos):
            msg = []
            if len({i["tran"] for i in infos}) != 1:
                msg.append("TRAN_DIFFERS")
            if len({json.dumps(i["meas"], sort_keys=True) for i in infos}) != 1:
                msg.append("MEAS_DIFFERS")
            incs = [tuple(i["includes"]) for i in infos]
            if len(set(incs)) != 3:
                msg.append("STATE_INCLUDES_NOT_DISTINCT")
            if r["family_code"] in ("MAIN", "FS", "ND") and r["config"] in ("L0S0", "L0S0_2ns"):
                if any(i["x_lines"] != int(r["N"]) for i in infos):
                    msg.append("X_COUNT_NE_N %s" % [i["x_lines"] for i in infos])
            if msg:
                for t in trip:
                    t[0]["checks"] = ("FAIL: " if t[0]["checks"] == "PASS" else t[0]["checks"] + " | ") + " | ".join(msg)
        ok_all = ok_all and all(t[0]["checks"] == "PASS" for t in trip)
    return rows, ok_all


# ---------------------------------------------------------------- raw + measure
def read_raw(path, wanted):
    with open(path, "rb") as f:
        data = f.read()
    k = data.find(b"Binary:\n")
    if k < 0:
        raise ValueError("not a binary rawfile")
    hdr = data[:k].decode("latin-1").splitlines()
    nvar = npts = None
    names, invars = [], False
    for l in hdr:
        if l.startswith("No. Variables:"):
            nvar = int(l.split(":")[1])
        elif l.startswith("No. Points:"):
            npts = int(l.split(":")[1])
        elif l.startswith("Flags:") and "complex" in l.lower():
            raise ValueError("complex rawfile")
        elif l.startswith("Variables:"):
            invars = True
        elif invars and l.strip():
            parts = l.split()
            names.append(parts[1].lower())
    if nvar is None or npts is None or len(names) != nvar:
        raise ValueError("bad raw header")
    arr = array.array("d")
    arr.frombytes(data[k + 8:k + 8 + 8 * nvar * npts])
    if sys.byteorder != "little":
        arr.byteswap()
    if len(arr) != nvar * npts:
        raise ValueError("truncated rawfile")

    def col(n):
        for cand in (n, "v(%s)" % n):
            if cand in names:
                return arr[names.index(cand)::nvar]
        raise KeyError("node %s not in raw (%s...)" % (n, names[:8]))
    return col("time"), {n: col(n) for n in wanted}


def crossing(t, v, c):
    val, want, kth, td = c["val"], c["dir"], c["k"], c.get("td", 0.0)
    n = 0
    for i in range(1, len(t)):
        if t[i] < td:
            continue
        a, b = v[i - 1] - val, v[i] - val
        rise, fall = a < 0 <= b, a > 0 >= b
        if (want == "RISE" and rise) or (want == "FALL" and fall) or (want == "CROSS" and (rise or fall)):
            n += 1
            if n == kth:
                return t[i - 1] + (t[i] - t[i - 1]) * (0 - a) / (b - a) if b != a else t[i]
    raise ValueError("crossing not found %r" % c)


def printed_measures(log):
    out = {}
    for l in log.splitlines():
        m = re.match(r"^\s*(tphl|tplh)\s*=\s*([-+0-9.eE]+)", l)
        if m:
            out[m.group(1)] = m.group(2)
    return out


def make_variant(text, setting):
    lines = text.splitlines(True)
    if setting[0] == "S0":
        return text
    _, reltol, step = setting
    idx = [i for i, l in enumerate(lines) if l.strip().lower().startswith(".tran")]
    assert len(idx) == 1
    i = idx[0]
    toks = lines[i].split()
    assert len(toks) == 5 and toks[1].lower() == "0.1p" and toks[3] == "0" and toks[4].lower() == "0.1p"
    nl = "\r\n" if lines[i].endswith("\r\n") else "\n"
    new_tran = ".tran %s %s 0 %s%s" % (step, toks[2], step, nl)
    out = lines[:i] + [".option reltol=%s%s" % (reltol, nl), new_tran] + lines[i + 1:]
    # allowed-diff check
    a, b = [l.rstrip("\r\n") for l in lines], [l.rstrip("\r\n") for l in out]
    assert b[:i] == a[:i] and b[i + 2:] == a[i + 1:] and b[i] == ".option reltol=%s" % reltol
    return "".join(out)


def add_save(text, nodes):
    lines = text.splitlines(True)
    idx = [i for i, l in enumerate(lines) if l.strip().lower() == ".end"]
    assert len(idx) == 1, "deck must contain exactly one .end line"
    nl = "\r\n" if lines[idx[0]].endswith("\r\n") else "\n"
    out = lines[:idx[0]] + [".save %s%s" % (" ".join("v(%s)" % n for n in nodes), nl)] + lines[idx[0]:]
    a, b = [l.rstrip("\r\n") for l in lines], [l.rstrip("\r\n") for l in out]
    assert b[:idx[0]] == a[:idx[0]] and b[idx[0] + 1:] == a[idx[0]:]
    return "".join(out)


def ngrun(cmd, cwd, tag):
    cp = subprocess.run(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=7200)
    with open(os.path.join(cwd, tag + ".stdout.txt"), "wb") as f:
        f.write(cp.stdout)
    with open(os.path.join(cwd, tag + ".stderr.txt"), "wb") as f:
        f.write(cp.stderr)
    return cp.returncode


def run_one(job):
    deck, setting, rundir, ngspice, keep_raw = job
    os.makedirs(rundir, exist_ok=False)
    with open(deck, "rb") as f:
        src = f.read()
    text = src.decode("utf-8")
    var = make_variant(text, setting)
    if setting[0] == "S0" and var.encode("utf-8") != src:
        raise AssertionError("S0 must be byte-identical")
    info = parse_deck(text)
    nodes = sorted({c["node"] for e in EDGES for c in info["meas"][e]})
    # A: production-form run (no rawfile) -> .measure printed values
    da = os.path.join(rundir, "A_deck.sp")
    with open(da, "wb") as f:
        f.write(var.encode("utf-8"))
    la = os.path.join(rundir, "A.log")
    t0 = now()
    rca = ngrun([ngspice, "-b", "-o", la, da], rundir, "A")
    # B: same deck + one .save line, rawfile -> full-precision crossings
    vb = add_save(var, nodes)
    db = os.path.join(rundir, "B_deck.sp")
    with open(db, "wb") as f:
        f.write(vb.encode("utf-8"))
    rb, lb = os.path.join(rundir, "B.raw"), os.path.join(rundir, "B.log")
    rcb = ngrun([ngspice, "-b", "-r", rb, "-o", lb, db], rundir, "B")
    res = dict(deck=deck, deck_sha256=sha_bytes(src), setting=setting[0], variant_sha256=sha_bytes(var.encode("utf-8")),
               save_variant_sha256=sha_bytes(vb.encode("utf-8")), returncode_A=rca, returncode_B=rcb,
               started=t0, finished=now(), A_log_sha256=sha_file(la), B_log_sha256=sha_file(lb))
    with open(la, "r", encoding="utf-8", errors="replace") as f:
        pm = printed_measures(f.read())
    t, cols = read_raw(rb, nodes)
    res["B_raw_sha256"] = sha_file(rb)
    for e in EDGES:
        trig, targ = info["meas"][e]
        full = crossing(t, cols[targ["node"]], targ) - crossing(t, cols[trig["node"]], trig)
        res[e + "_full_s"] = repr(full)
        res[e + "_printed"] = pm.get(e, "")
        ok = False
        if e in pm:
            pv = float(pm[e])
            mant = pm[e].lower().split("e")[0].replace("-", "").replace("+", "").replace(".", "").lstrip("0") or "0"
            half_ulp = 0.5 * 10 ** (math.floor(math.log10(abs(pv))) - (len(mant) - 1))
            ok = abs(full - pv) <= half_ulp * 1.0001
        res[e + "_extract_ok"] = ok
    if not keep_raw:
        os.remove(rb)
    with open(os.path.join(rundir, "RESULT.json"), "w") as f:
        json.dump(res, f, indent=2)
    return res


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mode", choices=["verify", "pilot", "run"])
    ap.add_argument("--selection", required=True)
    ap.add_argument("--out-root", required=True)
    ap.add_argument("--ngspice", default=shutil.which("ngspice") or "ngspice")
    ap.add_argument("--authorized-by", default="")
    ap.add_argument("--jobs", type=int, default=2)
    ap.add_argument("--keep-raw", action="store_true")
    a = ap.parse_args()

    if a.mode in ("run", "pilot") and not a.authorized_by.strip():
        stop("%s mode requires --authorized-by (frozen plan section 9)" % a.mode)
    sel = load_selection(a.selection)
    out = os.path.join(os.path.realpath(a.out_root), "NOR2_R1_STEP2_%s_%s_%d" % (
        a.mode.upper(), datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ"), os.getpid()))
    os.makedirs(out, exist_ok=False)
    rows, ok = verify(sel)
    write_csv(os.path.join(out, "VERIFY.csv"), rows)
    vs = dict(mode=a.mode, time=now(), selection_sha256=SELECTION_SHA, decks=len(rows),
              passed=sum(r["checks"] == "PASS" for r in rows), all_pass=ok, simulation_executed=False,
              tool_sha256=sha_file(os.path.abspath(__file__)), python=sys.version.split()[0], host=platform.node())
    with open(os.path.join(out, "VERIFY_SUMMARY.json"), "w") as f:
        json.dump(vs, f, indent=2)
    print(json.dumps(vs, indent=2))
    if a.mode == "verify" or not ok:
        if not ok:
            sys.stderr.write("VERIFY FAILED -- see VERIFY.csv; no simulation executed\n")
        sys.exit(0 if ok else 2)

    ng = os.path.realpath(shutil.which(a.ngspice) or a.ngspice)
    ver = subprocess.run([ng, "--version"], stdout=subprocess.PIPE, stderr=subprocess.STDOUT).stdout.decode("utf-8", "replace")
    env = dict(authorized_by=a.authorized_by, started=now(), ngspice=ng, ngspice_sha256=sha_file(ng),
               ngspice_version=ver.strip().splitlines()[:3], jobs=a.jobs)
    settings = SETTINGS
    if a.mode == "pilot":
        # S0-only replay check on the first target point of each set/family (MAIN, FS, ND)
        pick, seen = [], set()
        for r in sel:
            if r["role"] == "TARGET_NEAR_ZERO" and r["family_code"] not in seen:
                seen.add(r["family_code"])
                pick.append(r)
        sel, settings = pick, SETTINGS[:1]
    jobs, decks = [], []
    for r in sel:
        for k in ("fresh", "n", "p"):
            decks.append(r[k + "_deck"])
    for i, d in enumerate(dict.fromkeys(decks)):
        for s in settings:
            jobs.append((d, s, os.path.join(out, "runs", "%03d_%s_%s" % (i, os.path.basename(d)[:-3], s[0])), ng, a.keep_raw))
    from multiprocessing import Pool
    results = []
    with Pool(max(1, a.jobs)) as pool:
        for n, res in enumerate(pool.imap_unordered(run_one, jobs), 1):
            results.append(res)
            if n % 6 == 0 or n == len(jobs):
                sys.stderr.write("[%s] %d/%d runs\n" % (now(), n, len(jobs)))
                sys.stderr.flush()
    write_csv(os.path.join(out, "RUNS.csv"), sorted(results, key=lambda r: (r["deck"], r["setting"])))
    R = {(r["deck"], r["setting"]): r for r in results}
    if a.mode == "pilot":
        rep = []
        for r in sel:
            for e in EDGES:
                f, n_, p_ = (R[(r[k + "_deck"], "S0")] for k in ("fresh", "n", "p"))
                full = (float(p_[e + "_full_s"]) - float(n_[e + "_full_s"])) * 1e12
                pr = ""
                if p_[e + "_printed"] and n_[e + "_printed"]:
                    pr = str((Decimal(p_[e + "_printed"]) - Decimal(n_[e + "_printed"])) * Decimal("1e12"))
                rep.append(dict(set=r["set"], family_code=r["family_code"], config=r["config"], node=r["node"], VDD=r["VDD"],
                                temp_C=r["temp_C"], N=r["N"], edge=e, archived_Ddir_ps=r["Ddir_%s_archived_ps" % e],
                                S0_printed_Ddir_ps=pr, S0_full_Ddir_ps=repr(full),
                                full_minus_archived_ps=repr(full - float(r["Ddir_%s_archived_ps" % e])),
                                extract_ok=all(x[e + "_extract_ok"] for x in (f, n_, p_)),
                                returncodes="%s" % [(x["returncode_A"], x["returncode_B"]) for x in (f, n_, p_)]))
        write_csv(os.path.join(out, "PILOT_S0.csv"), rep)
        print(json.dumps(dict(env, finished=now(), pilot=rep), indent=2))
        return

    # per point analysis
    pts, bad_env = [], 0
    for r in sel:
        for e in EDGES:
            rec = dict(set=r["set"], role=r["role"], family_code=r["family_code"], config=r["config"], node=r["node"],
                       VDD=r["VDD"], temp_C=r["temp_C"], N=r["N"], edge=e,
                       archived_Ddir_ps=r["Ddir_%s_archived_ps" % e])
            D = {}
            for s, _, _ in SETTINGS:
                f, n_, p_ = (R[(r[k + "_deck"], s)] for k in ("fresh", "n", "p"))
                ok_run = all(x["returncode_A"] == 0 and x["returncode_B"] == 0 and x[e + "_extract_ok"] for x in (f, n_, p_))
                D[s] = (float(p_[e + "_full_s"]) - float(n_[e + "_full_s"])) * 1e12
                rec["D_%s_ps" % s] = repr(D[s])
                rec["run_ok_%s" % s] = ok_run
                if s == "S0":
                    dp = None
                    if p_[e + "_printed"] and n_[e + "_printed"]:
                        dp = (Decimal(p_[e + "_printed"]) - Decimal(n_[e + "_printed"])) * Decimal("1e12")
                    rec["S0_printed_Ddir_ps"] = str(dp) if dp is not None else ""
                    rec["S0_full_minus_archived_ps"] = repr(D["S0"] - float(r["Ddir_%s_archived_ps" % e]))
                    if r["set"] == "MAIN_MAP_2NS":
                        gate = dp is not None and abs(dp - Decimal(r["Ddir_%s_archived_ps" % e])) < Decimal("1e-9")
                    else:
                        gate = abs(D["S0"] - float(r["Ddir_%s_archived_ps" % e])) <= 1e-6
                    rec["replay_gate"] = bool(gate and ok_run)
            dn = max(abs(D["S1"] - D["S0"]), abs(D["S2"] - D["S1"]))
            rec["delta_num_ps"] = repr(dn)
            same = len({math.copysign(1, D[s]) for s in D}) == 1
            if not rec["replay_gate"]:
                rec["decision"] = "ENVIRONMENT_MISMATCH"
                bad_env += 1
            else:
                rec["decision"] = "NUMERICALLY_SIGN_STABLE" if (same and abs(D["S2"]) > 2 * dn) else "NUMERICALLY_INDETERMINATE"
            pts.append(rec)
    write_csv(os.path.join(out, "S14_POINT_RESULTS.csv"), pts)
    summ = dict(env, finished=now(), runs=len(results), point_edges=len(pts), environment_mismatch=bad_env,
                stop_rule_triggered=bad_env > 0.05 * len(pts))
    agg = {}
    for p in pts:
        key = "%s|%s|%s" % (p["set"], p["role"], p["edge"])
        g = agg.setdefault(key, dict(n=0, stable=0, indeterminate=0, env_mismatch=0, delta_num=[]))
        g["n"] += 1
        g[{"NUMERICALLY_SIGN_STABLE": "stable", "NUMERICALLY_INDETERMINATE": "indeterminate"}.get(p["decision"], "env_mismatch")] += 1
        g["delta_num"].append(float(p["delta_num_ps"]))
    for g in agg.values():
        v = sorted(g.pop("delta_num"))
        g["delta_num_median_ps"], g["delta_num_max_ps"] = v[len(v) // 2], v[-1]
    summ["groups"] = agg
    with open(os.path.join(out, "S14_SUMMARY.json"), "w") as f:
        json.dump(summ, f, indent=2)
    with open(os.path.join(out, "SHA256SUMS.txt"), "w") as f:
        for fn in sorted(os.listdir(out)):
            p = os.path.join(out, fn)
            if os.path.isfile(p) and fn != "SHA256SUMS.txt":
                f.write("%s  %s\n" % (sha_file(p), fn))
    print(json.dumps(summ, indent=2))


def write_csv(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        if rows:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)


if __name__ == "__main__":
    main()

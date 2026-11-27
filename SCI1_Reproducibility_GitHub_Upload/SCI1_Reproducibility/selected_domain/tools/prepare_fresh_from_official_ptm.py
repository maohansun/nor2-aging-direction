#!/usr/bin/env python3
"""Derive the two frozen fresh base cards from the official PTM downloads (Python 3.6+, stdlib only).

Official source (PTM project page, University of Minnesota): https://mec.umn.edu/ptm
  45nm PTM, HP  -> file "45nm_HP.pm"
  65nm PTM      -> file "65nm_bulk.pm"

The frozen base cards used in the study differ from these downloads ONLY by whitespace in the two
"+vth0" lines ("+vth0    =" -> "+vth0 ="); every parameter value is unchanged. This script
1) checks the SHA-256 of each official download, 2) applies exactly that whitespace normalization
(exactly two replacements per file), 3) checks the SHA-256 of the result against the frozen base
card, and 4) writes PTM45_fresh.lib / PTM65_fresh.lib. Any mismatch stops with a non-zero exit code
and nothing is written. The PTM files themselves are not redistributed with this package.
"""
import argparse, hashlib, os, re, sys

SPEC = {
    "PTM45_fresh.lib": dict(arg="ptm45_official", official="45nm_HP.pm",
        official_sha256="c9ed2e513523c57a76912a35b2860cb85e4aaa3402b69757d84efa9cc2fb8410",
        frozen_sha256="2c3578e3f3357dee3819d8fd90124e0f6ee6064e3a3b2f2f456898bd7befe890"),
    "PTM65_fresh.lib": dict(arg="ptm65_official", official="65nm_bulk.pm",
        official_sha256="80ad3c0ea55ff0eaf345fe382b89c78ff2770f7eff8dfac4082a801c78b59e86",
        frozen_sha256="951e5f68d6ab774be0874d5380f752eeb4a61e1ff7826896c8a81979d513f625"),
}
RULE = re.compile(rb"(?m)^\+vth0 +=")

def stop(msg, code):
    sys.stderr.write("FRESH_FROM_OFFICIAL_GATE=FAIL_CLOSED: %s\n" % msg)
    sys.exit(code)

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ptm45-official", required=True, help="path to the downloaded 45nm_HP.pm")
    ap.add_argument("--ptm65-official", required=True, help="path to the downloaded 65nm_bulk.pm")
    ap.add_argument("--output-dir", required=True)
    a = ap.parse_args()
    staged = {}
    for out_name, s in sorted(SPEC.items()):
        path = getattr(a, s["arg"])
        if not os.path.isfile(path):
            stop("missing official file for %s: %s" % (out_name, path), 21)
        raw = open(path, "rb").read()
        got = hashlib.sha256(raw).hexdigest()
        if got != s["official_sha256"]:
            stop("%s SHA-256 %s != expected %s (different or edited download; do not substitute)"
                 % (s["official"], got, s["official_sha256"]), 22)
        norm, n = RULE.subn(b"+vth0 =", raw)
        if n != 2:
            stop("%s: expected exactly 2 '+vth0' normalizations, found %d" % (s["official"], n), 23)
        h = hashlib.sha256(norm).hexdigest()
        if h != s["frozen_sha256"]:
            stop("%s: normalized SHA-256 %s != frozen %s" % (out_name, h, s["frozen_sha256"]), 24)
        staged[out_name] = norm
    os.makedirs(a.output_dir, exist_ok=True)
    for out_name, data in sorted(staged.items()):
        p = os.path.join(a.output_dir, out_name)
        if os.path.exists(p) and open(p, "rb").read() != data:
            stop("refusing to overwrite a different existing file: %s" % p, 25)
        with open(p, "wb") as f:
            f.write(data)
        print("FRESH %s %s (from %s, 2 whitespace-only +vth0 normalizations)"
              % (out_name, SPEC[out_name]["frozen_sha256"], SPEC[out_name]["official"]))
    print("FRESH_FROM_OFFICIAL_GATE=PASS_2_EXACT_FROZEN_BASES")

if __name__ == "__main__":
    main()

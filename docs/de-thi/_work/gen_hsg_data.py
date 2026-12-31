#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh du lieu 40 bai HSG (chay duoc bang python3 hoac pypy3)."""
import os
import sys
import time
import argparse

WORK = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, WORK)
from hsg_meta import PROBLEMS
from hsg_solvers import SOLVERS
from hsg_gen import GENERATORS

BASE = "/home/judge/onlinejudge/judge/data"
FIRST_ID = 1238


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    ap.add_argument("--skip-existing", action="store_true")
    args = ap.parse_args()
    total_t0 = time.time()
    for idx, meta in enumerate(PROBLEMS):
        slug = meta["slug"]
        if args.only and args.only not in slug:
            continue
        pid = FIRST_ID + idx
        solver = SOLVERS[slug]
        for sin, sout in meta["samples"]:
            got = solver(sin if sin.endswith("\n") else sin + "\n")
            exp = sout if sout.endswith("\n") else sout + "\n"
            if got != exp:
                raise SystemExit(f"sample mismatch {slug}: {got!r} != {exp!r}")
        d = os.path.join(BASE, str(pid))
        if args.skip_existing and all(os.path.exists(os.path.join(d, f"{i}.out")) for i in range(15)):
            print(f"skip {pid} {slug}", flush=True)
            continue
        t0 = time.time()
        tests = GENERATORS[slug]()
        if len(tests) != 15:
            raise SystemExit(f"{slug}: {len(tests)} tests, need 15")
        os.makedirs(d, exist_ok=True)
        os.chmod(d, 0o755)
        max_in = 0
        for i, tin in enumerate(tests):
            if not tin.endswith("\n"):
                tin += "\n"
            tout = solver(tin)
            if not tout.endswith("\n"):
                tout += "\n"
            max_in = max(max_in, len(tin))
            with open(os.path.join(d, f"{i}.in"), "w", encoding="utf-8", newline="\n") as f:
                f.write(tin)
            with open(os.path.join(d, f"{i}.out"), "w", encoding="utf-8", newline="\n") as f:
                f.write(tout)
            os.chmod(os.path.join(d, f"{i}.in"), 0o644)
            os.chmod(os.path.join(d, f"{i}.out"), 0o644)
        with open(os.path.join(d, "fileio.conf"), "w", encoding="utf-8", newline="\n") as f:
            f.write(f"input={meta['infile']}\noutput={meta['outfile']}\n")
        os.chmod(os.path.join(d, "fileio.conf"), 0o644)
        with open(os.path.join(d, "config"), "w", encoding="utf-8", newline="\n") as f:
            f.write(meta["config"])
        os.chmod(os.path.join(d, "config"), 0o644)
        print(f"built {pid} {slug}: 15 tests, max_in={max_in}, {time.time()-t0:.2f}s", flush=True)
    print(f"ALL DONE in {time.time()-total_t0:.2f}s", flush=True)


if __name__ == "__main__":
    main()

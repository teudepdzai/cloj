#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, "/home/judge/onlinejudge/docs/de-thi/_work")
from mang2c_meta import PROBLEMS
from mang2c_solvers import SOLVERS

for m in PROBLEMS:
    solver = SOLVERS[m["slug"]]
    for sin, sout in m["samples"]:
        if sout == "__CARO_OUT__":
            sout = solver(sin).strip()
            print("CARO sample output =", repr(sout))
            continue
        got = solver(sin + "\n").strip()
        exp = sout.strip()
        print(m["slug"], "OK" if got == exp else f"MISMATCH got={got!r} exp={exp!r}")

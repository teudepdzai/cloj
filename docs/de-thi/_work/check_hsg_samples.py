#!/usr/bin/env python3
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hsg_meta, hsg_solvers
bad = 0
for m in hsg_meta.PROBLEMS:
    f = hsg_solvers.SOLVERS[m['slug']]
    for i, (a, b) in enumerate(m['samples']):
        got = f(a if a.endswith('\n') else a + '\n')
        exp = b if b.endswith('\n') else b + '\n'
        if got != exp:
            bad += 1
            print('MISMATCH', m['slug'], i, repr(a), repr(got), repr(exp))
print('bad', bad)

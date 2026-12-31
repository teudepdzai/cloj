#!/usr/bin/env python3
import os, subprocess, tempfile, sys, time
BASE = '/home/judge/onlinejudge/judge/data'
cases = [
    (1253, '/tmp/ref_1253', 'CAU4.INP', 'CAU4.OUT'),
    (1260, '/tmp/ref_1260', 'HCN.INP', 'HCN.OUT'),
    (1271, '/tmp/ref_1271', 'BANSUNG.INP', 'BANSUNG.OUT'),
]
for pid, exe, inf, outf in cases:
    tmax = 0
    for i in range(15):
        with tempfile.TemporaryDirectory() as td:
            with open(f'{BASE}/{pid}/{i}.in', 'rb') as fi, open(f'{td}/{inf}', 'wb') as fo:
                fo.write(fi.read())
            t = time.time()
            subprocess.run([exe], cwd=td, check=True, timeout=20)
            dt = time.time() - t
            tmax = max(tmax, dt)
            got = open(f'{td}/{outf}', 'rb').read()
            exp = open(f'{BASE}/{pid}/{i}.out', 'rb').read()
            if got != exp:
                print('MISMATCH', pid, i, got[:200], exp[:200])
                sys.exit(1)
    print('OK', pid, 'max wall', round(tmax, 3))
print('ALL CPP REFS MATCH')

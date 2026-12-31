#!/usr/bin/env python3
import sys, os, time, argparse
WORK = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, WORK)
from hsg_solvers import SOLVERS
from hsg_meta import PROBLEMS
BASE = '/home/judge/onlinejudge/judge/data'
FIRST = 1238
ap = argparse.ArgumentParser()
ap.add_argument('--only', default='')
ap.add_argument('--max-tests', type=int, default=15)
args = ap.parse_args()
for idx, m in enumerate(PROBLEMS):
    pid = FIRST + idx
    if args.only and args.only not in m['slug']:
        continue
    f = SOLVERS[m['slug']]
    times = []
    for i in range(args.max_tests):
        inp = open(f'{BASE}/{pid}/{i}.in', encoding='utf-8').read()
        t = time.time()
        out = f(inp)
        dt = time.time() - t
        exp = open(f'{BASE}/{pid}/{i}.out', encoding='utf-8').read()
        if out != exp:
            print('MISMATCH', pid, m['slug'], i)
            sys.exit(1)
        times.append(dt)
    print(f'{pid} {m["slug"]}: max={max(times):.3f}s total={sum(times):.3f}s per={[round(x,2) for x in times]}', flush=True)

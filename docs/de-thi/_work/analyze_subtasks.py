#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
BASE = "/home/judge/onlinejudge/judge/data"

def read(pid, i, ext):
    return open(os.path.join(BASE, str(pid), f"{i}.{ext}"), encoding="utf-8").read()

print("===== BUS n thresholds =====")
ns = []
for i in range(50):
    lines = read(1195, i, "in").strip().splitlines()
    n, h = map(int, lines[0].split())
    ns.append(n)
for t in (5, 10, 50, 100, 200, 300, 500):
    ids = [i for i, n in enumerate(ns) if n <= t]
    print(f"n <= {t}: {len(ids)} tests: {ids}")

print("===== ROBOT n thresholds =====")
ns = []
ds = []
for i in range(50):
    lines = read(1196, i, "in").strip().splitlines()
    n, d = map(int, lines[0].split())
    ns.append(n); ds.append(d)
for t in (10, 50, 100, 200, 300, 500, 800):
    ids = [i for i, n in enumerate(ns) if n <= t]
    print(f"n <= {t}: {len(ids)} tests: {ids}")
for i in range(10):
    lines = read(1196, i, "in").strip().splitlines()
    n, d = map(int, lines[0].split())
    vs = list(map(int, lines[1].split()))
    print(i, "n=", n, "d=", d, "v=", vs[:20], "out=", read(1196, i, "out").strip())
for i in (7, 8, 9, 32, 42, 48):
    lines = read(1196, i, "in").strip().splitlines()
    n, d = map(int, lines[0].split())
    vs = list(map(int, lines[1].split()))
    print(i, "n=", n, "d=", d, "v[:15]=", vs[:15], "vuniq=", len(set(vs)), "out=", read(1196, i, "out").strip())

print("===== TICH thresholds =====")
rows = []
for i in range(50):
    a, b, c = map(int, read(1194, i, "in").split())
    rows.append((i, a, b, c, b - a + 1))
for cond_name, cond in [
    ("len<=15", lambda a,b,c,l: l <= 15),
    ("len>15 and c<=10", lambda a,b,c,l: l > 15 and c <= 10),
    ("len>15 and c>10", lambda a,b,c,l: l > 15 and c > 10),
    ("len>15", lambda a,b,c,l: l > 15),
    ("a<=20 and b<=20", lambda a,b,c,l: a <= 20 and b <= 20),
    ("c<=1000", lambda a,b,c,l: c <= 1000),
]:
    ids = [i for i,a,b,c,l in rows if cond(a,b,c,l)]
    print(f"{cond_name}: {len(ids)} tests: {ids}")

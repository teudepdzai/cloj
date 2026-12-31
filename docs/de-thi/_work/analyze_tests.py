#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os

BASE = "/home/judge/onlinejudge/judge/data"

def read(pid, i, ext):
    p = os.path.join(BASE, str(pid), f"{i}.{ext}")
    return open(p, encoding="utf-8").read()

print("===== 1193 TONG =====")
for i in range(50):
    s = read(1193, i, "in").strip()
    out = read(1193, i, "out").strip()
    try:
        v = int(s)
    except Exception:
        v = None
    print(f"{i:2d} len={len(s):3d} N<=2e9={v is not None and v <= 2*10**9} first20={s[:20]!r} out={out}")

print("===== 1194 TICH =====")
for i in range(50):
    parts = read(1194, i, "in").split()
    a, b, c = map(int, parts)
    out = read(1194, i, "out").strip()
    print(f"{i:2d} a={a:5d} b={b:5d} c={c:10d} len={b-a+1:5d} out={out}")

print("===== 1195 BUS =====")
for i in range(50):
    lines = read(1195, i, "in").strip().splitlines()
    n, h = map(int, lines[0].split())
    out = read(1195, i, "out").strip()
    vals = []
    ok = True
    for ln in lines[1:]:
        a, b = map(int, ln.split())
        vals.extend([a, b])
    maxab = max(vals) if vals else 0
    print(f"{i:2d} n={n:4d} h={h:3d} lines={len(lines):4d} maxab={maxab:3d} out={out}")

print("===== 1196 ROBOT =====")
for i in range(50):
    lines = read(1196, i, "in").strip().splitlines()
    n, d = map(int, lines[0].split())
    vs = list(map(int, lines[1].split())) if len(lines) > 1 else []
    out = read(1196, i, "out").strip()
    print(f"{i:2d} n={n:4d} d={d:10d} lenv={len(vs):4d} vmax={max(vs) if vs else 0:4d} out={out}")

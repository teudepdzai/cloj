#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Loi giai tham chieu cho 4 bai de THCS 2017."""


def solve_dem_so(inp):
    n, k = map(int, inp.split()[:2])
    cnt = [0] * (n + 1)
    for d in range(1, n + 1):
        for m in range(d, n + 1, d):
            cnt[m] += 1
    return str(sum(1 for x in range(1, n + 1) if cnt[x] == k)) + "\n"


def solve_sieu_thi(inp):
    data = list(map(int, inp.split()))
    n, k = data[0], data[1]
    a = sorted(data[2:2 + n], reverse=True)
    ans = 0
    for i, v in enumerate(a):
        if (i + 1) % k != 0:
            ans += v
    return str(ans) + "\n"


def solve_bien_doi_xau(inp):
    lines = inp.strip().splitlines()
    n = int(lines[0].strip())
    strings = [lines[1 + i].strip() for i in range(n)]
    target = lines[1 + n].strip()
    d = len(target)
    for k in range(d):
        if all(strings[i][k] != target[k] for i in range(n)):
            return "-1\n"
    ans = min(sum(1 for k in range(d) if strings[i][k] != target[k]) for i in range(n))
    return str(ans) + "\n"


def solve_duong_bang(inp):
    data = list(map(int, inp.split()))
    m, n = data[0], data[1]
    d, r, h = data[2], data[3], data[4]
    vals = data[5:]
    cost = [[abs(vals[i * n + j] - h) for j in range(n)] for i in range(m)]
    ps = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m):
        acc = 0
        row = cost[i]
        for j in range(n):
            acc += row[j]
            ps[i + 1][j + 1] = ps[i][j + 1] + acc

    def rect_sum(r1, c1, r2, c2):
        return ps[r2][c2] - ps[r1][c2] - ps[r2][c1] + ps[r1][c1]

    best = None
    # huong 1: cao d, rong r
    if m >= d and n >= r:
        for i in range(m - d + 1):
            for j in range(n - r + 1):
                s = rect_sum(i, j, i + d, j + r)
                if best is None or s < best:
                    best = s
    # huong 2: cao r, rong d
    if m >= r and n >= d:
        for i in range(m - r + 1):
            for j in range(n - d + 1):
                s = rect_sum(i, j, i + r, j + d)
                if best is None or s < best:
                    best = s
    if best is None:
        return "-1\n"
    return str(best) + "\n"


SOLVERS = {
    "dem_so": solve_dem_so,
    "sieu_thi": solve_sieu_thi,
    "bien_doi_xau": solve_bien_doi_xau,
    "duong_bang": solve_duong_bang,
}

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Loi giai tham chieu cho 11 bai contest mang 2 chieu."""


def solve_swap_rows(inp):
    data = list(map(int, inp.split()))
    m, n, k, l = data[0], data[1], data[2], data[3]
    vals = data[4:]
    rows = [vals[i * n:(i + 1) * n] for i in range(m)]
    rows[k - 1], rows[l - 1] = rows[l - 1], rows[k - 1]
    return "\n".join(" ".join(map(str, r)) for r in rows) + "\n"


def solve_football(inp):
    data = list(map(int, inp.split()))
    n = data[0]
    a = [data[1 + i * n:1 + (i + 1) * n] for i in range(n)]
    stats = []
    for i in range(n):
        w = sum(1 for j in range(n) if j != i and a[i][j] == 3)
        d = sum(1 for j in range(n) if j != i and a[i][j] == 1)
        l = sum(1 for j in range(n) if j != i and a[i][j] == 0)
        stats.append((i + 1, 3 * w + d, w, d, l))
    maxp = max(s[1] for s in stats)
    out = []
    for s in stats:
        if s[1] == maxp:
            out.append(" ".join(map(str, s)))
    better = [str(s[0]) for s in stats if s[2] > s[4]]
    out.append(" ".join(better) if better else "0")
    unbeaten = [str(s[0]) for s in stats if s[4] == 0]
    out.append(" ".join(unbeaten) if unbeaten else "0")
    return "\n".join(out) + "\n"


def solve_pascal(inp):
    n = int(inp.split()[0])
    row = [1]
    lines = []
    for i in range(n + 1):
        lines.append(" ".join(map(str, row)))
        row = [1] + [row[j - 1] + row[j] for j in range(1, len(row))] + [1]
    return "\n".join(lines) + "\n"


def solve_col_max_min(inp):
    data = list(map(int, inp.split()))
    m, n = data[0], data[1]
    vals = data[2:]
    cmax = [-10 ** 30] * n
    for i in range(m):
        base = i * n
        for j in range(n):
            v = vals[base + j]
            if v > cmax[j]:
                cmax[j] = v
    mn = min(cmax)
    return " ".join(str(j + 1) for j in range(n) if cmax[j] == mn) + "\n"


def solve_row_sum_max(inp):
    data = list(map(int, inp.split()))
    m, n = data[0], data[1]
    vals = data[2:]
    sums = []
    maxs = []
    for i in range(m):
        r = vals[i * n:(i + 1) * n]
        sums.append(sum(r))
        maxs.append(max(r))
    return " ".join(map(str, sums)) + "\n" + " ".join(map(str, maxs)) + "\n"


def solve_max_submatrix_fixed(inp):
    data = list(map(int, inp.split()))
    m, n, m1, n1 = data[0], data[1], data[2], data[3]
    vals = data[4:]
    a = [vals[i * n:(i + 1) * n] for i in range(m)]
    ps = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m):
        row_acc = 0
        for j in range(n):
            row_acc += a[i][j]
            ps[i + 1][j + 1] = ps[i][j + 1] + row_acc
    best = None
    bi = bj = 0
    for i in range(m - m1 + 1):
        for j in range(n - n1 + 1):
            s = ps[i + m1][j + n1] - ps[i][j + n1] - ps[i + m1][j] + ps[i][j]
            if best is None or s > best:
                best = s
                bi, bj = i, j
    return f"{best}\n{bi + 1} {bj + 1}\n"


def solve_saddle(inp):
    data = list(map(int, inp.split()))
    m, n = data[0], data[1]
    vals = data[2:]
    a = [vals[i * n:(i + 1) * n] for i in range(m)]
    rmax = [max(r) for r in a]
    cmin = [min(a[i][j] for i in range(m)) for j in range(n)]
    out = []
    for i in range(m):
        for j in range(n):
            if a[i][j] == rmax[i] and a[i][j] == cmin[j]:
                out.append(f"{i + 1} {j + 1}")
    return ("\n".join(out) if out else "0") + "\n"


def solve_lat_gach(inp):
    data = list(map(int, inp.split()))
    m, n = data[0], data[1]
    vals = data[2:2 + m * n]
    cnt = [0, 0, 0, 0]
    for v in vals:
        cnt[v] += 1
    return " ".join(map(str, cnt)) + "\n"


def solve_symmetric_submatrix(inp):
    data = list(map(int, inp.split()))
    N = data[0]
    vals = data[1:]
    a = [vals[i * N:(i + 1) * N] for i in range(N)]
    for d in range(N, 0, -1):
        for i in range(N - d + 1):
            for j in range(N - d + 1):
                ok = True
                for x in range(d):
                    row = a[i + x]
                    for y in range(x + 1, d):
                        if row[j + y] != a[i + y][j + x]:
                            ok = False
                            break
                    if not ok:
                        break
                if ok:
                    return f"{i + 1} {j + 1} {d}\n"
    return "1 1 1\n"


def solve_caro(inp):
    lines = inp.strip().splitlines()
    N = int(lines[0].strip())
    g = [lines[1 + i].strip() for i in range(N)]
    best = 0

    def scan(cells):
        nonlocal best
        run = 0
        for v in cells:
            if v == "1":
                run += 1
                if run > best:
                    best = run
            else:
                run = 0

    for i in range(N):
        scan(g[i])
        scan([g[r][i] for r in range(N)])
    for d in range(-(N - 1), N):
        scan([g[i][i - d] for i in range(N) if 0 <= i - d < N])
        scan([g[i][d + (N - 1 - i)] for i in range(N) if 0 <= d + (N - 1 - i) < N])
    return str(best) + "\n"


def solve_max_rect_sum(inp):
    data = list(map(int, inp.split()))
    N = data[0]
    vals = data[1:]
    a = [vals[i * N:(i + 1) * N] for i in range(N)]
    best_key = None
    best_val = 0
    best_rect = (1, 1, 1, 1)
    for top in range(N):
        arr = [0] * N
        for bottom in range(top, N):
            h = bottom - top + 1
            row = a[bottom]
            for j in range(N):
                arr[j] += row[j]
            # Kadane, uu tien left nho nhat khi bang tong
            cur = 0
            start = 0
            for c in range(N):
                if cur < 0:
                    cur = arr[c]
                    start = c
                else:
                    cur += arr[c]
                key = (-cur, top, start, h, c - start + 1)
                if best_key is None or key < best_key:
                    best_key = key
                    best_val = cur
                    best_rect = (top + 1, start + 1, h, c - start + 1)
    r, c, h, w = best_rect
    return f"{r} {c} {h} {w}\n{best_val}\n"


SOLVERS = {
    "swap_rows": solve_swap_rows,
    "football": solve_football,
    "pascal": solve_pascal,
    "col_max_min": solve_col_max_min,
    "row_sum_max": solve_row_sum_max,
    "max_submatrix_fixed": solve_max_submatrix_fixed,
    "saddle": solve_saddle,
    "lat_gach": solve_lat_gach,
    "symmetric_submatrix": solve_symmetric_submatrix,
    "caro": solve_caro,
    "max_rect_sum": solve_max_rect_sum,
}

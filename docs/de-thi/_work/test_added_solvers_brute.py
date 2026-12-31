#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Đối chiếu 6 lời giải mới với brute force trên các ca nhỏ ngẫu nhiên."""
import random
import re
import sys

sys.path.insert(0, "/home/judge/onlinejudge/docs/de-thi/_work")
from hsg_solvers import SOLVERS


def brute_delrow(inp):
    lines = inp.strip().splitlines()
    n, m = map(int, lines[0].split())
    rows = lines[1:1 + n]
    best = 0
    for k in range(0, n):
        cols = ["".join(rows[r][c] for r in range(k, n)) for c in range(m)]
        if len(set(cols)) == m:
            best = k
    return str(best) + "\n"


def brute_cathinh(inp):
    m, n, k = map(int, inp.split())
    # Quy hoạch lưới nhỏ: duyệt các ô theo thứ tự, thử đặt hình vuông hoặc bỏ ô.
    grid = [[False] * n for _ in range(m)]
    best = 0

    def dfs(pos, cnt):
        nonlocal best
        while pos < m * n:
            r, c = divmod(pos, n)
            if not grid[r][c]:
                break
            pos += 1
        if pos == m * n:
            if cnt > best:
                best = cnt
            return
        if cnt + (m * n - pos) // (k * k) <= best:
            return
        r, c = divmod(pos, n)
        dfs(pos + 1, cnt)
        if r + k <= m and c + k <= n:
            ok = True
            for i in range(r, r + k):
                for j in range(c, c + k):
                    if grid[i][j]:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                for i in range(r, r + k):
                    for j in range(c, c + k):
                        grid[i][j] = True
                dfs(pos + 1, cnt + 1)
                for i in range(r, r + k):
                    for j in range(c, c + k):
                        grid[i][j] = False

    dfs(0, 0)
    return str(m * n - best * k * k) + "\n"


def brute_machdna(inp):
    s = inp.strip()
    out = []
    comp = {"A": "T", "T": "A", "G": "C", "C": "G"}
    for num, ch in re.findall(r"(\d+)([ATGC])", s):
        out.append(comp[ch] * int(num))
    return "".join(out) + "\n"


def brute_dayden(inp):
    data = list(map(int, inp.split()))
    n, m, q, k = data[:4]
    xs = data[4:4 + m]
    ps = data[4 + m:4 + m + q]
    bulbs = [0] * n
    for x in xs:
        for j in range(max(1, x - k), min(n, x + k) + 1):
            bulbs[j - 1] ^= 1
    return "\n".join("D" if bulbs[p - 1] else "V" for p in ps) + "\n"


def brute_trochoi(inp):
    data = list(map(int, inp.split()))
    n, q = data[0], data[1]
    pos = 2
    grid = [[r * n + c + 1 for c in range(n)] for r in range(n)]
    loc = {}
    for r in range(n):
        for c in range(n):
            loc[grid[r][c]] = (r, c)
    out = []
    for _ in range(q):
        p, x, y = data[pos], data[pos + 1], data[pos + 2]
        pos += 3
        r, c = loc[p]
        x -= 1
        y -= 1
        right = (y - c) % n
        left = (c - y) % n
        if right <= left:
            moves = right
            if right:
                old = grid[r][:]
                for j in range(n):
                    grid[r][(j + right) % n] = old[j]
                for j in range(n):
                    loc[grid[r][j]] = (r, j)
        else:
            moves = left
            if left:
                old = grid[r][:]
                for j in range(n):
                    grid[r][(j - left) % n] = old[j]
                for j in range(n):
                    loc[grid[r][j]] = (r, j)
        r, c = loc[p]
        down = (x - r) % n
        up = (r - x) % n
        if down <= up:
            moves += down
            if down:
                old = [grid[i][y] for i in range(n)]
                for i in range(n):
                    grid[(i + down) % n][y] = old[i]
                for i in range(n):
                    loc[grid[i][y]] = (i, y)
        else:
            moves += up
            if up:
                old = [grid[i][y] for i in range(n)]
                for i in range(n):
                    grid[(i - up) % n][y] = old[i]
                for i in range(n):
                    loc[grid[i][y]] = (i, y)
        out.append(str(moves))
    return "\n".join(out) + "\n"


def brute_muahang(inp):
    data = list(map(int, inp.split()))
    n, m = data[0], data[1]
    a = data[2:2 + n]
    t = data[2 + n:2 + 2 * n]
    INF = 10**30
    dp = [INF] * n
    for i in range(n):
        if a[i] == 1:
            dp[i] = t[i]
    for prod in range(2, m + 1):
        ndp = [INF] * n
        for i in range(n):
            if a[i] != prod:
                continue
            best = INF
            for j in range(n):
                v = dp[j] + abs(i - j) + t[i]
                if v < best:
                    best = v
            ndp[i] = best
        dp = ndp
    return str(min(dp)) + "\n"


def main():
    rng = random.Random(424242)
    # DELROW
    for _ in range(250):
        n = rng.randint(1, 8)
        m = rng.randint(1, min(8, 4 ** n))
        while True:
            rows = ["".join(rng.choice("abcd") for _ in range(m)) for _ in range(n)]
            cols = ["".join(rows[r][c] for r in range(n)) for c in range(m)]
            if len(set(cols)) == m:
                break
        inp = f"{n} {m}\n" + "\n".join(rows) + "\n"
        got = SOLVERS["hsg2021_b3_delrow"](inp)
        exp = brute_delrow(inp)
        assert got == exp, ("DELROW", inp, got, exp)
    # CATHINH
    for m in range(1, 5):
        for n in range(1, 5):
            for k in range(1, 5):
                inp = f"{m}\n{n}\n{k}\n"
                got = SOLVERS["hsg2024_2025_b1_cathinh"](inp)
                exp = brute_cathinh(inp) if k > 1 else "0\n"
                assert got == exp, ("CATHINH", m, n, k, got, exp)
    # MACHDNA
    for _ in range(200):
        bases = "ATGC"
        parts = []
        for _ in range(rng.randint(1, 20)):
            base = rng.choice(bases)
            if parts and parts[-1][-1] == base:
                base = rng.choice([b for b in bases if b != base])
            cnt = rng.randint(1, 12)
            parts.append(f"{cnt}{base}")
        inp = "".join(parts)
        got = SOLVERS["hsg2024_2025_b2_machdna"](inp + "\n")
        exp = brute_machdna(inp + "\n")
        assert got == exp, ("MACHDNA", inp, got, exp)
    # DAYDEN
    for _ in range(250):
        n = rng.randint(1, 30)
        m = rng.randint(1, 30)
        q = rng.randint(1, 30)
        k = rng.randint(0, n)
        xs = [rng.randint(1, n) for _ in range(m)]
        ps = [rng.randint(1, n) for _ in range(q)]
        inp = f"{n} {m} {q} {k}\n" + " ".join(map(str, xs)) + "\n" + " ".join(map(str, ps)) + "\n"
        got = SOLVERS["hsg2024_2025_b3_dayden"](inp)
        exp = brute_dayden(inp)
        assert got == exp, ("DAYDEN", inp, got, exp)
    # TROCHOI
    for _ in range(120):
        n = rng.choice([1, 3, 5, 7])
        q = rng.randint(1, 30)
        qs = [(rng.randint(1, n * n), rng.randint(1, n), rng.randint(1, n)) for _ in range(q)]
        inp = f"{n} {q}\n" + "\n".join(f"{p} {x} {y}" for p, x, y in qs) + "\n"
        got = SOLVERS["hsg2024_2025_b4_trochoi"](inp)
        exp = brute_trochoi(inp)
        assert got == exp, ("TROCHOI", inp, got, exp)
    # MUAHANG
    for _ in range(250):
        n = rng.randint(1, 12)
        m = rng.randint(1, n)
        a = list(range(1, m + 1)) + [rng.randint(1, m) for _ in range(n - m)]
        rng.shuffle(a)
        t = [rng.randint(1, 30) for _ in range(n)]
        inp = f"{n} {m}\n" + " ".join(map(str, a)) + "\n" + " ".join(map(str, t)) + "\n"
        got = SOLVERS["hsg2024_2025_b5_muahang"](inp)
        exp = brute_muahang(inp)
        assert got == exp, ("MUAHANG", inp, got, exp)
    print("ALL ADDED BRUTE CHECKS PASSED")


if __name__ == "__main__":
    main()

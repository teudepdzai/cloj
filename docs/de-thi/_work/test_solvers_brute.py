#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys, os, random, math, itertools
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hsg_solvers import SOLVERS as S

rng = random.Random(12345)
def chk(name, inp, exp):
    got = S[name](inp if inp.endswith('\n') else inp + '\n').strip()
    if got != str(exp).strip():
        raise AssertionError(f"{name} mismatch inp={inp!r} got={got!r} exp={exp!r}")

# 2015 b1
for _ in range(300):
    a = rng.randint(1, 30); b = rng.randint(1, 30); c = rng.randint(1, 200)
    exp = sum(1 for x in range(1, c // a + 1) if (c - a * x) > 0 and (c - a * x) % b == 0)
    chk('hsg2015_b1_phuong_trinh', f"{a} {b} {c}", exp)

# 2015 b2
for _ in range(200):
    n = rng.randint(1, 9); h = rng.randint(1, 20)
    a = [rng.randint(-30, 30) for _ in range(n)]
    sa = sorted(a)
    INF = 10**9
    dp = [INF] * (n + 1); dp[0] = 0
    for i in range(1, n + 1):
        for j in range(i):
            if sa[i - 1] - sa[j] <= h:
                dp[i] = min(dp[i], dp[j] + 1)
    chk('hsg2015_b2_chia_nhom', f"{n} {h}\n" + "\n".join(map(str, a)), dp[n])

# 2015 b3
def factor(x):
    f = []; d = 2
    while d * d <= x:
        while x % d == 0:
            f.append(d); x //= d
        d += 1
    if x > 1: f.append(x)
    return list(map(str, f))
for _ in range(100):
    t = rng.randint(2, 500)
    fs = factor(t)
    exp = max(int(''.join(p)) for p in set(itertools.permutations(fs)))
    chk('hsg2015_b3_max_x', str(t), exp)

# 2016 b1
for _ in range(100):
    a = rng.randint(1, 20); b = rng.randint(a, 50); c = rng.randint(1, 1000)
    p = 1
    for x in range(a, b + 1): p = p * x % c
    chk('hsg2016_b1_tich_du', f"{a} {b} {c}", p)

# 2016 b2
for _ in range(100):
    n = rng.randint(1, 20); a = [rng.randint(1, 1000) for _ in range(n)]
    out = [max(a[:i + 1]) for i in range(n)]
    chk('hsg2016_b2_diem_thuong', f"{n}\n" + " ".join(map(str, a)), " ".join(map(str, out)))

# 2016 b3
for _ in range(150):
    n = rng.randint(1, 7); x = ''.join(rng.choice('abc') for _ in range(n))
    rots = sorted(set(x[i:] + x[:i] for i in range(n)))
    k = rng.randint(1, n + 2)
    exp = rots[k - 1] if k <= len(rots) else -1
    chk('hsg2016_b3_tim_xau', f"{k}\n{x}", exp)

# 2016 b4 sample already; random compare against run-based logic
for _ in range(100):
    m = rng.randint(1, 7); n = rng.randint(1, 7); t = rng.randint(1, 5)
    a = [[rng.randint(0, 3) for _ in range(n)] for _ in range(m)]
    mark = [[False] * n for _ in range(m)]
    for i in range(m):
        for j in range(n):
            v = a[i][j]
            if v == 0: continue
            if j + t <= n and all(a[i][c] == v for c in range(j, j + t)):
                for c in range(j, j + t): mark[i][c] = True
            if i + t <= m and all(a[r][j] == v for r in range(i, i + t)):
                for r in range(i, i + t): mark[r][j] = True
    exp = sum(1 for i in range(m) for j in range(n) if a[i][j] != 0 and not mark[i][j])
    inp = f"{m} {n} {t}\n" + "\n".join(" ".join(map(str, r)) for r in a)
    chk('hsg2016_b4_di_chuyen_cay', inp, exp)

# 2018 b1
def isp(x):
    if x < 2: return False
    d = 2
    while d * d <= x:
        if x % d == 0: return False
        d += 1
    return True
def sumsq(x): return sum(int(c) ** 2 for c in str(x))
for _ in range(100):
    n = rng.randint(1, 100000)
    x = n + 1
    while not isp(sumsq(x)): x += 1
    chk('hsg2018_b1_so_dac_biet', str(n), x)

# 2018 b2
for _ in range(100):
    n = rng.randint(1, 30); a = rng.sample(range(-50, 51), n)
    exp = sum(1 for i in range(n) for j in range(i + 1, n) if a[i] + a[j] == 0)
    chk('hsg2018_b2_tang_qua', f"{n}\n" + " ".join(map(str, a)), exp)

# 2018 b3
for _ in range(200):
    lx = rng.randint(1, 10); ly = rng.randint(1, 10)
    X = ''.join(rng.choice('0123456789ab') for _ in range(lx))
    Y = ''.join(rng.choice('0123456789ab') for _ in range(ly))
    best = 0
    for i in range(lx):
        for j in range(i + 1, lx + 1):
            sub = X[i:j]
            if sub.isdigit() and sub in Y:
                best = max(best, int(sub))
    # canonical output for best; skip ambiguous zero-only if any
    if best == 0:
        # ensure solver returns "0"; acceptable canonical
        pass
    chk('hsg2018_b3_xau_chung', f"{X}\n{Y}", str(best))

# 2018 b4
for _ in range(100):
    m = rng.randint(1, 8); n = rng.randint(1, 8); k = rng.randint(1, m * n)
    a = [rng.randint(1, 10) for _ in range(m * n)]
    from collections import Counter
    exp = sum(sorted(Counter(a).values(), reverse=True)[:k])
    chk('hsg2018_b4_lat_o', f"{m} {n} {k}\n" + " ".join(map(str, a)), exp)

# 2020 b1
for _ in range(100):
    n = rng.randint(1, 50); fact = math.factorial(n); s = str(fact)
    k = rng.randint(1, len(s))
    chk('hsg2020_b1_k_chu_so', f"{n} {k}", s[:k])

# 2020 b2
for _ in range(100):
    n = rng.randint(1, 30); a = [rng.randint(1, 20) for _ in range(n)]
    chk('hsg2020_b2_chu_de', f"{n}\n" + " ".join(map(str, a)), len(set(a)))

# 2020 b3
def prime_sieve(n):
    p = [True] * (n + 1); p[0] = p[1] = False
    for i in range(2, int(n ** .5) + 1):
        if p[i]:
            for j in range(i * i, n + 1, i): p[j] = False
    return p
PS = prime_sieve(100000)
def maxprime(s):
    best = 0
    for i in range(len(s)):
        v = 0
        for j in range(i, len(s)):
            if not s[j].isdigit(): break
            v = v * 10 + int(s[j])
            if v >= 100000: break
            if PS[v]: best = max(best, v)
    return best
for _ in range(200):
    L = rng.randint(1, 15)
    while True:
        s = ''.join(rng.choice('0123456789abc#') for _ in range(L))
        ep = maxprime(s)
        if ep > 0: break
    chk('hsg2020_b3_nt_lon_nhat', s, ep)

# 2020 b4 brute lex
for _ in range(60):
    n = rng.randint(1, 3); m = rng.randint(1, 20)
    items = [(rng.randint(1, 8), rng.randint(1, 12), rng.randint(1, 4)) for _ in range(n)]
    best = [None]
    def rec(i, cap, val, ks):
        if i == n:
            cand = (val, tuple(ks))
            b = best[0]
            if b is None or cand[0] > b[0] or (cand[0] == b[0] and cand[1] > b[1]):
                best[0] = cand
            return
        x, y, z = items[i]
        for k in range(min(z, cap // x) + 1):
            rec(i + 1, cap - k * x, val + k * y, ks + [k])
    rec(0, m, 0, [])
    inp = f"{n} {m}\n" + "\n".join(f"{x} {y} {z}" for x, y, z in items)
    chk('hsg2020_b4_mua_hang', inp, str(best[0][0]) + "\n" + "\n".join(map(str, best[0][1])))

# 2021 b1
for _ in range(100):
    a, b, c = [rng.randint(-100, 100) for _ in range(3)]; M = rng.randint(1, 100)
    chk('hsg2021_b1_maxpro', f"{a} {b} {c} {M}", max(a * b, a * c, b * c) % M)

# 2021 b2
for _ in range(80):
    n = rng.randint(1, 20)
    grid = [[rng.choice(['X', '0', 'X']) for _ in range(n)] for _ in range(n)]
    counts = [sum(1 for i in range(n) if grid[i][j] == 'X') for j in range(n)]
    mx = max(counts); ppl = [str(j + 1) for j in range(n) if counts[j] == mx]
    inp = f"{n}\n" + "\n".join(" ".join(r) for r in grid)
    chk('hsg2021_b2_vote', inp, f"{len(ppl)} {mx}\n" + " ".join(ppl))

# 2021 b4 ITABLE
for _ in range(100):
    N = rng.randint(1, 8); T = rng.randint(1, 10)
    ops = []
    for _ in range(T):
        k = rng.choice([1, 2]); rc = rng.randint(1, N); x = rng.randint(1, N); y = rng.randint(1, N)
        ops.append((k, rc, x, y))
    Q = rng.randint(1, 10); qs = [(rng.randint(1, N), rng.randint(1, N)) for _ in range(Q)]
    grid = [[0] * (N + 1) for _ in range(N + 1)]
    for k, rc, x, y in ops:
        if x > y: x, y = y, x
        for p in range(x, y + 1):
            d = min(p - x + 1, y - p + 1)
            if k == 1: grid[rc][p] += d
            else: grid[p][rc] += d
    exp = "\n".join(str(grid[u][v]) for u, v in qs)
    lines = [f"{N} {T}"] + [f"{k} {rc} {x} {y}" for k, rc, x, y in ops] + [str(Q)] + [f"{u} {v}" for u, v in qs]
    chk('hsg2021_b4_itable', "\n".join(lines), exp)

# 2022 b1 DRB
for _ in range(200):
    S1, S2 = rng.sample(range(1, 50), 2); V1 = rng.randint(1, 20); V2 = rng.randint(1, 20)
    if S1 == S2: continue
    num = S2 - S1; den = V1 - V2
    if den == 0 or num == 0: exp = -1
    else:
        t = Fraction(num, den)
        exp = math.floor(t) if t > 0 else -1
    chk('hsg2022_b1_drb', f"{S1}\n{V1}\n{S2}\n{V2}", exp)

# 2022 b2 ARN
for _ in range(200):
    Ss = ''.join(rng.choice('AUGX') for _ in range(rng.randint(1, 20)))
    X = ''.join(rng.choice('AUGX') for _ in range(rng.randint(1, 5)))
    # brute DP on positions
    n = len(Ss); m = len(X)
    dp = [0] * (n + 1)
    for i in range(1, n + 1):
        dp[i] = dp[i - 1]
        if i >= m and Ss[i - m:i] == X:
            dp[i] = max(dp[i], dp[i - m] + 1)
    chk('hsg2022_b2_arn', f"{Ss}\n{X}", dp[n])

# 2022 b3 TBG
for _ in range(200):
    X, Y, Z = rng.randint(1, 15), rng.randint(1, 15), rng.randint(1, 15)
    t = 0
    while Y * (t + Z) < X * Z: t += 1
    chk('hsg2022_b3_tbg', f"{X} {Y} {Z}", t)

# 2022 b4 HCN brute
for _ in range(500):
    N = rng.randint(1, 6); M = rng.randint(1, 6)
    cells = [(i, j) for i in range(1, N + 1) for j in range(1, M + 1)]
    K = rng.randint(0, min(len(cells), 7))
    pts = rng.sample(cells, K)
    g = [[0] * (M + 1) for _ in range(N + 1)]
    for i, j in pts: g[i][j] = 1
    best = 0
    for t in range(1, N + 1):
        for b in range(t, N + 1):
            for l in range(1, M + 1):
                for r in range(l, M + 1):
                    if sum(g[i][j] for i in range(t, b + 1) for j in range(l, r + 1)) == 1:
                        best = max(best, (b - t + 1) * (r - l + 1))
    inp = f"{N} {M} {K}" + ("" if K == 0 else "\n" + "\n".join(f"{i} {j}" for i, j in pts))
    chk('hsg2022_b4_hcn', inp, best)

# 2022 b5 VNI brute DP
for _ in range(150):
    n = rng.randint(1, 8); a = [rng.randint(1, 12) for _ in range(n)]
    # dp day index from T to n, inventory -> max cash
    ansT = []
    for T in range(1, n + 1):
        # state at start of day i: map inv -> max cash (can inv be > days? cap n)
        states = {0: 0}
        for i in range(T - 1, n):
            ns = {}
            for inv, cash in states.items():
                # nothing
                ns[inv] = max(ns.get(inv, -10**9), cash)
                # buy 1
                ns[inv + 1] = max(ns.get(inv + 1, -10**9), cash - a[i])
                # sell any k 1..inv
                for k in range(1, inv + 1):
                    ns[inv - k] = max(ns.get(inv - k, -10**9), cash + k * a[i])
            states = ns
        ansT.append(states.get(0, 0))
    q = n
    inp = f"{n}\n" + " ".join(map(str, a)) + f"\n{q}\n" + "\n".join(str(t) for t in range(1, n + 1))
    chk('hsg2022_b5_vni', inp, "\n".join(map(str, ansT)))

# 2023 b1/b2/b3/b4/b5
for _ in range(100):
    A = rng.randint(0, 100); B = rng.randint(0, 100)
    chk('hsg2023_b1_hoahoc', f"{A} {B}", min(A // 3, B // 2))
for _ in range(100):
    g = rng.randint(2, 200)
    A = g * rng.randint(1, 10); B = g * rng.randint(1, 10)
    g = math.gcd(A, B)
    divs = [d for d in range(1, g + 1) if g % d == 0]
    exp = divs[-2]
    chk('hsg2023_b2_uocchung', f"{A} {B}", exp)
for _ in range(100):
    N = rng.randint(1, 8); M = rng.randint(1, 12)
    items = [(rng.randint(1, 15), rng.randint(1, 15)) for _ in range(N)]
    # brute choose bonus set up to M, then rest at max e
    best = 0
    for mask in range(1 << N):
        if bin(mask).count('1') > M: continue
        s = sum(items[i][0] + items[i][1] for i in range(N) if mask >> i & 1)
        s += (M - bin(mask).count('1')) * max(e for _, e in items)
        best = max(best, s)
    inp = f"{N} {M}\n" + "\n".join(f"{s} {e}" for s, e in items)
    chk('hsg2023_b3_trochoi', inp, best)
for _ in range(150):
    N = rng.randint(1, 6); M = rng.randint(1, 6); K = rng.randint(1, 8)
    grid = [[rng.randint(1, 20) for _ in range(M)] for _ in range(N)]
    Q = rng.randint(1, 5); qs = [rng.randint(0, K - 1) for _ in range(Q)]
    exps = []
    for X in qs:
        dp = [[-10**9] * M for _ in range(N)]
        for i in range(N):
            for j in range(M):
                gain = 1 if grid[i][j] % K == X else 0
                if i == 0 and j == 0: dp[i][j] = gain
                else:
                    best = -10**9
                    if i > 0: best = max(best, dp[i - 1][j])
                    if j > 0: best = max(best, dp[i][j - 1])
                    if i > 0 and j > 0: best = max(best, dp[i - 1][j - 1])
                    dp[i][j] = best + gain
        exps.append(dp[N - 1][M - 1])
    inp = f"{N} {M} {Q} {K}\n" + "\n".join(" ".join(map(str, r)) for r in grid) + "\n" + "\n".join(map(str, qs))
    chk('hsg2023_b4_robot', inp, "\n".join(map(str, exps)))
for _ in range(150):
    N = rng.randint(1, 15); MOD = 10**9 + 7
    intervals = []
    for _ in range(N):
        l = rng.randint(1, 30); r = rng.randint(l, 30)
        intervals.append((l, r))
    comps = []  # [minL,maxR,size]
    exps = []
    for l, r in intervals:
        keep = []; hit = [l, r, 1]
        for a, b, sz in comps:
            if not (b < l or r < a):
                hit[0] = min(hit[0], a); hit[1] = max(hit[1], b); hit[2] += sz
            else:
                keep.append([a, b, sz])
        keep.append(hit); comps = keep
        prod = 1
        for _, _, sz in comps: prod = prod * sz % MOD
        exps.append(prod)
    inp = f"{N}\n" + "\n".join(f"{l} {r}" for l, r in intervals)
    chk('hsg2023_b5_doantot', inp, "\n".join(map(str, exps)))

# 2025 b1..b5
for _ in range(100):
    N = rng.randint(1, 1000); K = rng.randint(1, 200)
    exp = -1 if N < 7 * K else N - 7 * K
    chk('hsg2025_b1_choxuan', f"{N}\n{K}", exp)
for _ in range(100):
    N = rng.randint(1, 20); K = rng.randint(1, 20)
    a = rng.sample(range(-30, 31), N)
    s = set(a)
    exp = sum(1 for v in a if v - K in s and v + K in s)
    chk('hsg2025_b2_canbang', f"{N} {K}\n" + " ".join(map(str, a)), exp)
for _ in range(150):
    n = rng.randint(1, 25); ss = ''.join(rng.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(n))
    Q = rng.randint(1, 10); qs = []
    for _ in range(Q):
        l = rng.randint(1, n); r = rng.randint(l, n); qs.append((l, r))
    exps = []
    for l, r in qs:
        u = sorted(set(ss[l - 1:r]))
        best = 0
        for i in range(len(u)):
            for j in range(i + 1, len(u)):
                d = abs(ord(u[i]) - ord(u[j])); best = max(best, min(d, 26 - d))
        exps.append(best)
    inp = ss + f"\n{Q}\n" + "\n".join(f"{l} {r}" for l, r in qs)
    chk('hsg2025_b3_khoangcach', inp, "\n".join(map(str, exps)))
for _ in range(200):
    n = rng.randint(1, 10); a = [rng.randint(-10, 10) for _ in range(n)]; SS = rng.randint(-10, 20)
    total = sum(a)
    if total <= SS: exp = 0
    else:
        need = total - SS; exp = n + 1
        for i in range(n):
            sm = 0
            for j in range(i, n):
                sm += a[j]
                if sm >= need: exp = min(exp, j - i + 1)
        if exp == n + 1: exp = -1
    chk('hsg2025_b4_xoadoan', f"{n}\n" + " ".join(map(str, a)) + f"\n{SS}", exp)
def can_direct(X, A, K):
    n = len(A); dmg = [0] * n; shots = 0
    for i in range(n):
        rem = A[i] - dmg[i]
        if rem > 0:
            t = (rem + X - 1) // X
            shots += t
            if shots > K: return False
            for j in range(i, n):
                val = X - (j - i) * (j - i)
                if val <= 0: break
                dmg[j] += t * val
    return shots <= K
for _ in range(300):
    n = rng.randint(1, 5); K = rng.randint(1, 5); A = [rng.randint(1, 12) for _ in range(n)]
    hi = max(A[j] + j * j for j in range(n))
    exp = hi
    for X in range(1, hi + 1):
        if can_direct(X, A, K): exp = X; break
    chk('hsg2025_b5_bansung', f"{n} {K}\n" + " ".join(map(str, A)), exp)

print("ALL BRUTE CHECKS PASSED")

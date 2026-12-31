#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Loi giai tham chieu cho 40 bai HSG Ha Noi (2015-2017, 2018-2022, 2023-2024, 2024-2025, 2025-2026)."""
import math
import heapq
from bisect import bisect_right, bisect_left
from array import array
from functools import cmp_to_key


# ---------------- 2015 ----------------
def solve_hsg2015_b1_phuong_trinh(inp):
    a, b, c = map(int, inp.split()[:3])
    g = math.gcd(a, b)
    if c % g:
        return "0\n"
    a1, b1, c1 = a // g, b // g, c // g
    hi = (c - b) // a
    if hi < 1:
        return "0\n"
    if b1 == 1:
        return str(hi) + "\n"
    x0 = (c1 * pow(a1 % b1, -1, b1)) % b1
    r = x0 if x0 != 0 else b1
    if r > hi:
        return "0\n"
    return str((hi - r) // b1 + 1) + "\n"


def solve_hsg2015_b2_chia_nhom(inp):
    data = list(map(int, inp.split()))
    n, h = data[0], data[1]
    a = sorted(data[2:2 + n])
    groups = 0
    i = 0
    while i < n:
        groups += 1
        lim = a[i] + h
        i += 1
        while i < n and a[i] <= lim:
            i += 1
    return str(groups) + "\n"


def solve_hsg2015_b3_max_x(inp):
    t = int(inp.strip())
    n = t
    fac = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            fac.append(str(d))
            n //= d
        d = 3 if d == 2 else d + 2
    if n > 1:
        fac.append(str(n))
    if not fac:
        return "1\n"

    def cmp(u, v):
        if u + v > v + u:
            return -1
        if u + v < v + u:
            return 1
        return 0

    fac.sort(key=cmp_to_key(cmp))
    return "".join(fac) + "\n"


def solve_hsg2015_b4_bang_so(inp):
    data = list(map(int, inp.split()))
    m, n = data[0], data[1]
    a = [data[2 + i * n: 2 + (i + 1) * n] for i in range(m)]
    seen = bytearray(m * n)
    comps = 0
    best = 0
    for si in range(m):
        for sj in range(n):
            if seen[si * n + sj]:
                continue
            val = a[si][sj]
            seen[si * n + sj] = 1
            stack = [(si, sj)]
            cnt = 0
            while stack:
                x, y = stack.pop()
                cnt += 1
                for dx in (-1, 0, 1):
                    nx = x + dx
                    if nx < 0 or nx >= m:
                        continue
                    for dy in (-1, 0, 1):
                        if dx == 0 and dy == 0:
                            continue
                        ny = y + dy
                        if ny < 0 or ny >= n:
                            continue
                        if not seen[nx * n + ny] and a[nx][ny] == val:
                            seen[nx * n + ny] = 1
                            stack.append((nx, ny))
            if cnt >= 2:
                comps += 1
                if cnt > best:
                    best = cnt
    return f"{comps}\n{best}\n"


# ---------------- 2016 ----------------
def solve_hsg2016_b1_tich_du(inp):
    a, b, c = map(int, inp.split()[:3])
    ans = 1 % c
    for x in range(a, b + 1):
        ans = (ans * (x % c)) % c
        if ans == 0:
            break
    return str(ans) + "\n"


def solve_hsg2016_b2_diem_thuong(inp):
    data = list(map(int, inp.split()))
    n = data[0]
    a = data[1:1 + n]
    out = []
    cur = 0
    for v in a:
        if v > cur:
            cur = v
        out.append(str(cur))
    return " ".join(out) + "\n"


def solve_hsg2016_b3_tim_xau(inp):
    lines = inp.splitlines()
    k = int(lines[0].strip())
    x = lines[1].strip()
    n = len(x)
    rots = sorted(set(x[i:] + x[:i] for i in range(n)))
    if k < 1 or k > len(rots):
        return "-1\n"
    return rots[k - 1] + "\n"


def solve_hsg2016_b4_di_chuyen_cay(inp):
    data = list(map(int, inp.split()))
    m, n, t = data[0], data[1], data[2]
    vals = data[3:]
    a = [vals[i * n:(i + 1) * n] for i in range(m)]
    mark = bytearray(m * n)
    for i in range(m):
        j = 0
        row = a[i]
        while j < n:
            v = row[j]
            k = j + 1
            while k < n and row[k] == v:
                k += 1
            if v != 0 and k - j >= t:
                for c in range(j, k):
                    mark[i * n + c] = 1
            j = k
    for j in range(n):
        i = 0
        while i < m:
            v = a[i][j]
            k = i + 1
            while k < m and a[k][j] == v:
                k += 1
            if v != 0 and k - i >= t:
                for r in range(i, k):
                    mark[r * n + j] = 1
            i = k
    total = 0
    kept = 0
    for i in range(m):
        for j in range(n):
            if a[i][j] != 0:
                total += 1
                if mark[i * n + j]:
                    kept += 1
    return str(total - kept) + "\n"


# ---------------- 2018 ----------------
def _prime_table(limit):
    is_p = bytearray(b"\x01") * (limit + 1)
    if limit >= 0:
        is_p[0] = 0
    if limit >= 1:
        is_p[1] = 0
    i = 2
    while i * i <= limit:
        if is_p[i]:
            is_p[i * i:limit + 1:i] = b"\x00" * (((limit - i * i) // i) + 1)
        i += 1
    return is_p


def solve_hsg2018_b1_so_dac_biet(inp):
    n = int(inp.strip())
    is_p = _prime_table(2000)

    def ok(v):
        s = 0
        while v:
            d = v % 10
            s += d * d
            v //= 10
        return bool(is_p[s])

    x = n + 1
    while not ok(x):
        x += 1
    return str(x) + "\n"


def solve_hsg2018_b2_tang_qua(inp):
    data = list(map(int, inp.split()))
    n = data[0]
    a = data[1:1 + n]
    s = set(a)
    ans = 0
    for x in s:
        if x > 0 and (-x) in s:
            ans += 1
    return str(ans) + "\n"


def solve_hsg2018_b3_xau_chung(inp):
    lines = inp.splitlines()
    X = lines[0].strip()
    Y = lines[1].strip()
    lx, ly = len(X), len(Y)
    prev = [0] * (ly + 1)
    best_len = 0
    best_s = ""
    for i in range(1, lx + 1):
        xi = X[i - 1]
        cur = [0] * (ly + 1)
        if "0" <= xi <= "9":
            for j in range(1, ly + 1):
                if Y[j - 1] == xi:
                    l = prev[j - 1] + 1
                    cur[j] = l
                    if l >= best_len:
                        start = i - l
                        cand = X[start:i]
                        if len(cand) > 1 and cand[0] == "0":
                            cand = cand.lstrip("0") or "0"
                        if (len(cand) > len(best_s) or
                                (len(cand) == len(best_s) and cand > best_s)):
                            best_s = cand
                            best_len = len(best_s)
        prev = cur
    return (best_s if best_s else "0") + "\n"


def solve_hsg2018_b4_lat_o(inp):
    data = list(map(int, inp.split()))
    m, n, k = data[0], data[1], data[2]
    cnt = {}
    for v in data[3:3 + m * n]:
        cnt[v] = cnt.get(v, 0) + 1
    vals = sorted(cnt.values(), reverse=True)
    return str(sum(vals[:k])) + "\n"


# ---------------- 2020 ----------------
def solve_hsg2020_b1_k_chu_so(inp):
    n, k = map(int, inp.split()[:2])
    fact = 1
    for x in range(2, n + 1):
        fact *= x
    return str(fact)[:k] + "\n"


def solve_hsg2020_b2_chu_de(inp):
    data = inp.split()
    n = int(data[0])
    return str(len(set(data[1:1 + n]))) + "\n"


def solve_hsg2020_b3_nt_lon_nhat(inp):
    s = inp.strip()
    is_p = _prime_table(100000)
    best = 0
    n = len(s)
    for i in range(n):
        if s[i] < "0" or s[i] > "9":
            continue
        if s[i] == "0":
            continue
        val = 0
        for j in range(i, min(n, i + 5)):
            c = s[j]
            if c < "0" or c > "9":
                break
            val = val * 10 + (ord(c) - 48)
            if val >= 100000:
                break
            if is_p[val] and val > best:
                best = val
    return str(best) + "\n"


def solve_hsg2020_b4_mua_hang(inp):
    data = list(map(int, inp.split()))
    n, m = data[0], data[1]
    items = []
    p = 2
    for _ in range(n):
        x, y, z = data[p], data[p + 1], data[p + 2]
        p += 3
        items.append((x, y, z))
    old = [0] * (m + 1)
    choices = [None] * n
    for idx in range(n - 1, -1, -1):
        w, v, z = items[idx]
        new = [0] * (m + 1)
        ch = bytearray(m + 1)
        max_r = min(w, m + 1)
        for r in range(max_r):
            T = (m - r) // w
            qs = []
            qv = []
            head = 0
            for t in range(T + 1):
                c = r + t * w
                val = old[c] - t * v
                while len(qs) > head and qv[-1] < val:
                    qs.pop()
                    qv.pop()
                qs.append(t)
                qv.append(val)
                if qs[head] < t - z:
                    head += 1
                s = qs[head]
                new[c] = t * v + qv[head]
                ch[c] = t - s
        choices[idx] = ch
        old = new
    total = old[m]
    ks = []
    cap = m
    for i in range(n):
        k = choices[i][cap]
        ks.append(k)
        cap -= k * items[i][0]
    out = [str(total)]
    out.extend(str(k) for k in ks)
    return "\n".join(out) + "\n"


# ---------------- 2021 ----------------
def solve_hsg2021_b1_maxpro(inp):
    a, b, c, M = map(int, inp.split()[:4])
    best = max(a * b, a * c, b * c)
    return str(best % M) + "\n"


def solve_hsg2021_b2_vote(inp):
    lines = inp.splitlines()
    n = int(lines[0].strip())
    counts = [0] * n
    for i in range(1, n + 1):
        toks = lines[i].split()
        for j, t in enumerate(toks):
            if t == "X":
                counts[j] += 1
    mx = max(counts)
    ppl = [str(i + 1) for i, v in enumerate(counts) if v == mx]
    return f"{len(ppl)} {mx}\n" + " ".join(ppl) + "\n"


def solve_hsg2021_b4_itable(inp):
    data = list(map(int, inp.split()))
    p = 0
    N, T = data[p], data[p + 1]
    p += 2
    row_ev = {}
    col_ev = {}

    def add_seg(evdict, key, l, r, a, b):
        if l > r:
            return
        evdict.setdefault(key, []).append((l, a, b))
        evdict[key].append((r + 1, -a, -b))

    for _ in range(T):
        k, rc, x, y = data[p], data[p + 1], data[p + 2], data[p + 3]
        p += 4
        if x > y:
            x, y = y, x
        mid = (x + y) // 2
        # ascending x..mid: +1*c + (1-x)
        # descending mid+1..y: -1*c + (y+1)
        target = row_ev if k == 1 else col_ev
        add_seg(target, rc, x, mid, 1, 1 - x)
        add_seg(target, rc, mid + 1, y, -1, y + 1)
    Q = data[p]
    p += 1
    row_q = {}
    col_q = {}
    ans = [0] * Q
    for qi in range(Q):
        u, v = data[p], data[p + 1]
        p += 2
        row_q.setdefault(u, []).append((v, qi))
        col_q.setdefault(v, []).append((u, qi))

    def sweep(evdict, qdict):
        for key, qs in qdict.items():
            evs = evdict.get(key)
            if not evs:
                continue
            evs.sort(key=lambda e: e[0])
            qs.sort(key=lambda q: q[0])
            A = 0
            B = 0
            ei = 0
            ne = len(evs)
            for pos, qi in qs:
                while ei < ne and evs[ei][0] <= pos:
                    _, da, db = evs[ei]
                    A += da
                    B += db
                    ei += 1
                ans[qi] += A * pos + B

    sweep(row_ev, row_q)
    sweep(col_ev, col_q)
    return "\n".join(map(str, ans)) + "\n"


# ---------------- 2022 ----------------
def solve_hsg2022_b1_drb(inp):
    S1, V1, S2, V2 = map(int, inp.split()[:4])
    num = S2 - S1
    den = V1 - V2
    if den == 0 or num == 0:
        return "-1\n"
    if (num > 0) == (den > 0):
        return str(num // den) + "\n"
    return "-1\n"


def solve_hsg2022_b2_arn(inp):
    lines = inp.splitlines()
    S = lines[0].strip()
    X = lines[1].strip()
    m = len(X)
    cnt = 0
    i = 0
    n = len(S)
    while i + m <= n:
        if S[i:i + m] == X:
            cnt += 1
            i += m
        else:
            i += 1
    return str(cnt) + "\n"


def solve_hsg2022_b3_tbg(inp):
    X, Y, Z = map(int, inp.split()[:3])
    need = Z * (X - Y)
    if need <= 0:
        return "0\n"
    return str((need + Y - 1) // Y) + "\n"


def solve_hsg2022_b4_hcn(inp):
    data = list(map(int, inp.split()))
    N, M, K = data[0], data[1], data[2]
    pts = []
    p = 3
    for _ in range(K):
        r, c = data[p], data[p + 1]
        p += 2
        pts.append((r, c))
    # Unique coordinates (a cell only has one X); sort by row then col.
    pts = sorted(set(pts))
    if not pts:
        return "0\n"
    cols = sorted(set(c for _, c in pts))
    C = len(cols)
    col_map = {c: i for i, c in enumerate(cols)}
    # Group points by row (converted column index).
    row_groups = []
    for r, c in pts:
        ci = col_map[c]
        if row_groups and row_groups[-1][0] == r:
            row_groups[-1][1].append(ci)
        else:
            row_groups.append([r, [ci]])
    G = len(row_groups)
    # Candidate top boundaries: 1 or just after a point row.
    top_candidates = [1] + [row_groups[g][0] + 1 for g in range(G)
                             if row_groups[g][0] + 1 <= N]
    ans = 0
    for top in top_candidates:
        start = bisect_left([row_groups[g][0] for g in range(G)], top)
        if start >= G:
            continue
        cnt = [0] * C
        active = 0
        heap = []
        for gi in range(start, G):
            r, group_cols = row_groups[gi]
            for ci in group_cols:
                if cnt[ci] == 0:
                    bit = 1 << ci
                    low = active & (bit - 1)
                    li = low.bit_length() - 1 if low else -1
                    high = active >> (ci + 1)
                    ri = ci + 1 + ((high & -high).bit_length() - 1) if high else C
                    cnt[ci] = 1
                    active |= bit
                    # Width candidate for c and its two neighbours can change.
                    # Push new candidates; stale entries are filtered on query.
                    def push_width(idx):
                        if idx < 0 or idx >= C or cnt[idx] != 1:
                            return
                        low2 = active & ((1 << idx) - 1)
                        l2 = low2.bit_length() - 1 if low2 else -1
                        high2 = active >> (idx + 1)
                        r2 = idx + 1 + ((high2 & -high2).bit_length() - 1) if high2 else C
                        lc = cols[l2] if l2 >= 0 else 0
                        rc = cols[r2] if r2 < C else M + 1
                        heapq.heappush(heap, (-(rc - lc - 1), idx))
                    if li >= 0:
                        push_width(li)
                    if ri < C:
                        push_width(ri)
                    push_width(ci)
                else:
                    cnt[ci] += 1
            next_r = row_groups[gi + 1][0] if gi + 1 < G else N + 1
            bottom = min(N, next_r - 1)
            height = bottom - top + 1
            if height <= 0:
                continue
            maxw = 0
            while heap:
                negw, ci = heap[0]
                w = -negw
                if cnt[ci] != 1:
                    heapq.heappop(heap)
                    continue
                low = active & ((1 << ci) - 1)
                li = low.bit_length() - 1 if low else -1
                high = active >> (ci + 1)
                ri = ci + 1 + ((high & -high).bit_length() - 1) if high else C
                lc = cols[li] if li >= 0 else 0
                rc = cols[ri] if ri < C else M + 1
                cw = rc - lc - 1
                if cw != w:
                    heapq.heappop(heap)
                    if cw > 0:
                        heapq.heappush(heap, (-cw, ci))
                    continue
                maxw = cw
                break
            if maxw > 0 and height * maxw > ans:
                ans = height * maxw
    return str(ans) + "\n"


def solve_hsg2022_b5_vni(inp):
    data = list(map(int, inp.split()))
    n = data[0]
    a = data[1:1 + n]
    suf = [0] * (n + 2)
    mx = 0
    total_diff_suffix = [0] * (n + 2)
    for i in range(n - 1, -1, -1):
        if a[i] > mx:
            mx = a[i]
        suf[i] = mx
    ssum = [0] * (n + 2)
    for i in range(n - 1, -1, -1):
        ssum[i] = ssum[i + 1] + (suf[i] - a[i])
    q = data[1 + n]
    out = []
    p = 2 + n
    for _ in range(q):
        t = data[p]
        p += 1
        out.append(str(ssum[t - 1]))
    return "\n".join(out) + "\n"


# ---------------- 2023-2024 ----------------
def solve_hsg2023_b1_hoahoc(inp):
    A, B = map(int, inp.split()[:2])
    return str(min(A // 3, B // 2)) + "\n"


def solve_hsg2023_b2_uocchung(inp):
    A, B = map(int, inp.split()[:2])
    g = math.gcd(A, B)
    if g <= 1:
        return "1\n"
    if g % 2 == 0:
        return str(g // 2) + "\n"
    d = 3
    while d * d <= g:
        if g % d == 0:
            return str(g // d) + "\n"
        d += 2
    return "1\n"


def solve_hsg2023_b3_trochoi(inp):
    data = list(map(int, inp.split()))
    N, M = data[0], data[1]
    items = []
    p = 2
    for _ in range(N):
        s, e = data[p], data[p + 1]
        p += 2
        items.append((e, s + e))
    items.sort(key=lambda x: x[0])
    heap = []
    hsum = 0
    best = 0
    i = 0
    while i < N:
        e = items[i][0]
        while i < N and items[i][0] == e:
            v = items[i][1]
            if v > e:
                heapq.heappush(heap, v)
                hsum += v
                if len(heap) > M:
                    hsum -= heapq.heappop(heap)
            i += 1
        while heap and heap[0] <= e:
            hsum -= heapq.heappop(heap)
        val = hsum + (M - len(heap)) * e
        if val > best:
            best = val
    return str(best) + "\n"


def _int_iter(data):
    num = 0
    sign = 1
    in_num = False
    for ch in data:
        if ch == '-':
            sign = -1
        elif '0' <= ch <= '9':
            num = num * 10 + (ord(ch) - 48)
            in_num = True
        else:
            if in_num:
                yield sign * num
                num = 0
                sign = 1
                in_num = False
    if in_num:
        yield sign * num


def solve_hsg2023_b4_robot(inp):
    it = _int_iter(inp)
    N = next(it)
    M = next(it)
    Q = next(it)
    K = next(it)
    grid = array('I', (next(it) for _ in range(N * M)))
    queries = [next(it) for _ in range(Q)]
    needed = set(queries)
    groups = {}
    idx = 0
    for i in range(1, N + 1):
        base = i * 2048
        for j in range(1, M + 1):
            val = grid[idx] % K
            idx += 1
            if val in needed:
                lst = groups.get(val)
                if lst is None:
                    groups[val] = [j]
                else:
                    lst.append(j)
    ans = {}
    for x in needed:
        lst = groups.get(x)
        if not lst:
            ans[x] = 0
            continue
        tails = []
        for col in lst:
            k = bisect_right(tails, col)
            if k == len(tails):
                tails.append(col)
            else:
                tails[k] = col
        ans[x] = len(tails)
    return "\n".join(str(ans[x]) for x in queries) + "\n"


def solve_hsg2023_b5_doantot(inp):
    MOD = 10 ** 9 + 7
    data = list(map(int, inp.split()))
    N = data[0]
    intervals = []
    Ls = []
    p = 1
    for _ in range(N):
        L, R = data[p], data[p + 1]
        p += 2
        intervals.append((L, R))
        Ls.append(L)
    vals = sorted(set(Ls))
    C = len(vals)
    pos = {v: i + 1 for i, v in enumerate(vals)}
    bit = [0] * (C + 1)
    comp_size = [0] * (C + 1)
    comp_maxR = [0] * (C + 1)

    def bit_add(i, delta):
        while i <= C:
            bit[i] += delta
            i += i & -i

    def bit_sum(i):
        s = 0
        while i > 0:
            s += bit[i]
            i -= i & -i
        return s

    topbit = 1 << (C.bit_length() - 1)

    def bit_kth(k):
        idx = 0
        step = topbit
        while step:
            nxt = idx + step
            if nxt <= C and bit[nxt] < k:
                idx = nxt
                k -= bit[nxt]
            step >>= 1
        return idx + 1

    inv = [0] * (N + 2)
    inv[1] = 1
    for i in range(2, N + 2):
        inv[i] = MOD - (MOD // i) * inv[MOD % i] % MOD

    active_count = 0
    product = 1
    out = []
    for L, R in intervals:
        pos_le = bisect_right(vals, L)
        cnt_le = bit_sum(pos_le)
        total_active = active_count
        included = []
        if cnt_le > 0:
            pred = bit_kth(cnt_le)
            if comp_maxR[pred] >= L:
                included.append(pred)
        rank = cnt_le + 1
        while rank <= total_active:
            idx = bit_kth(rank)
            if vals[idx - 1] > R:
                break
            included.append(idx)
            rank += 1
        minL = L
        maxR = R
        new_size = 1
        for idx in included:
            sz = comp_size[idx]
            product = product * inv[sz] % MOD
            bit_add(idx, -1)
            active_count -= 1
            new_size += sz
            if vals[idx - 1] < minL:
                minL = vals[idx - 1]
            if comp_maxR[idx] > maxR:
                maxR = comp_maxR[idx]
        product = product * new_size % MOD
        ni = pos[minL]
        comp_size[ni] = new_size
        comp_maxR[ni] = maxR
        bit_add(ni, 1)
        active_count += 1
        out.append(str(product))
    return "\n".join(out) + "\n"


# ---------------- 2025-2026 ----------------
def solve_hsg2025_b1_choxuan(inp):
    data = list(map(int, inp.split()))
    N, K = data[0], data[1]
    cost = 7 * K
    if N < cost:
        return "-1\n"
    return str(N - cost) + "\n"


def solve_hsg2025_b2_canbang(inp):
    data = list(map(int, inp.split()))
    N, K = data[0], data[1]
    a = data[2:2 + N]
    s = set(a)
    ans = 0
    for v in a:
        if (v - K) in s and (v + K) in s:
            ans += 1
    return str(ans) + "\n"


def solve_hsg2025_b3_khoangcach(inp):
    lines = inp.splitlines()
    S = lines[0].strip()
    n = len(S)
    pref = [array('I', [0]) * (n + 1) for _ in range(26)]
    # build prefix counts compactly
    pref = [array('I', [0]) * (n + 1) for _ in range(26)]
    # fill by letter using positions? easier loop n*26 would be 2.6M; but assignment array overhead.
    # Build positions prefix incrementally with 26 arrays
    for c in range(26):
        arr = pref[c]
        ch = chr(97 + c)
        cnt = 0
        for i, sc in enumerate(S, 1):
            if sc == ch:
                cnt += 1
            arr[i] = cnt
    q = int(lines[1].strip())
    out = []
    MASK = (1 << 26) - 1
    for t in range(q):
        l, r = map(int, lines[2 + t].split())
        mask = 0
        for c in range(26):
            if pref[c][r] - pref[c][l - 1] > 0:
                mask |= 1 << c
        dist = 0
        for d in range(13, 0, -1):
            rot = ((mask << d) | (mask >> (26 - d))) & MASK
            if mask & rot:
                dist = d
                break
        out.append(str(dist))
    return "\n".join(out) + "\n"


def solve_hsg2025_b4_xoadoan(inp):
    data = list(map(int, inp.split()))
    n = data[0]
    a = data[1:1 + n]
    S = data[1 + n]
    total = sum(a)
    if total <= S:
        return "0\n"
    need = total - S
    pref = 0
    from collections import deque
    dq = deque([0])
    vals = [0] * (n + 1)
    ans = n + 1
    for j in range(1, n + 1):
        pref += a[j - 1]
        vals[j] = pref
        while dq and vals[dq[0]] <= pref - need:
            length = j - dq[0]
            if length < ans:
                ans = length
            dq.popleft()
        while dq and vals[dq[-1]] >= pref:
            dq.pop()
        dq.append(j)
    if ans == n + 1:
        return "-1\n"
    return str(ans) + "\n"


def solve_hsg2025_b5_bansung(inp):
    data = list(map(int, inp.split()))
    N, K = data[0], data[1]
    A = data[2:2 + N]
    hi = max(A[j] + j * j for j in range(N))
    if K == 1:
        return str(hi) + "\n"

    def can(X):
        R = math.isqrt(X - 1)
        sumA = 0
        sumB = 0
        sumC = 0
        ts = [0] * (N + 1)
        total = 0
        Xl = X
        Rl = R
        for j in range(1, N + 1):
            rem = j - Rl - 1
            if rem >= 1:
                tr = ts[rem]
                if tr:
                    sumC -= tr
                    sumB -= 2 * tr * rem
                    sumA -= tr * (Xl - rem * rem)
            D = sumA + sumB * j - sumC * j * j
            aj = A[j - 1]
            if D < aj:
                tj = (aj - D + Xl - 1) // Xl
                total += tj
                if total > K:
                    return False
                ts[j] = tj
                sumC += tj
                sumB += 2 * tj * j
                sumA += tj * (Xl - j * j)
        return True

    lo = 1
    while lo < hi:
        mid = (lo + hi) // 2
        if can(mid):
            hi = mid
        else:
            lo = mid + 1
    return str(lo) + "\n"


# ---------------- Bo sung: 2021 DELROW + 2024-2025 ----------------
def solve_hsg2021_b3_delrow(inp):
    lines = inp.splitlines()
    n, m = map(int, lines[0].split()[:2])
    rows = lines[1:1 + n]
    rank = [0] * m
    nxt = [0] * m
    size = (m + 1) * 26
    seen = [-1] * size
    ids = [0] * size
    for r in range(n - 1, -1, -1):
        s = rows[r]
        cnt = 0
        for j in range(m):
            key = rank[j] * 26 + (ord(s[j]) - 97)
            if seen[key] != r:
                seen[key] = r
                ids[key] = cnt
                cnt += 1
            nxt[j] = ids[key]
        if cnt == m:
            return str(r) + "\n"
        rank, nxt = nxt, rank
    return "0\n"


def solve_hsg2024_2025_b1_cathinh(inp):
    m, n, k = map(int, inp.split()[:3])
    return str(m * n - (m // k) * (n // k) * k * k) + "\n"


def solve_hsg2024_2025_b2_machdna(inp):
    s = inp.strip()
    comp = {"A": "T", "T": "A", "G": "C", "C": "G"}
    out = []
    num = 0
    for ch in s:
        if "0" <= ch <= "9":
            num = num * 10 + (ord(ch) - 48)
        else:
            out.append(comp[ch] * num)
            num = 0
    return "".join(out) + "\n"


def solve_hsg2024_2025_b3_dayden(inp):
    data = list(map(int, inp.split()))
    n, m, q, k = data[0], data[1], data[2], data[3]
    xs = data[4:4 + m]
    ps = data[4 + m:4 + m + q]
    diff = {}
    for x in xs:
        l = x - k
        if l < 1:
            l = 1
        r = x + k
        if r > n:
            r = n
        diff[l] = diff.get(l, 0) + 1
        rp = r + 1
        diff[rp] = diff.get(rp, 0) - 1
    events = sorted(diff.items())
    queries = sorted((p, i) for i, p in enumerate(ps))
    ans = ["V"] * q
    cur = 0
    ei = 0
    ne = len(events)
    for p, idx in queries:
        while ei < ne and events[ei][0] <= p:
            cur += events[ei][1]
            ei += 1
        ans[idx] = "D" if (cur & 1) else "V"
    return "\n".join(ans) + "\n"


def solve_hsg2024_2025_b4_trochoi(inp):
    data = list(map(int, inp.split()))
    n, q = data[0], data[1]
    pos = 2
    queries = []
    uniq = []
    mapping = {}
    for _ in range(q):
        p, x, y = data[pos], data[pos + 1], data[pos + 2]
        pos += 3
        queries.append((p, x, y))
        if p not in mapping:
            mapping[p] = len(uniq)
            uniq.append(p)
    k = len(uniq)
    rows = [0] * k
    cols = [0] * k
    for i, p in enumerate(uniq):
        z = p - 1
        rows[i] = z // n + 1
        cols[i] = z % n + 1
    out = []
    rng = range(k)
    for p, x, y in queries:
        idx = mapping[p]
        r = rows[idx]
        c = cols[idx]
        s = (y - c) % n
        ans = s if s <= n - s else n - s
        if s:
            for i in rng:
                if rows[i] == r:
                    cols[i] = (cols[i] - 1 + s) % n + 1
        t = (x - r) % n
        ans += t if t <= n - t else n - t
        if t:
            for i in rng:
                if cols[i] == y:
                    rows[i] = (rows[i] - 1 + t) % n + 1
        out.append(str(ans))
    return "\n".join(out) + "\n"


def solve_hsg2024_2025_b5_muahang(inp):
    data = list(map(int, inp.split()))
    n, m = data[0], data[1]
    a = data[2:2 + n]
    times = data[2 + n:2 + 2 * n]
    groups = [[] for _ in range(m + 1)]
    for i in range(n):
        groups[a[i]].append((i + 1, times[i]))
    prev = groups[1]
    dp = [t for _, t in prev]
    for prod in range(2, m + 1):
        cur = groups[prod]
        lp = len(prev)
        pre = [0] * lp
        suf = [0] * lp
        best = 10**30
        for j in range(lp):
            p = prev[j][0]
            v = dp[j] - p
            if v < best:
                best = v
            pre[j] = best
        best = 10**30
        for j in range(lp - 1, -1, -1):
            p = prev[j][0]
            v = dp[j] + p
            if v < best:
                best = v
            suf[j] = best
        j = 0
        cur_dp = []
        for p, t in cur:
            while j < lp and prev[j][0] < p:
                j += 1
            best = 10**30
            if j < lp:
                best = suf[j] - p
            if j > 0:
                v = pre[j - 1] + p
                if v < best:
                    best = v
            cur_dp.append(best + t)
        prev = cur
        dp = cur_dp
    return str(min(dp)) + "\n"


SOLVERS = {
    "hsg2015_b1_phuong_trinh": solve_hsg2015_b1_phuong_trinh,
    "hsg2015_b2_chia_nhom": solve_hsg2015_b2_chia_nhom,
    "hsg2015_b3_max_x": solve_hsg2015_b3_max_x,
    "hsg2015_b4_bang_so": solve_hsg2015_b4_bang_so,
    "hsg2016_b1_tich_du": solve_hsg2016_b1_tich_du,
    "hsg2016_b2_diem_thuong": solve_hsg2016_b2_diem_thuong,
    "hsg2016_b3_tim_xau": solve_hsg2016_b3_tim_xau,
    "hsg2016_b4_di_chuyen_cay": solve_hsg2016_b4_di_chuyen_cay,
    "hsg2018_b1_so_dac_biet": solve_hsg2018_b1_so_dac_biet,
    "hsg2018_b2_tang_qua": solve_hsg2018_b2_tang_qua,
    "hsg2018_b3_xau_chung": solve_hsg2018_b3_xau_chung,
    "hsg2018_b4_lat_o": solve_hsg2018_b4_lat_o,
    "hsg2020_b1_k_chu_so": solve_hsg2020_b1_k_chu_so,
    "hsg2020_b2_chu_de": solve_hsg2020_b2_chu_de,
    "hsg2020_b3_nt_lon_nhat": solve_hsg2020_b3_nt_lon_nhat,
    "hsg2020_b4_mua_hang": solve_hsg2020_b4_mua_hang,
    "hsg2021_b1_maxpro": solve_hsg2021_b1_maxpro,
    "hsg2021_b2_vote": solve_hsg2021_b2_vote,
    "hsg2021_b4_itable": solve_hsg2021_b4_itable,
    "hsg2022_b1_drb": solve_hsg2022_b1_drb,
    "hsg2022_b2_arn": solve_hsg2022_b2_arn,
    "hsg2022_b3_tbg": solve_hsg2022_b3_tbg,
    "hsg2022_b4_hcn": solve_hsg2022_b4_hcn,
    "hsg2022_b5_vni": solve_hsg2022_b5_vni,
    "hsg2023_b1_hoahoc": solve_hsg2023_b1_hoahoc,
    "hsg2023_b2_uocchung": solve_hsg2023_b2_uocchung,
    "hsg2023_b3_trochoi": solve_hsg2023_b3_trochoi,
    "hsg2023_b4_robot": solve_hsg2023_b4_robot,
    "hsg2023_b5_doantot": solve_hsg2023_b5_doantot,
    "hsg2025_b1_choxuan": solve_hsg2025_b1_choxuan,
    "hsg2025_b2_canbang": solve_hsg2025_b2_canbang,
    "hsg2025_b3_khoangcach": solve_hsg2025_b3_khoangcach,
    "hsg2025_b4_xoadoan": solve_hsg2025_b4_xoadoan,
    "hsg2025_b5_bansung": solve_hsg2025_b5_bansung,
    "hsg2021_b3_delrow": solve_hsg2021_b3_delrow,
    "hsg2024_2025_b1_cathinh": solve_hsg2024_2025_b1_cathinh,
    "hsg2024_2025_b2_machdna": solve_hsg2024_2025_b2_machdna,
    "hsg2024_2025_b3_dayden": solve_hsg2024_2025_b3_dayden,
    "hsg2024_2025_b4_trochoi": solve_hsg2024_2025_b4_trochoi,
    "hsg2024_2025_b5_muahang": solve_hsg2024_2025_b5_muahang,
}

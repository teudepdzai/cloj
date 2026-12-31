#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Loi giai tham chieu cho 6 bai contest prefix sum."""
from collections import Counter


def solve_prefix_sum(inp):
    data = list(map(int, inp.split()))
    n, q = data[0], data[1]
    a = data[2:2 + n]
    pos = 2 + n
    pref = [0] * (n + 1)
    for i, v in enumerate(a, 1):
        pref[i] = pref[i - 1] + v
    out = []
    for _ in range(q):
        l, r = data[pos], data[pos + 1]
        pos += 2
        out.append(str(pref[r] - pref[l - 1]))
    return "\n".join(out) + "\n"


def solve_max_subarray(inp):
    data = list(map(int, inp.split()))
    n = data[0]
    a = data[1:1 + n]
    best = cur = a[0]
    for v in a[1:]:
        cur = v if cur < 0 else cur + v
        if cur > best:
            best = cur
    return str(best) + "\n"


def solve_balanced_substring(inp):
    s = inp.strip()
    cnt = {0: 1}
    bal = 0
    ans = 0
    for ch in s:
        bal += 1 if ch == "1" else -1
        ans += cnt.get(bal, 0)
        cnt[bal] = cnt.get(bal, 0) + 1
    return str(ans) + "\n"


def solve_divisible_subarray(inp):
    data = list(map(int, inp.split()))
    n, d = data[0], data[1]
    a = data[2:2 + n]
    cnt = [0] * d
    cnt[0] = 1
    pref = 0
    ans = 0
    for v in a:
        pref = (pref + v) % d
        ans += cnt[pref]
        cnt[pref] += 1
    return str(ans) + "\n"


def solve_exact_sum(inp):
    data = list(map(int, inp.split()))
    n, x = data[0], data[1]
    a = data[2:2 + n]
    cnt = Counter()
    cnt[0] = 1
    pref = 0
    ans = 0
    for v in a:
        pref += v
        ans += cnt.get(pref - x, 0)
        cnt[pref] += 1
    return str(ans) + "\n"


def solve_array_game(inp):
    data = list(map(int, inp.split()))
    n = data[0]
    a = data[1:1 + n]
    total = sum(a)
    pref = 0
    best = -10 ** 30
    for i, v in enumerate(a):
        pref += v
        # i chay tu 0 den n-1, ung voi tien to A1..A(i+1)
        score = max(total - 2 * pref, 2 * pref - total)
        if score > best:
            best = score
    return str(best) + "\n"


SOLVERS = {
    "prefix_sum": solve_prefix_sum,
    "max_subarray": solve_max_subarray,
    "balanced_substring": solve_balanced_substring,
    "divisible_subarray": solve_divisible_subarray,
    "exact_sum": solve_exact_sum,
    "array_game": solve_array_game,
}

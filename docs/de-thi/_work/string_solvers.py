#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ham loi giai tham chieu cho 20 bai contest xau."""
import re
from collections import Counter


def solve_demtu(inp):
    return str(len(inp.split())) + "\n"


def solve_tinhtong(inp):
    return str(sum(int(x) for x in re.findall(r"\d+", inp))) + "\n"


def solve_tltp(inp):
    return str(int(inp.strip(), 16)) + "\n"


def solve_chuanhoa(inp):
    words = inp.split()
    return " ".join(w[:1].upper() + w[1:].lower() for w in words) + "\n"


def solve_tachhdt(inp):
    w = inp.split()
    return w[0] + "\n" + " ".join(w[1:-1]) + "\n" + w[-1] + "\n"


def solve_npbp(inp):
    return format(int(inp.strip(), 2), "o") + "\n"


def solve_msnp(inp):
    return format(int(inp.strip(), 16), "b") + "\n"


def solve_demxau(inp):
    lines = inp.rstrip("\n").split("\n")
    s1, s2 = lines[0].strip(), lines[1].strip()
    pos = [str(i + 1) for i in range(len(s2) - len(s1) + 1)
           if len(s1) > 0 and s2[i:i + len(s1)] == s1]
    if not pos:
        return "0\n"
    return str(len(pos)) + "\n" + " ".join(pos) + "\n"


def solve_xaughep(inp):
    s = inp.rstrip("\n")
    n = len(s)
    for d in range(n // 2, 0, -1):
        if n % d == 0 and s[:d] * (n // d) == s:
            return s[:d] + "\n"
    return "0\n"


def solve_npms(inp):
    return format(int(inp.strip(), 2), "X") + "\n"


def solve_kitukn(inp):
    s = inp.rstrip("\n")
    chars = set()
    for c in s:
        lc = c.lower()
        if ("a" <= lc <= "z") or ("0" <= lc <= "9"):
            chars.add(lc)
    return str(len(chars)) + "\n"


def solve_uocchuoi(inp):
    s = inp.strip()
    n = len(s)
    for d in range(1, n + 1):
        if n % d == 0 and s[:d] * (n // d) == s:
            return s[:d] + "\n"
    return s + "\n"


def solve_xaucon(inp):
    lines = inp.rstrip("\n").split("\n")
    x, y = lines[0].strip(), lines[1].strip()
    n, m = len(x), len(y)
    need = n + m - 1
    ext = (x * (need // n + 1))[:need]
    pos = [str(i + 1) for i in range(n) if ext[i:i + m] == y]
    return " ".join(pos) + "\n"


def solve_xaucondx(inp):
    lines = inp.strip().split("\n")
    s = lines[1].strip()
    n = len(s)
    best = 0
    for c in range(n):
        l = r = c
        while l >= 0 and r < n and s[l] == s[r]:
            best = max(best, r - l + 1)
            l -= 1
            r += 1
        l, r = c, c + 1
        while l >= 0 and r < n and s[l] == s[r]:
            best = max(best, r - l + 1)
            l -= 1
            r += 1
    return str(best) + "\n"


def _runs(s):
    out = []
    for c in s:
        if out and out[-1][0] == c:
            out[-1][1] += 1
        else:
            out.append([c, 1])
    return out


def _banphim_ok(p, t):
    rp, rt = _runs(p), _runs(t)
    if len(rp) != len(rt):
        return False
    return all(cp == ct and bp <= bt for (cp, bp), (ct, bt) in zip(rp, rt))


def solve_banphim(inp):
    lines = inp.rstrip("\n").split("\n")
    t = int(lines[0].strip())
    res = []
    idx = 1
    for _ in range(t):
        p = lines[idx].strip()
        q = lines[idx + 1].strip()
        idx += 2
        res.append("YES" if _banphim_ok(p, q) else "NO")
    return "\n".join(res) + "\n"


def solve_xuathiendt(inp):
    lines = inp.rstrip("\n").split("\n")
    t = int(lines[0].strip())
    res = []
    for i in range(1, t + 1):
        s = lines[i].strip()
        cnt = Counter(s)
        ans = -1
        for j, c in enumerate(s):
            if cnt[c] == 1:
                ans = j + 1
                break
        res.append(str(ans))
    return "\n".join(res) + "\n"


def solve_nenxau(inp):
    s = inp.rstrip("\n").lower()
    res = []
    i = 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        ln = j - i
        if ln > 2:
            res.append(str(ln) + s[i])
        else:
            res.append(s[i] * ln)
        i = j
    return "".join(res) + "\n"


def solve_gianenxau(inp):
    x = inp.strip()
    res = []
    i = 0
    while i < len(x):
        if x[i].isdigit():
            j = i
            while j < len(x) and x[j].isdigit():
                j += 1
            k = int(x[i:j])
            c = x[j].lower()
            res.append(c * k)
            i = j + 1
        else:
            res.append(x[i].lower())
            i += 1
    return "".join(res) + "\n"


def solve_ktngoac(inp):
    res = []
    for s in inp.splitlines():
        if any(ch not in "()" for ch in s):
            res.append("KHONGHOPLE")
            continue
        bal = 0
        ok = True
        for ch in s:
            bal += 1 if ch == "(" else -1
            if bal < 0:
                ok = False
                break
        if ok and bal == 0:
            res.append("DUNG")
        else:
            res.append("KHONGDUNG")
    return "\n".join(res) + "\n"


def solve_kstring(inp):
    lines = inp.rstrip("\n").split("\n")
    k = int(lines[0].strip())
    s = lines[1].strip()
    cnt = Counter(s)
    if any(v % k != 0 for v in cnt.values()):
        return "-1\n"
    t = "".join(ch * (cnt[ch] // k) for ch in sorted(cnt))
    return t * k + "\n"


SOLVERS = {
    "demtu": solve_demtu,
    "tinhtong": solve_tinhtong,
    "tltp": solve_tltp,
    "chuanhoa": solve_chuanhoa,
    "tachhdt": solve_tachhdt,
    "npbp": solve_npbp,
    "msnp": solve_msnp,
    "demxau": solve_demxau,
    "xaughep": solve_xaughep,
    "npms": solve_npms,
    "kitukn": solve_kitukn,
    "uocchuoi": solve_uocchuoi,
    "xaucon": solve_xaucon,
    "xaucondx": solve_xaucondx,
    "banphim": solve_banphim,
    "xuathiendt": solve_xuathiendt,
    "nenxau": solve_nenxau,
    "gianenxau": solve_gianenxau,
    "ktngoac": solve_ktngoac,
    "kstring": solve_kstring,
}

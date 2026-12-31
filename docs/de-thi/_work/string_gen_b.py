#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh input cho 10 bai sau (moi bai 15 test)."""
import random
import string
from string_solvers import _banphim_ok


def gen_kitukn():
    rng = random.Random(1011)
    tests = [
        "abcDaabc123ba12AB\n",
        "a\n",
        "A\n",
        "aA\n",
        "0123456789\n",
        string.ascii_lowercase + "\n",
        string.ascii_uppercase + "\n",
        "abcdefghijklmnopqrstuvwxyz0123456789\n",
        "   \n",
        "abc def 123 ABC\n",
        "zzzzZZZZ 9999\n",
        "a b c\n",
    ]
    while len(tests) < 15:
        ln = rng.choice([5, 9, 15, 40, 100, 200, 255])
        alphabet = string.ascii_letters + string.digits + "     "
        s = "".join(rng.choice(alphabet) for _ in range(ln))
        tests.append(s + "\n")
    return tests[:15]


def gen_uocchuoi():
    rng = random.Random(1012)
    tests = [
        "abababab\n",
        "abc\n",
        "a\n",
        "aaaa\n",
        "ababab\n",
        "abcabcabc\n",
        "abcdabcd\n",
        "z" * 1000 + "\n",
        "a" * 997 + "\n",
        "abaabaaba\n",
        "aaaaab\n",
        "abc" + "def" * 332 + "a\n",
    ]
    while len(tests) < 15:
        mode = rng.choice(["periodic", "random"])
        if mode == "periodic":
            d = rng.choice([2, 3, 5, 10, 17, 50, 99, 100, 250, 333])
            k = max(2, min(50, 1000 // d))
            unit = "".join(rng.choice("abcdefgh") for _ in range(d))
            s = unit * k
        else:
            n = rng.choice([50, 100, 300, 500, 800, 1000])
            s = "".join(rng.choice("abc") for _ in range(n))
        tests.append(s[:1000] + "\n")
    return tests[:15]


def gen_xaucon():
    rng = random.Random(1013)
    tests = [
        "ABCCABC\nCAB\n",
        "A\nA\n",
        "ABC\nCAB\n",
        "AAAA\nAA\n",
        "AAAAA\nAAA\n",
        "ABAB\nABAB\n",
        "ABCDE\nABCDE\n",
        "XYZXYZ\nZXY\n",
        "ABCABC\nABC\n",
        "ABACABA\nABA\n",
    ]
    while len(tests) < 15:
        n = rng.choice([10, 20, 40, 80, 120, 200])
        alphabet = rng.choice(["AB", "ABC", "ABCD", "ABCDE"])
        x = "".join(rng.choice(alphabet) for _ in range(n))
        m = rng.randint(1, min(n, 25))
        start = rng.randrange(n)
        ext = x + x
        y = (ext[start:start + m] if start + m <= 2 * n else
             (ext[start:] + ext)[:m])
        tests.append(x + "\n" + y + "\n")
    return tests[:15]


def gen_xaucondx():
    rng = random.Random(1014)
    tests = []
    sample_s = "ABCABCBABB"
    tests.append((len(sample_s), sample_s))
    tests.extend([
        (1, "A"),
        (2, "AB"),
        (2, "AA"),
        (5, "ABCDE"),
        (12, "ABABABABABAB"),
        (1000, "A" * 1000),
    ])
    while len(tests) < 15:
        n = rng.choice([30, 50, 100, 203, 300, 500, 750, 997, 999, 1000])
        alpha = rng.choice(["AB", "ABC", "ABCD", "ABCDEFGHIJKLMNOPQRSTUVWXYZ"])
        s = "".join(rng.choice(alpha) for _ in range(n))
        if len(tests) == 8:
            # chen mot palindrome dai o giua
            mid = rng.choice(["A", "AB", "ABC"])
            half = "".join(rng.choice("XYZ") for _ in range(60))
            s = (half + mid + half[::-1])[:n].ljust(n, "Q")
        tests.append((n, s))
    out = []
    for n, s in tests[:15]:
        out.append(str(n) + "\n" + s + "\n")
    return out


def _random_pattern(rng, maxlen=20):
    ln = rng.randint(1, maxlen)
    return "".join(rng.choice("abcde") for _ in range(ln))


def _make_yes(rng, p):
    return "".join(ch * rng.randint(1, 4) for ch in p)


def _make_no(rng, p):
    for _ in range(100):
        mode = rng.choice(["delete", "other", "append", "swap", "shortrun"])
        t = _make_yes(rng, p)
        if mode == "delete" and len(t) > 1:
            i = rng.randrange(len(t))
            t = t[:i] + t[i + 1:]
        elif mode == "other":
            q = _random_pattern(rng, 20)
            if q == p:
                continue
            t = _make_yes(rng, q)
        elif mode == "append":
            t = t + rng.choice("abcde")
        elif mode == "swap" and len(p) >= 2:
            i = rng.randrange(len(p) - 1)
            if p[i] == p[i + 1]:
                continue
            q = p[:i] + p[i + 1] + p[i] + p[i + 2:]
            t = _make_yes(rng, q)
        else:
            # giam do dai run xuong duoi so lan go cua pattern
            t = "".join(ch for ch in p if rng.random() < 0.6)
            if not t:
                t = "z"
        if not _banphim_ok(p, t) and t:
            return t
    return _make_yes(rng, p) + "z"


def gen_banphim():
    rng = random.Random(1015)
    tests = [
        "3\nhello\nhello\nhello\nhhhello\nhello\nhheloo\n",
        "1\na\na\n",
        "1\na\nb\n",
        "1\nabc\nacb\n",
        "1\nhello\nhelo\n",
    ]
    while len(tests) < 15:
        T = rng.randint(1, 20)
        lines = [str(T)]
        for _ in range(T):
            p = _random_pattern(rng)
            if rng.random() < 0.5:
                t = _make_yes(rng, p)
            else:
                t = _make_no(rng, p)
            lines.append(p)
            lines.append(t)
        tests.append("\n".join(lines) + "\n")
    return tests[:15]


def gen_xuathiendt():
    rng = random.Random(1016)
    tests = [
        "4\nabcdbc\nabcdefabcde\nababab\na\n",
        "1\na\n",
        "1\naa\n",
        "1\nab\n",
        "2\naabbcc\nabcabc\n",
        "6\na\naa\nab\naabbcc\nabcabc\nabacaba\n",
    ]
    while len(tests) < 15:
        T = rng.randint(1, 100)
        lines = [str(T)]
        for _ in range(T):
            alpha = rng.choice(["ab", "abc", "abcde", "abcdefghijklmnopqrstuvwxyz"])
            ln = rng.randint(1, 200)
            lines.append("".join(rng.choice(alpha) for _ in range(ln)))
        tests.append("\n".join(lines) + "\n")
    return tests[:15]


def gen_nenxau():
    rng = random.Random(1017)
    tests = [
        "Aaaabbccccdd\n",
        "abc\n",
        "aa\n",
        "aaa\n",
        "AAAA\n",
        "aAa\n",
        "b" * 25 + "\n",
        "x" * 1000 + "\n",
        "ab" * 500 + "\n",
        "AaBbBccc\n",
    ]
    while len(tests) < 15:
        runs = []
        total = 0
        while total < 900:
            ln = rng.choice([1, 1, 2, 2, 3, 4, 5, 8, 15, 30])
            if total + ln > 1000:
                break
            ch = rng.choice(string.ascii_lowercase)
            piece = "".join(ch.upper() if rng.random() < 0.25 else ch for _ in range(ln))
            runs.append(piece)
            total += ln
        s = "".join(runs) or "abc"
        tests.append(s + "\n")
    return tests[:15]


def _compress(original, rng):
    out = []
    i = 0
    while i < len(original):
        j = i
        while j < len(original) and original[j] == original[i]:
            j += 1
        ln = j - i
        c = original[i]
        if ln > 2:
            out.append(str(ln))
            out.append(c.upper() if rng.random() < 0.3 else c.lower())
        else:
            for _ in range(ln):
                out.append(c.upper() if rng.random() < 0.3 else c.lower())
        i = j
    return "".join(out)


def gen_gianenxau():
    rng = random.Random(1018)
    tests = [
        "3a4bcc3d\n",
        "abc\n",
        "A\n",
        "3A\n",
        "12b\n",
        "9999a\n",
        "3a4bcc3D\n",
        "3A4B5C6D\n",
        "100a101b999c\n",
        "3a3b3c3d3e3f\n",
    ]
    while len(tests) < 15:
        mode = rng.choice(["small", "medium", "big"])
        if mode == "big":
            counts = [rng.randint(3000, 9999) for _ in range(3)]
            s = "".join(str(c) + rng.choice("abc") for c in counts)
        else:
            maxlen = 200 if mode == "small" else 800
            orig_parts = []
            total = 0
            while total < maxlen:
                ln = rng.choice([1, 1, 2, 3, 4, 7, 15, 40, 120])
                if mode == "small":
                    ln = rng.randint(1, 8)
                if total + ln > maxlen:
                    break
                ch = rng.choice(string.ascii_lowercase)
                orig_parts.append(ch * ln)
                total += ln
            s = _compress("".join(orig_parts) or "abc", rng)
        tests.append(s[:1000] + "\n")
    return tests[:15]


def _rand_balanced(rng, n_pairs):
    # Tao day ngoac can bang ngau nhien
    open_left = n_pairs
    close_left = n_pairs
    depth = 0
    res = []
    while open_left or close_left:
        if open_left and (depth == 0 or rng.random() < 0.5):
            res.append("(")
            open_left -= 1
            depth += 1
        else:
            res.append(")")
            close_left -= 1
            depth -= 1
    return "".join(res)


def gen_ktngoac():
    rng = random.Random(1019)
    tests = [
        "(((abc))\n((()()))\n(()()))\n",
        "()\n(())\n()()\n((()))\n",
        "(\n)\n)(\n())(\n(()\n",
        "abc\n()a()\n((abc))\n",
        "(" * 127 + ")" * 127 + "\n",
        "(" * 128 + ")" * 127 + "\n",
    ]
    while len(tests) < 15:
        nlines = rng.randint(1, 15)
        lines = []
        for _ in range(nlines):
            mode = rng.choice(["bal", "unbal", "letters", "mix"])
            if mode == "bal":
                pairs = rng.randint(1, 60)
                s = _rand_balanced(rng, pairs)
            elif mode == "unbal":
                pairs = rng.randint(1, 60)
                s = _rand_balanced(rng, pairs)
                pos = rng.randrange(len(s) + 1)
                s = s[:pos] + rng.choice(["(", ")"]) + s[pos:]
                s = s[:255]
            elif mode == "letters":
                s = "".join(rng.choice(["(", ")", "a", "B", "x", "0"])
                            for _ in range(rng.randint(1, 60)))
            else:
                s = "".join(rng.choice(["(", ")", "a", "Z"]) for _ in range(rng.randint(1, 255)))
            if not s:
                s = "()"
            lines.append(s[:255])
        tests.append("\n".join(lines) + "\n")
    return tests[:15]


def gen_kstring():
    rng = random.Random(1020)
    tests = [
        "2\naabb\n",
        "2\nabaa\n",
        "2\naabbccaaaa\n",
        "1\nabcxyz\n",
    ]
    # k=3 hop le
    tests.append("3\n" + "a" * 3 + "b" * 3 + "c" * 3 + "d" * 6 + "\n")
    # k=3 khong hop le
    tests.append("3\n" + "a" * 3 + "b" * 3 + "c" * 2 + "\n")
    # k=1000 hop le
    tests.append("1000\n" + "a" * 1000 + "b" * 1000 + "\n")
    # k=1000, toan bo cung ky tu
    tests.append("1000\n" + "a" * 10000 + "\n")
    # do dai toi da 10000, k=2 hop le: moi ky tu xuat hien chan lan
    chars = []
    rem = 10000
    while rem > 0:
        c = rng.choice(string.ascii_lowercase)
        take = min(rem, 2 * rng.randint(1, 300))
        chars.extend(c * take)
        rem -= take
    rng.shuffle(chars)
    tests.append("2\n" + "".join(chars) + "\n")
    # k=1000, 10 ky tu moi ky tu 1000 lan
    tests.append("1000\n" + "".join(ch * 1000 for ch in "abcdefghij") + "\n")
    # k=4 khong hop le, gan 10000
    s = list("a" * 9997 + "b" * 2)
    rng.shuffle(s)
    tests.append("4\n" + "".join(s) + "\n")
    # k=7 hop le
    parts = []
    for ch in "abcxyz":
        parts.append(ch * (7 * rng.randint(1, 20)))
    s = "".join(parts)
    sl = list(s)
    rng.shuffle(sl)
    tests.append("7\n" + "".join(sl) + "\n")
    # k=999, do dai nho hon k -> -1
    tests.append("999\n" + "ab" * 10 + "\n")
    # k=2, do dai 1 -> -1
    tests.append("2\nz\n")
    # k=1, do dai toi da
    tests.append("1\n" + "z" * 10000 + "\n")
    # k=1000 khong hop le
    tests.append("1000\n" + "a" * 1000 + "b" * 999 + "\n")
    return tests[:15]


GENERATORS_B = {
    10: gen_kitukn,
    11: gen_uocchuoi,
    12: gen_xaucon,
    13: gen_xaucondx,
    14: gen_banphim,
    15: gen_xuathiendt,
    16: gen_nenxau,
    17: gen_gianenxau,
    18: gen_ktngoac,
    19: gen_kstring,
}

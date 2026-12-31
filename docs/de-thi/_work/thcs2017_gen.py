#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh 15 test cho 4 bai de THCS 2017."""
import random


def _mat(a):
    return "\n".join(" ".join(map(str, row)) for row in a)


def gen_dem_so():
    return [
        "8 4\n",
        "2 1\n",
        "10 1\n",
        "10 2\n",
        "100 2\n",
        "100 4\n",
        "100 6\n",
        "1000 3\n",
        "1000 8\n",
        "10000 4\n",
        "50000 6\n",
        "100000 2\n",
        "100000 4\n",
        "100000 1\n",
        "100000 100\n",
    ]


def gen_sieu_thi():
    rng = random.Random(4002)
    tests = ["5 2\n250 1000 100 3000 200\n"]

    def case(n, k, a):
        return f"{n} {k}\n" + " ".join(map(str, a)) + "\n"

    tests.append(case(1, 2, [500]))
    tests.append(case(2, 2, [100, 200]))
    tests.append(case(3, 2, [100, 200, 300]))
    tests.append(case(3, 5, [10, 20, 30]))
    tests.append(case(6, 3, [100] * 6))
    tests.append(case(4, 2, [1, 2, 3, 4]))
    tests.append(case(5, 3, [5, 4, 3, 2, 1]))
    tests.append(case(10, 2, [rng.randint(1, 100) for _ in range(10)]))
    tests.append(case(100, 2, [rng.randint(1, 10 ** 6) for _ in range(100)]))
    tests.append(case(1000, 2, [rng.randint(1, 10 ** 6) for _ in range(1000)]))
    tests.append(case(1000, 100, [rng.randint(1, 10 ** 6) for _ in range(1000)]))
    tests.append(case(999, 7, [rng.randint(1, 10 ** 6) for _ in range(999)]))
    tests.append(case(1000, 2, [10 ** 6] * 1000))
    tests.append(case(1000, 3, [rng.randint(1, 10 ** 6) for _ in range(1000)]))
    return tests


def gen_bien_doi_xau():
    rng = random.Random(4003)
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    tests = ["3\nabc\ncab\nbca\nacb\n"]

    def case(strings, target):
        return f"{len(strings)}\n" + "\n".join(strings) + "\n" + target + "\n"

    def rand_str(d, lo=0, hi=26):
        return "".join(rng.choice(alphabet[lo:hi]) for _ in range(d))

    def feasible(n, d, force_row0=False, small_alpha=False):
        hi = 3 if small_alpha else 26
        target = rand_str(d, 0, hi)
        strings = [rand_str(d, 0, hi) for _ in range(n)]
        if force_row0:
            strings[0] = target
        for k in range(d):
            if all(s[k] != target[k] for s in strings):
                r = rng.randrange(n)
                strings[r] = strings[r][:k] + target[k] + strings[r][k + 1:]
        return case(strings, target)

    def infeasible(n, d):
        target = rand_str(d)
        strings = []
        for _ in range(n):
            s = rand_str(d)
            # dam bao khong bao gio co ki tu target[0] o cot 0
            while s[0] == target[0]:
                s = rand_str(d)
            strings.append(s)
        return case(strings, target)

    tests.append(case(["aa", "aa"], "aa"))
    tests.append(case(["ab", "ba"], "ab"))
    tests.append(case(["ab", "cd"], "ac"))
    tests.append(case(["ab", "cd"], "ad"))
    tests.append(case(["zz"] * 5, "zz"))
    tests.append(feasible(5, 5))
    tests.append(feasible(50, 50, force_row0=True))
    tests.append(feasible(100, 100))
    tests.append(infeasible(10, 10))
    tests.append(feasible(100, 100, small_alpha=True))
    tests.append(feasible(2, 100))
    tests.append(feasible(100, 2))
    tests.append(feasible(100, 100, force_row0=True))
    tests.append(infeasible(100, 100))
    return tests


def gen_duong_bang():
    rng = random.Random(4004)
    tests = [
        "5 6\n4 2 2\n3 4 2 4 3 3\n4 5 2 2 5 3\n1 4 3 2 5 4\n3 4 2 1 5 3\n3 4 2 3 1 5\n"
    ]

    def rand_case(m, n, d, r, h, lo=-10 ** 4, hi=10 ** 4):
        a = [[rng.randint(lo, hi) for _ in range(n)] for _ in range(m)]
        return f"{m} {n}\n{d} {r} {h}\n" + _mat(a) + "\n"

    tests.append("2 2\n3 2 5\n1 1\n1 1\n")
    tests.append("2 2\n2 1 3\n3 4\n5 6\n")
    tests.append("3 3\n2 1 1\n1 2 3\n4 5 6\n7 8 9\n")
    tests.append("4 4\n3 2 7\n" + _mat([[7] * 4 for _ in range(4)]) + "\n")
    tests.append(rand_case(4, 4, 3, 2, 5))
    tests.append(rand_case(10, 10, 4, 3, 0 + 1, -100, 100))
    tests.append(rand_case(50, 50, 20, 10, 500))
    tests.append(rand_case(100, 100, 50, 25, 1000, -5000, 5000))
    tests.append(rand_case(500, 500, 300, 200, 5000))
    tests.append(rand_case(500, 500, 300, 1, 5000))
    tests.append(rand_case(500, 500, 2, 1, 5000))
    tests.append(rand_case(2, 500, 300, 2, 5000))
    tests.append(rand_case(500, 2, 300, 2, 5000))
    tests.append(rand_case(200, 200, 100, 50, 10 ** 4, -10 ** 4, 10 ** 4))
    return tests


GENERATORS = {
    "dem_so": gen_dem_so,
    "sieu_thi": gen_sieu_thi,
    "bien_doi_xau": gen_bien_doi_xau,
    "duong_bang": gen_duong_bang,
}

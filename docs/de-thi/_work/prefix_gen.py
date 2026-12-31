#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh 15 test cho tung bai contest prefix sum (stdin/stdout)."""
import random
import string


def _arr(a):
    return " ".join(map(str, a))


def gen_prefix_sum():
    rng = random.Random(2001)
    tests = [
        "5 3\n1 3 -2 3 4\n2 3\n1 4\n3 5\n",
        "1 1\n0\n1 1\n",
        "1 3\n-1000000000\n1 1\n1 1\n1 1\n",
        "5 5\n-1 -2 -3 -4 -5\n1 1\n1 5\n2 4\n3 3\n5 5\n",
        "10 10\n" + _arr([10 ** 9] * 10) + "\n" + "\n".join(f"{i} {i}" for i in range(1, 11)) + "\n",
    ]

    def rand_case(n, q, lo=-10 ** 9, hi=10 ** 9):
        a = [rng.randint(lo, hi) for _ in range(n)]
        qs = []
        for _ in range(q):
            l = rng.randint(1, n)
            r = rng.randint(l, n)
            qs.append(f"{l} {r}")
        return f"{n} {q}\n{_arr(a)}\n" + "\n".join(qs) + "\n"

    tests.append(rand_case(100, 100))
    tests.append(rand_case(1000, 1000))
    tests.append(rand_case(10000, 10000))
    tests.append("100000 1\n" + _arr([10 ** 9] * 100000) + "\n1 100000\n")
    tests.append(rand_case(100000, 100000))
    tests.append("100000 100000\n" + _arr([10 ** 9] * 100000) + "\n" + "\n".join(
        f"1 {r}" for r in range(1, 100001)) + "\n")
    tests.append("100000 100000\n" + _arr([(-1) ** i * 10 ** 9 for i in range(100000)]) + "\n" + "\n".join(
        f"{max(1, i - 1000)} {min(100000, i + 1000)}" for i in range(1, 100001)) + "\n")
    tests.append("2 100000\n-1000000000 1000000000\n" + "\n".join(
        "1 2" if i % 2 else "2 2" for i in range(100000)) + "\n")
    tests.append(rand_case(100000, 100000, 0, 0))
    tests.append(rand_case(99999, 99999))
    return tests


def gen_max_subarray():
    rng = random.Random(2002)
    tests = [
        "5\n1 3 -2 3 -5\n",
        "1\n-1\n",
        "1\n1\n",
        "1\n0\n",
        "10\n" + _arr([-10 ** 9] * 10) + "\n",
        "10\n" + _arr([10 ** 9] * 10) + "\n",
        "10\n" + _arr([1, -2, 3, -4, 5, -6, 7, -8, 9, -10]) + "\n",
        "2\n-1 1\n",
        "20\n" + _arr([0] * 20) + "\n",
    ]

    def rand_case(n, lo=-10 ** 9, hi=10 ** 9):
        a = [rng.randint(lo, hi) for _ in range(n)]
        return f"{n}\n{_arr(a)}\n"

    tests.append(rand_case(100))
    tests.append(rand_case(1000))
    tests.append("100000\n" + _arr([-10 ** 9] * 100000) + "\n")
    tests.append("100000\n" + _arr([10 ** 9] * 100000) + "\n")
    tests.append(rand_case(100000))
    tests.append(rand_case(99999))
    return tests


def gen_balanced_substring():
    rng = random.Random(2003)
    tests = [
        "10010\n",
        "0\n",
        "1\n",
        "01\n",
        "10\n",
        "0011\n",
        "0101\n",
        "000111\n",
        "00110011\n",
        "111000\n",
        "0" * 100000 + "\n",
        "1" * 100000 + "\n",
        "01" * 50000 + "\n",
        "".join(rng.choice("01") for _ in range(100000)) + "\n",
        "".join(rng.choice("01") for _ in range(99999)) + "\n",
    ]
    return tests


def gen_divisible_subarray():
    rng = random.Random(2004)
    tests = [
        "5 4\n1 3 -2 3 -5\n",
        "1 1\n0\n",
        "1 2\n1\n",
        "5 1\n" + _arr([1, 2, 3, 4, 5]) + "\n",
        "5 5\n" + _arr([0] * 5) + "\n",
        "6 3\n" + _arr([1, 2, 3, 4, 5, 6]) + "\n",
        "8 2\n" + _arr([1, -1, 1, -1, 1, -1, 1, -1]) + "\n",
        "100000 1\n" + _arr([10 ** 9] * 100000) + "\n",
    ]

    def rand_case(n, d, lo=-10 ** 9, hi=10 ** 9):
        a = [rng.randint(lo, hi) for _ in range(n)]
        return f"{n} {d}\n{_arr(a)}\n"

    tests.append(rand_case(100000, 100000))
    tests.append("100000 2\n" + _arr([1 if i % 2 else -1 for i in range(100000)]) + "\n")
    tests.append("100000 3\n" + _arr([0] * 100000) + "\n")
    tests.append(rand_case(99999, 99991))
    tests.append(rand_case(100000, 100000))
    tests.append(rand_case(100000, 7))
    tests.append("100000 100000\n" + _arr([10 ** 9] * 100000) + "\n")
    return tests


def gen_exact_sum():
    rng = random.Random(2005)
    tests = [
        "4 5\n1 4 -5 5\n",
        "1 5\n5\n",
        "1 0\n0\n",
        "1 0\n5\n",
        "5 0\n" + _arr([0] * 5) + "\n",
        "5 3\n" + _arr([1] * 5) + "\n",
        "10 0\n" + _arr([1, -1, 1, -1, 1, -1, 1, -1, 1, -1]) + "\n",
    ]

    def rand_case(n, x, lo, hi):
        a = [rng.randint(lo, hi) for _ in range(n)]
        return f"{n} {x}\n{_arr(a)}\n"

    tests.append("100000 0\n" + _arr([0] * 100000) + "\n")
    tests.append(rand_case(100000, 0, -1, 1))
    tests.append("100000 1000000000\n" + _arr([10 ** 9] * 100000) + "\n")
    tests.append("100000 -1000000000\n" + _arr([-10 ** 9] * 100000) + "\n")
    tests.append("100000 0\n" + _arr([1, -1] * 50000) + "\n")
    tests.append(rand_case(100000, 5, -1000, 1000))
    tests.append(rand_case(99999, 7, -10 ** 9, 10 ** 9))
    tests.append(rand_case(100000, 0, -5, 5))
    return tests


def gen_array_game():
    rng = random.Random(2006)
    tests = [
        "4\n1 1 1 -1\n",
        "1\n1\n",
        "1\n-1\n",
        "1\n0\n",
        "4\n1 1 1 1\n",
        "4\n-1 -1 -1 -1\n",
        "5\n0 0 0 0 0\n",
        "10\n" + _arr([1, -1] * 5) + "\n",
        "2\n1 -1\n",
        "3\n1 0 -1\n",
    ]

    def rand_case(n):
        a = [rng.choice([-1, 0, 1]) for _ in range(n)]
        return f"{n}\n{_arr(a)}\n"

    tests.append("100000\n" + _arr([1] * 100000) + "\n")
    tests.append("100000\n" + _arr([-1] * 100000) + "\n")
    tests.append("100000\n" + _arr([0] * 100000) + "\n")
    tests.append(rand_case(100000))
    tests.append(rand_case(99999))
    return tests


GENERATORS = {
    "prefix_sum": gen_prefix_sum,
    "max_subarray": gen_max_subarray,
    "balanced_substring": gen_balanced_substring,
    "divisible_subarray": gen_divisible_subarray,
    "exact_sum": gen_exact_sum,
    "array_game": gen_array_game,
}

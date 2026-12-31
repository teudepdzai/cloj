#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh 15 test cho tung bai contest mang 2 chieu."""
import random


def _mat(a):
    return "\n".join(" ".join(map(str, row)) for row in a)


def gen_swap_rows():
    rng = random.Random(3001)
    tests = ["4 3 2 4\n4 5 2\n6 4 6\n8 5 3\n5 6 7\n"]

    def rand_case(m, n, k=None, l=None):
        a = [[rng.randint(0, 10 ** 5) for _ in range(n)] for _ in range(m)]
        if k is None:
            k = rng.randint(1, m)
            l = rng.randint(1, m - 1)
            if l >= k:
                l += 1
        return f"{m} {n} {k} {l}\n" + _mat(a) + "\n"

    tests.append("2 2 1 2\n0 100000\n100000 0\n")
    tests.append("3 4 3 1\n1 2 3 4\n5 6 7 8\n9 10 11 12\n")
    tests.append(rand_case(5, 5))
    tests.append(rand_case(10, 10, 1, 10))
    tests.append(rand_case(20, 30))
    tests.append(rand_case(50, 50, 25, 26))
    tests.append(rand_case(100, 100))
    tests.append(rand_case(150, 200))
    tests.append(rand_case(300, 250))
    tests.append(rand_case(500, 500, 1, 500))
    tests.append(rand_case(800, 600))
    tests.append(rand_case(1000, 1000, 1, 1000))
    tests.append(rand_case(1000, 1000, 500, 501))
    tests.append(rand_case(999, 1000))
    return tests


def gen_football():
    rng = random.Random(3002)
    tests = ["5\n0 1 0 0 0\n1 0 1 3 3\n3 1 0 1 0\n3 0 1 0 0\n3 0 3 3 0\n"]

    def rand_case(n):
        a = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                r = rng.choice([0, 1, 3])
                a[i][j] = r
                a[j][i] = 3 if r == 0 else (0 if r == 3 else 1)
        return f"{n}\n" + _mat(a) + "\n"

    def draws(n):
        return f"{n}\n" + _mat([[0 if i == j else 1 for j in range(n)] for i in range(n)]) + "\n"

    # everyone wins and loses: 3-cycle groups
    def cycle(n):
        a = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                if (j - i) % n in (1, 2, 3):
                    a[i][j] = 3
                elif (j - i) % n in (n - 1, n - 2, n - 3):
                    a[i][j] = 0
                else:
                    a[i][j] = 1
        return f"{n}\n" + _mat(a) + "\n"

    tests.append("3\n0 1 1\n1 0 1\n1 1 0\n")  # all draws: no b, all c
    tests.append("2\n0 3\n0 0\n")  # 1 wins, 2 loses: b=1, c=1
    tests.append("2\n0 0\n3 0\n")  # 2 wins: b=2, c=2
    tests.append(cycle(6))  # nobody unbeaten
    tests.append(draws(4))
    tests.append("3\n0 3 3\n0 0 3\n0 0 0\n")  # strict order
    tests.append(rand_case(5))
    tests.append(rand_case(10))
    tests.append(rand_case(20))
    tests.append(rand_case(50))
    tests.append(rand_case(70))
    tests.append(rand_case(90))
    tests.append(rand_case(98))
    tests.append(rand_case(80))
    return tests[:15]


def gen_pascal():
    tests = ["5\n", "1\n", "2\n", "3\n", "4\n", "6\n", "10\n", "15\n", "20\n",
             "30\n", "50\n", "75\n", "90\n", "99\n", "100\n"]
    return tests


def gen_col_max_min():
    rng = random.Random(3004)
    tests = ["4 3\n4 5 2\n6 4 6\n8 5 3\n5 6 7\n"]

    def rand_case(m, n, lo=-10 ** 5, hi=10 ** 5):
        a = [[rng.randint(lo, hi) for _ in range(n)] for _ in range(m)]
        return f"{m} {n}\n" + _mat(a) + "\n"

    tests.append("2 2\n1 2\n3 4\n")
    tests.append("2 3\n5 5 5\n5 5 5\n")  # all cols tie
    tests.append("3 5\n-5 -1 -3 -2 -4\n-1 -5 -2 -3 -1\n-2 -2 -1 -4 -3\n")
    tests.append("5 4\n100000 -100000 0 7\n1 2 3 4\n5 6 7 8\n9 10 11 12\n-1 -2 -3 -4\n")
    tests.append(rand_case(10, 10))
    tests.append(rand_case(30, 50))
    tests.append(rand_case(100, 100))
    tests.append(rand_case(200, 300))
    tests.append(rand_case(500, 400))
    tests.append(rand_case(1000, 1000))
    tests.append(rand_case(1000, 1))
    tests.append(rand_case(1, 1000))
    tests.append(rand_case(1000, 1000, -10 ** 5, -1))
    tests.append(rand_case(999, 1000, 0, 10))
    return tests


def gen_row_sum_max():
    rng = random.Random(3005)
    tests = ["4 3\n-8 0 2\n-7 -6 -3\n-2 -2 6\n5 -3 -5\n"]

    def rand_case(m, n, lo=-10 ** 5, hi=10 ** 5):
        a = [[rng.randint(lo, hi) for _ in range(n)] for _ in range(m)]
        return f"{m} {n}\n" + _mat(a) + "\n"

    tests.append("2 2\n1 2\n3 4\n")
    tests.append("2 3\n-100000 -100000 -100000\n100000 100000 100000\n")
    tests.append("3 4\n0 0 0 0\n-1 -1 -1 -1\n1 1 1 1\n")
    tests.append("4 5\n5 5 5 5 5\n-5 -5 -5 -5 -5\n0 0 0 0 0\n1 2 3 4 5\n")
    tests.append(rand_case(10, 10))
    tests.append(rand_case(30, 50))
    tests.append(rand_case(100, 100))
    tests.append(rand_case(200, 300))
    tests.append(rand_case(500, 400))
    tests.append(rand_case(1000, 1000))
    tests.append(rand_case(1000, 1))
    tests.append(rand_case(1, 1000))
    tests.append(rand_case(1000, 1000, -10 ** 5, 10 ** 5))
    tests.append(rand_case(999, 1000, -100, 100))
    return tests


def gen_max_submatrix_fixed():
    rng = random.Random(3006)
    tests = ["3 4 2 2\n2 -10 -7 1\n4 -1 3 -5\n9 -3 0 7\n"]

    def rand_case(m, n, m1, n1, lo=-10 ** 5, hi=10 ** 5):
        a = [[rng.randint(lo, hi) for _ in range(n)] for _ in range(m)]
        return f"{m} {n} {m1} {n1}\n" + _mat(a) + "\n"

    tests.append("3 3 2 2\n1 2 3\n4 5 6\n7 8 9\n")
    tests.append("3 3 2 2\n-1 -2 -3\n-4 -5 -6\n-7 -8 -9\n")
    tests.append("4 4 2 2\n1 1 1 1\n1 1 1 1\n1 1 1 1\n1 1 1 1\n")  # ties -> 1 1
    tests.append("4 5 2 3\n1 2 3 4 5\n5 4 3 2 1\n1 2 3 4 5\n5 4 3 2 1\n")
    tests.append("5 5 4 4\n1 1 1 1 1\n1 9 9 9 1\n1 9 9 9 1\n1 9 9 9 1\n1 1 1 1 1\n")
    tests.append(rand_case(10, 10, 3, 4))
    tests.append(rand_case(20, 30, 5, 7))
    tests.append(rand_case(50, 50, 10, 20))
    tests.append(rand_case(100, 100, 50, 50))
    tests.append(rand_case(100, 100, 2, 2))
    tests.append(rand_case(100, 100, 99, 99))
    tests.append(rand_case(100, 100, 2, 99))
    tests.append(rand_case(100, 100, 99, 2))
    tests.append(rand_case(100, 100, 30, 60, -1000, 1000))
    return tests


def gen_saddle():
    rng = random.Random(3007)
    tests = ["3 4\n2 -10 -7 1\n4 -1 3 -5\n9 -3 0 7\n"]

    def rand_case(m, n, lo=-10 ** 5, hi=10 ** 5):
        a = [[rng.randint(lo, hi) for _ in range(n)] for _ in range(m)]
        return f"{m} {n}\n" + _mat(a) + "\n"

    tests.append("2 2\n1 2\n3 4\n")
    tests.append("2 2\n5 5\n5 5\n")  # 4 saddle points
    tests.append("3 3\n1 2 3\n4 5 6\n7 8 9\n")
    tests.append("3 3\n9 8 7\n6 5 4\n3 2 1\n")
    tests.append("2 2\n2 1\n3 4\n")  # none? check
    tests.append(rand_case(5, 5))
    tests.append(rand_case(10, 10))
    tests.append(rand_case(50, 50))
    tests.append(rand_case(100, 100))
    # constructed unique saddle for large
    a = [[i * 100 + j for j in range(1000)] for i in range(1000)]
    tests.append("1000 1000\n" + _mat(a) + "\n")
    tests.append(rand_case(1000, 1000))
    tests.append(rand_case(1000, 2))
    tests.append(rand_case(2, 1000))
    tests.append(rand_case(1000, 1000, 0, 10))
    return tests


def gen_lat_gach():
    rng = random.Random(3008)
    tests = ["4 5\n3 1 1 3 1\n0 2 3 2 2\n2 0 2 0 1\n1 3 1 3 1\n"]

    def rand_case(m, n):
        a = [[rng.randint(0, 3) for _ in range(n)] for _ in range(m)]
        return f"{m} {n}\n" + _mat(a) + "\n"

    tests.append("1 1\n0\n")
    tests.append("1 1\n3\n")
    tests.append("2 2\n0 1\n2 3\n")
    tests.append("3 4\n" + _mat([[i % 4 for j in range(4)] for i in range(3)]) + "\n")
    tests.append("4 4\n" + _mat([[3] * 4 for _ in range(4)]) + "\n")
    tests.append("4 4\n" + _mat([[1] * 4 for _ in range(4)]) + "\n")
    tests.append(rand_case(10, 10))
    tests.append(rand_case(50, 50))
    tests.append(rand_case(100, 100))
    tests.append(rand_case(300, 400))
    tests.append(rand_case(500, 500))
    tests.append(rand_case(1000, 1000))
    tests.append(rand_case(1000, 1))
    tests.append(rand_case(1, 1000))
    return tests


def gen_symmetric_submatrix():
    rng = random.Random(3009)
    tests = ["4\n7 6 8 9\n1 2 3 0\n2 4 5 7\n3 5 6 9\n"]

    def rand_case(N, lo=-10, hi=10):
        a = [[rng.randint(lo, hi) for _ in range(N)] for _ in range(N)]
        return f"{N}\n" + _mat(a) + "\n"

    tests.append("1\n42\n")
    tests.append("2\n1 2\n2 3\n")
    tests.append("2\n1 2\n3 4\n")
    tests.append("3\n1 2 3\n2 4 5\n3 5 6\n")
    tests.append("3\n1 2 3\n4 5 6\n7 8 9\n")
    tests.append("5\n" + _mat([[i * 5 + j for j in range(5)] for i in range(5)]) + "\n")
    # all equal 100x100 -> whole matrix
    tests.append("100\n" + _mat([[7] * 100 for _ in range(100)]) + "\n")
    tests.append(rand_case(10))
    tests.append(rand_case(50))
    tests.append(rand_case(100))
    # embedded symmetric block 40x40 at (20, 20)
    N = 80
    a = [[rng.randint(-100, 100) for _ in range(N)] for _ in range(N)]
    for i in range(40):
        for j in range(i + 1, 40):
            v = rng.randint(-100, 100)
            a[19 + i][19 + j] = v
            a[19 + j][19 + i] = v
    tests.append(f"{N}\n" + _mat(a) + "\n")
    # multiple largest symmetric blocks: block diagonal
    N = 60
    a = [[rng.randint(-1000, 1000) for _ in range(N)] for _ in range(N)]
    for i in range(30):
        for j in range(i + 1, 30):
            v = rng.randint(0, 5)
            a[i][j] = a[j][i] = v
            a[30 + i][30 + j] = a[30 + j][30 + i] = v
    tests.append(f"{N}\n" + _mat(a) + "\n")
    tests.append(rand_case(99))
    tests.append(rand_case(70, -100000, 100000))
    return tests


def gen_caro():
    rng = random.Random(3010)
    tests = [
        "10\n0101010000\n1001100101\n1010001111\n0001010000\n0010000000\n"
        "0101000101\n1001100000\n0100011010\n1001100000\n0100011010\n"
    ]

    def rand_case(N, p=0.5):
        return f"{N}\n" + "\n".join("".join("1" if rng.random() < p else "0" for _ in range(N)) for _ in range(N)) + "\n"

    tests.append("2\n00\n00\n")
    tests.append("2\n11\n11\n")
    tests.append("3\n101\n010\n101\n")
    tests.append("5\n11111\n10001\n10101\n10001\n11111\n")
    tests.append("4\n1000\n0100\n0010\n0001\n")
    tests.append("4\n0001\n0010\n0100\n1000\n")
    tests.append("5\n00000\n00000\n00111\n00000\n00000\n")
    tests.append("5\n10000\n10000\n10000\n10000\n10000\n")
    tests.append("100\n" + "\n".join("1" * 100 for _ in range(100)) + "\n")
    tests.append("100\n" + "\n".join("0" * 100 for _ in range(100)) + "\n")
    tests.append("100\n" + "\n".join("10" * 50 for _ in range(100)) + "\n")
    tests.append(rand_case(100))
    tests.append(rand_case(100, 0.7))
    tests.append(rand_case(99, 0.3))
    return tests


def gen_max_rect_sum():
    rng = random.Random(3011)
    tests = ["4\n0 -2 -7 0\n9 2 -6 2\n-4 1 -4 1\n-1 8 0 -2\n"]

    def rand_case(N, lo=-1000, hi=1000):
        a = [[rng.randint(lo, hi) for _ in range(N)] for _ in range(N)]
        return f"{N}\n" + _mat(a) + "\n"

    tests.append("1\n-5\n")
    tests.append("1\n7\n")
    tests.append("3\n-1 -2 -3\n-4 -5 -6\n-7 -8 -9\n")
    tests.append("3\n0 0 0\n0 0 0\n0 0 0\n")
    tests.append("3\n1 2 3\n4 5 6\n7 8 9\n")
    tests.append("5\n1 1 1 1 1\n1 1 1 1 1\n1 1 1 1 1\n1 1 1 1 1\n1 1 1 1 1\n")
    tests.append("5\n" + _mat([[(-1) ** (i + j) * 10 for j in range(5)] for i in range(5)]) + "\n")
    tests.append(rand_case(10))
    tests.append(rand_case(30))
    tests.append(rand_case(50))
    tests.append(rand_case(100))
    tests.append(rand_case(100, -32768, 32767))
    tests.append(rand_case(99, -100, 100))
    tests.append(rand_case(100, -10, 10))
    return tests


GENERATORS = {
    "swap_rows": gen_swap_rows,
    "football": gen_football,
    "pascal": gen_pascal,
    "col_max_min": gen_col_max_min,
    "row_sum_max": gen_row_sum_max,
    "max_submatrix_fixed": gen_max_submatrix_fixed,
    "saddle": gen_saddle,
    "lat_gach": gen_lat_gach,
    "symmetric_submatrix": gen_symmetric_submatrix,
    "caro": gen_caro,
    "max_rect_sum": gen_max_rect_sum,
}

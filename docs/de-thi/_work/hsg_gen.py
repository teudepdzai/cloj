#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh 15 test cho 34 bai HSG Ha Noi (moi bai dung 3 nhom test theo config)."""
import math
import random


def _rng(seed):
    return random.Random(seed)


def _mat(a):
    return "\n".join(" ".join(map(str, row)) for row in a)


def _distinct_sample(rng, lo, hi, k):
    """k so nguyen phan biet trong [lo, hi]."""
    if k > hi - lo + 1:
        raise ValueError("too many distinct values")
    if k * 4 > hi - lo + 1:
        vals = list(range(lo, hi + 1))
        rng.shuffle(vals)
        return vals[:k]
    s = set()
    out = []
    while len(out) < k:
        v = rng.randint(lo, hi)
        if v not in s:
            s.add(v)
            out.append(v)
    return out


# ===================== 2015 =====================
def gen_hsg2015_b1_phuong_trinh():
    rng = _rng(201501)
    tests = ["2 4 20", "2 4 5", "1 1 10", "3 5 7", "7 11 100"]
    for _ in range(5):
        tests.append(f"{rng.randint(2, 10000)} {rng.randint(2, 10000)} {rng.randint(1, 100000)}")
    tests += [
        "1 1 1000000000",
        "2 4 1000000000",
        "500000000 500000000 1000000000",
        "1000000000 999999999 1000000000",
        "999999937 999999929 999999999",
    ]
    return tests


def gen_hsg2015_b2_chia_nhom():
    rng = _rng(201502)
    def case(h, a):
        return f"{len(a)} {h}\n" + "\n".join(map(str, a))
    tests = [case(3, [-7, 27, -5, 26, 28, -6])]
    tests[0] = "6 3\n-7\n27\n-5\n26\n28\n-6"
    tests += [
        case(1, [0]),
        case(5, [-10, 10]),
        case(10, [-10, -5, 0, 5, 10]),
        case(3, [rng.randint(-20, 20) for _ in range(5)]),
    ]
    for _ in range(5):
        n = rng.randint(100, 1000)
        h = rng.randint(1, 100000)
        a = [rng.randint(-10**9, 10**9) for _ in range(n)]
        tests.append(case(h, a))
    n = 1000
    tests.append(case(100000, [i * 100000 for i in range(n)]))
    tests.append(case(99999, [i * 100000 for i in range(n)]))
    tests.append(case(10**9, [rng.randint(-10**9, 10**9) for _ in range(n)]))
    tests.append(case(1, [10**9 - i for i in range(n)]))
    tests.append(case(123456, sorted(rng.randint(-10**9, 10**9) for _ in range(n))))
    return tests


def gen_hsg2015_b3_max_x():
    return [
        "476", "2", "97", "100", "1024",
        "123456", "360", "999983", "999999999", "536870912",
        "1000000000", "735134400", "999966000", "999999937", "982451653",
    ]


def gen_hsg2015_b4_bang_so():
    rng = _rng(201504)
    tests = [
        "5 6\n1 2 1 4 5 4\n1 3 1 4 5 4\n3 1 2 3 3 4\n2 2 4 5 3 3\n2 2 3 2 1 1",
        "1 1\n1",
        "1 2\n1 1",
        "2 2\n1 2\n3 4",
        "3 3\n1 2 1\n2 1 2\n1 2 1",
    ]
    for _ in range(5):
        m = rng.randint(10, 100)
        n = rng.randint(10, 100)
        a = [[rng.randint(1, 5) for _ in range(n)] for _ in range(m)]
        tests.append(f"{m} {n}\n" + _mat(a))
    a = [[1] * 100 for _ in range(100)]
    tests.append("100 100\n" + _mat(a))
    a = [[1 + ((i + j) & 1) for j in range(100)] for i in range(100)]
    tests.append("100 100\n" + _mat(a))
    a = [[1 if i % 2 == 0 else 2 for j in range(100)] for i in range(100)]
    tests.append("100 100\n" + _mat(a))
    a = [[rng.randint(1, 20) for _ in range(100)] for _ in range(100)]
    tests.append("100 100\n" + _mat(a))
    a = [[1 + (i * 100 + j) % 2 for j in range(100)] for i in range(100)]
    tests.append("100 100\n" + _mat(a))
    return tests


# ===================== 2016 =====================
def gen_hsg2016_b1_tich_du():
    rng = _rng(201601)
    tests = [
        "5 10 11", "1 1 1", "1 5 1000000000", "2 4 6", "100 200 1000000000",
    ]
    for _ in range(5):
        a = rng.randint(1, 10000)
        b = rng.randint(a, 10000)
        c = rng.randint(1, 10**9)
        tests.append(f"{a} {b} {c}")
    for c in [10**9, 999999937, 999999999, 536870912, 1]:
        tests.append(f"1 10000 {c}")
    return tests


def gen_hsg2016_b2_diem_thuong():
    rng = _rng(201602)
    def case(a):
        return f"{len(a)}\n" + " ".join(map(str, a))
    tests = [case([6, 1, 7]), case([5]), case([5, 4, 3, 2, 1]),
             case([1, 2, 3, 4, 5]), case([4, 4, 3, 4, 4])]
    for _ in range(5):
        n = rng.randint(100, 30000)
        a = [rng.randint(1, 1000) for _ in range(n)]
        tests.append(case(a))
    tests.append(case([1000] * 30000))
    tests.append(case([(i % 1000) + 1 for i in range(30000)]))
    tests.append(case([rng.randint(1, 1000) for _ in range(30000)]))
    tests.append(case([1000 - (i % 1000) for i in range(30000)]))
    tests.append(case([1000 if i == 29999 else 1 for i in range(30000)]))
    return tests


def gen_hsg2016_b3_tim_xau():
    rng = _rng(201603)
    tests = ["2\nABC", "1\nA", "2\nAA", "3\nABA", "4\nABCD"]
    for _ in range(5):
        n = rng.randint(1, 10)
        x = "".join(rng.choice("abc") for _ in range(n))
        k = rng.randint(1, n + 1)
        tests.append(f"{k}\n{x}")
    tests.append("1\n" + "a" * 100)
    tests.append("2\n" + "a" * 100)
    tests.append("50\n" + "ab" * 50)
    tests.append("97\n" + "".join(rng.choice("abc") for _ in range(100)))
    tests.append("100\n" + "abcde" * 20)
    return tests


def gen_hsg2016_b4_di_chuyen_cay():
    rng = _rng(201604)
    tests = [
        "5 6 3\n1 3 3 3 3 4\n1 2 3 2 0 4\n3 2 2 2 4 4\n1 0 0 2 4 0\n1 2 3 0 4 4",
        "1 1 1\n1",
        "1 3 2\n1 1 2",
        "3 1 2\n1\n1\n0",
        "3 3 2\n1 0 0\n0 1 0\n0 0 1",
    ]
    for _ in range(5):
        m = rng.randint(10, 100)
        n = rng.randint(10, 100)
        t = rng.randint(2, 5)
        a = [[rng.randint(0, 5) for _ in range(n)] for _ in range(m)]
        tests.append(f"{m} {n} {t}\n" + _mat(a))
    tests.append("100 100 100\n" + _mat([[1] * 100 for _ in range(100)]))
    tests.append("100 100 2\n" + _mat([[1 + ((i + j) & 1) for j in range(100)] for i in range(100)]))
    tests.append("100 100 3\n" + _mat([[rng.randint(0, 4) for _ in range(100)] for _ in range(100)]))
    tests.append("100 100 50\n" + _mat([[1 if i % 2 == 0 else 2 for _ in range(100)] for i in range(100)]))
    tests.append("100 100 1\n" + _mat([[rng.randint(0, 3) for _ in range(100)] for _ in range(100)]))
    return tests


# ===================== 2018 =====================
def gen_hsg2018_b1_so_dac_biet():
    rng = _rng(201801)
    tests = [
        "11", "1", "999999999", "1000000000", "123456789",
    ]
    for n in [2, 7, 99, 12345, 987654321, 500000000]:
        tests.append(str(n))
    for _ in range(4):
        tests.append(str(rng.randint(1, 10**9)))
    return tests


def gen_hsg2018_b2_tang_qua():
    rng = _rng(201802)
    def case(a):
        return f"{len(a)}\n" + " ".join(map(str, a))
    tests = [case([6, -3, 0, 1, -1, 3, 2]), case([0]), case([-5, 5]),
             case([-5, 5, 0]), case(_distinct_sample(rng, -20, 20, 15))]
    for n in [100, 1000, 10000, 50000, 100000]:
        tests.append(case(_distinct_sample(rng, -100000, 100000, n)))
    tests.append(case(list(range(-100000, 100001))))
    tests.append(case(_distinct_sample(rng, -100000, 100000, 150000)))
    tests.append(case(_distinct_sample(rng, -100000, 100000, 200000)))
    tests.append(case(_distinct_sample(rng, -100000, 100000, 123456)))
    tests.append(case(list(range(100000, -100001, -1))))
    return tests


def gen_hsg2018_b3_xau_chung():
    rng = _rng(201803)
    tests = [
        "ab123abcba57\ncba12abcbad23",
        "abc7def\nxyz7uvw",
        "d1a\nb1c",
        "a12b\nx12y",
        "a319b\nc319d",
    ]
    letters = "abcdef"
    digits = "123456789"
    alphabet = letters + digits
    for _ in range(5):
        blk = rng.choice(digits) + "".join(rng.choice(digits) for _ in range(rng.randint(0, 7)))
        X = "".join(rng.choice(alphabet) for _ in range(rng.randint(1, 20))) + blk
        Y = "".join(rng.choice(alphabet) for _ in range(rng.randint(1, 20))) + blk + \
            "".join(rng.choice(alphabet) for _ in range(rng.randint(1, 10)))
        tests.append(X + "\n" + Y)
    for L in [100, 300, 500, 800, 1000]:
        blk = "".join(rng.choice(digits) for _ in range(min(L // 2, 200)))
        X = ("".join(rng.choice(alphabet) for _ in range((L - len(blk)) // 2)) + blk +
             "".join(rng.choice(alphabet) for _ in range(L - len(blk) - (L - len(blk)) // 2)))
        Y = ("".join(rng.choice(alphabet) for _ in range((L - len(blk)) // 2)) + blk +
             "".join(rng.choice(alphabet) for _ in range(L - len(blk) - (L - len(blk)) // 2)))
        tests.append(X + "\n" + Y)
    return tests


def gen_hsg2018_b4_lat_o():
    rng = _rng(201804)
    tests = [
        "3 6 2\n1 2 1 3 1 1\n2 1 4 1 4 3\n1 2 1 4 1 1",
        "1 1 1\n5",
        "1 5 2\n7 7 7 7 7",
        "2 2 4\n1 1 2 3",
        "5 5 3\n" + _mat([[rng.randint(1, 10) for _ in range(5)] for _ in range(5)]),
    ]
    for _ in range(5):
        m = n = 300
        k = rng.randint(1, 300)
        a = [[rng.randint(1, 1000) for _ in range(n)] for _ in range(m)]
        tests.append(f"{m} {n} {k}\n" + _mat(a))
    tests.append("300 300 1\n" + _mat([[1] * 300 for _ in range(300)]))
    tests.append("300 300 5\n" + _mat([[1 + ((i * 300 + j) % 5) for j in range(300)] for i in range(300)]))
    tests.append("300 300 10\n" + _mat([[rng.randint(1, 1000) for _ in range(300)] for _ in range(300)]))
    tests.append("300 300 20\n" + _mat([[rng.randint(1, 20) for _ in range(300)] for _ in range(300)]))
    tests.append("300 300 90000\n" + _mat([[rng.randint(1, 1000) for _ in range(300)] for _ in range(300)]))
    return tests


# ===================== 2020 =====================
def gen_hsg2020_b1_k_chu_so():
    rng = _rng(202001)
    def case(n):
        d = len(str(math.factorial(n)))
        k = rng.randint(1, min(18, d))
        return f"{n} {k}"
    tests = ["10 3", "1 1", "2 1", "3 1", "4 2"]
    for n in [5, 10, 50, 100, 500, 750, 999, 1000, 1000, 998]:
        tests.append(case(n))
    return tests


def gen_hsg2020_b2_chu_de():
    rng = _rng(202002)
    def case(a):
        return f"{len(a)}\n" + " ".join(map(str, a))
    tests = [case([1, 2, 3, 4, 5, 1, 2, 1, 2, 7, 5]), case([5]),
             case([5, 5, 5, 5, 5]), case(list(range(1, 11))),
             case([rng.randint(1, 20) for _ in range(15)])]
    for n in [100, 1000, 10000, 50000, 100000]:
        tests.append(case([rng.randint(1, 10**6) for _ in range(n)]))
    tests.append(case([1] * 10**6))
    tests.append(case(list(range(1, 1000001))))
    tests.append(case([(i % 1000) + 1 for i in range(10**6)]))
    tests.append(case([rng.randint(1, 10**6) for _ in range(500000)]))
    tests.append(case([rng.randint(1, 10**6) for _ in range(10**6)]))
    return tests


def gen_hsg2020_b3_nt_lon_nhat():
    rng = _rng(202003)
    tests = [
        "tt1234#abchgsjid5426",
        "abc7def",
        "991",
        "1000000007",
        "abc99991xyz",
    ]
    alphabet = "0123456789abcxyz#"
    for _ in range(5):
        s = "".join(rng.choice(alphabet) for _ in range(rng.randint(20, 200)))
        tests.append(s + "99991")
    tests += [
        "a99989b" + "0" * 100 + "99971" + "x" * 50,
        "".join(rng.choice(alphabet) for _ in range(450)) + "99991" +
        "".join(rng.choice(alphabet) for _ in range(450)),
        "9" * 1000,
        "1" + "0" * 999,
        "".join(rng.choice(alphabet) for _ in range(990)) + "999983",
    ]
    return tests


def gen_hsg2020_b4_mua_hang():
    rng = _rng(202004)
    def case(items, m):
        return f"{len(items)} {m}\n" + "\n".join(f"{x} {y} {z}" for x, y, z in items)
    tests = [
        "5 14\n9 10 1\n2 3 3\n2 3 3\n3 6 4\n5 10 4",
        case([(3, 5, 4)], 10),
        case([(2, 3, 5), (2, 4, 2)], 12),
        case([(2, 10, 1), (2, 10, 1), (2, 10, 1)], 4),
        case([(rng.randint(1, 8), rng.randint(1, 12), rng.randint(1, 5)) for _ in range(4)], 30),
    ]
    for _ in range(4):
        n = rng.randint(20, 100)
        m = rng.choice([1000, 2000, 3000, 4000, 5000])
        items = [(rng.randint(1, 100), rng.randint(1, 1000), rng.randint(1, 100)) for _ in range(n)]
        tests.append(case(items, m))
    tests.append(case([(2, 3, 100)] * 50, 200))
    for n, m in [(100, 50000), (200, 40000), (500, 50000), (300, 30000), (400, 20000)]:
        items = [(rng.randint(1, 10000), rng.randint(1, 10000), rng.randint(1, 100)) for _ in range(n)]
        tests.append(case(items, m))
    return tests


# ===================== 2021 =====================
def gen_hsg2021_b1_maxpro():
    rng = _rng(202101)
    tests = ["3 2 5 4", "2 -3 -2 100", "1 1 1 1", "-5 -4 -3 100", "0 -3 7 1000"]
    for _ in range(5):
        a, b, c = [rng.randint(-10**9, 10**9) for _ in range(3)]
        M = rng.randint(1, 10**9)
        tests.append(f"{a} {b} {c} {M}")
    for vals in [
        (10**18, 10**18, -10**18, 10**18),
        (-10**18, -10**18, 10**18, 999999999999999989),
        (10**18 - 1, 10**18 - 2, 10**18 - 3, 10**18),
        (-10**18, 10**18, 10**18, 7),
        (123456789012345678, -987654321098765432, 555555555555555555, 1000000000000000000),
    ]:
        tests.append(" ".join(map(str, vals)))
    return tests


def gen_hsg2021_b2_vote():
    rng = _rng(202102)
    def make_row(N, vals):
        return " ".join(vals)
    def case(rows):
        return f"{len(rows)}\n" + "\n".join(rows)

    # small/medium up to N=1000 (tests 0..9)
    tests = []
    tests.append("5\nX 0 X 0 X\nX 0 0 X X\n0 0 X 0 0\n0 X 0 X 0\n0 0 X X 0")
    tests.append("1\nX")
    tests.append("2\nX 0\n0 X")
    tests.append("3\n0 0 0\n0 0 0\n0 0 0")
    tests.append("4\nX X X X\nX X X X\nX X X X\nX X X X")
    for n in [10, 100, 500, 1000, 1000]:
        rows = []
        for i in range(n):
            rows.append(" ".join("X" if rng.random() < 0.5 else "0" for _ in range(n)))
        tests.append(f"{n}\n" + "\n".join(rows))
    # 30% N <= 5000 (tests 10..14), structured blocks for speed
    for n, p, shift, mode in [
        (1100, 7, 1, "block"),
        (1500, 11, 2, "block"),
        (2500, 13, 3, "block"),
        (3500, 5, 4, "block"),
        (5000, 17, 5, "block"),
    ]:
        tokens = ["X" if (k % p) < (p // 2 + (shift % 2)) else "0" for k in range(p)]
        rows = []
        for i in range(n):
            sh = (i * shift) % p
            seq = tokens[sh:] + tokens[:sh]
            row = (" ".join((seq * ((n // p) + 1))[:n]))
            rows.append(row)
        tests.append(f"{n}\n" + "\n".join(rows))
    return tests


def gen_hsg2021_b4_itable():
    rng = _rng(202104)
    def make_case(N, T, Q):
        lines = [f"{N} {T}"]
        for _ in range(T):
            k = rng.choice([1, 2])
            rc = rng.randint(1, N)
            x = rng.randint(1, N)
            y = rng.randint(1, N)
            lines.append(f"{k} {rc} {x} {y}")
        lines.append(str(Q))
        for _ in range(Q):
            lines.append(f"{rng.randint(1, N)} {rng.randint(1, N)}")
        return "\n".join(lines)
    tests = [
        "4 2\n1 2 1 4\n2 3 1 3\n3\n1 1\n2 2\n2 3",
        make_case(1, 1, 1),
        make_case(5, 2, 3),
        make_case(10, 10, 10),
        make_case(30, 50, 50),
        make_case(100, 100, 100),
        make_case(500, 500, 500),
        make_case(5000, 1000, 100000),
    ]
    # 30%: Q <= 499 (tests 8..11), T can be large
    for N, T, Q in [(5000, 10000, 100), (5000, 50000, 250), (5000, 100000, 400), (5000, 100000, 499)]:
        tests.append(make_case(N, T, Q))
    # 20%: unrestricted max (tests 12..14)
    for N, T, Q in [(5000, 100000, 100000), (5000, 100000, 100000), (5000, 100000, 100000)]:
        tests.append(make_case(N, T, Q))
    return tests


# ===================== 2022 =====================
def gen_hsg2022_b1_drb():
    rng = _rng(202201)
    tests = [
        "2\n5\n7\n3", "2\n3\n7\n5",
        "1\n1\n2\n1",
        "10\n5\n1\n5",
        "10\n5\n1\n6",
    ]
    for _ in range(5):
        S1, S2 = rng.sample(range(1, 100000), 2)
        V1 = rng.randint(1, 100000)
        V2 = rng.randint(1, 100000)
        tests.append(f"{S1}\n{V1}\n{S2}\n{V2}")
    for vals in [
        (1, 10**9, 10**9, 1),
        (10**9, 1, 1, 10**9),
        (123456789, 987654321, 987654322, 987654320),
        (999999999, 999999999, 1, 999999999),
        (1, 1, 10**9, 1),
    ]:
        S1, V1, S2, V2 = vals
        tests.append(f"{S1}\n{V1}\n{S2}\n{V2}")
    return tests


def gen_hsg2022_b2_arn():
    rng = _rng(202202)
    tests = [
        "AUAUGXXAUGXGX\nAUGX",
        "AAAAA\nAAA",
        "AGAX\nU",
        "A\nA",
        "AUXG\nAUGX",
    ]
    for _ in range(5):
        n = rng.randint(20, 200)
        S = "".join(rng.choice("AUGX") for _ in range(n))
        m = rng.randint(1, 8)
        X = "".join(rng.choice("AUGX") for _ in range(m))
        tests.append(S + "\n" + X)
    tests += [
        "A" * 1000 + "\nAAA",
        ("AU" * 500) + "\nAUA",
        ("AUGX" * 250) + "\nAUGX",
        "".join(rng.choice("AUGX") for _ in range(1000)) + "\nAUGXA",
        ("AG" * 500) + "\nGAGA",
    ]
    return tests


def gen_hsg2022_b3_tbg():
    rng = _rng(202203)
    tests = ["4 1 1", "10 3 2", "2 1 1", "100 99 100", "3 2 5"]
    for _ in range(7):
        X = rng.randint(2, 100)
        Y = rng.randint(1, X - 1)
        Z = rng.randint(1, 100)
        tests.append(f"{X} {Y} {Z}")
    tests += [
        "100000 1 100000",
        "100000 99999 100000",
        "99991 12345 87654",
    ]
    return tests


def gen_hsg2022_b4_hcn():
    rng = _rng(202204)
    def case(N, M, pts):
        return f"{N} {M} {len(pts)}\n" + "\n".join(f"{r} {c}" for r, c in pts)
    def rand_pts(N, M, K):
        cells = _distinct_sample(rng, 0, N * M - 1, K)
        return [(z // M + 1, z % M + 1) for z in cells]
    tests = [
        "4 5 4\n2 3\n2 5\n3 1\n4 4",
        "1 5 1\n1 3",
        "5 1 1\n3 1",
        "5 5 1\n1 1",
        case(10, 10, rand_pts(10, 10, 5)),
    ]
    for _ in range(3):
        tests.append(case(50, 50, rand_pts(50, 50, rng.randint(2, 200))))
    tests += [
        case(500, 500, rand_pts(500, 500, 50)),
        case(500, 500, rand_pts(500, 500, 300)),
        case(500, 500, rand_pts(500, 500, 1000)),
        case(500, 500, [(i * 2 % 500 + 1, i * 3 % 500 + 1) for i in range(500)]),
        case(10000, 10000, [(5000, 5000)]),
        case(10000, 10000, rand_pts(10000, 10000, 1000)),
        case(10000, 10000, [(i * 10 + 1, 10000 - i * 10) for i in range(1000)]),
    ]
    return tests


def gen_hsg2022_b5_vni():
    rng = _rng(202205)
    def case(a, qs):
        return f"{len(a)}\n" + " ".join(map(str, a)) + f"\n{len(qs)}\n" + "\n".join(map(str, qs))
    tests = []
    for n in [1, 2, 4, 10, 50, 200, 500, 1000]:
        a = [rng.randint(1, 100000) for _ in range(n)]
        tests.append(case(a, [rng.randint(1, n)]))
    for n in [5000, 20000, 50000, 100000]:
        a = [rng.randint(1, 100000) for _ in range(n)]
        tests.append(case(a, [rng.randint(1, n)]))
    tests.append("4\n1 2 5 4\n2\n1\n3")
    a = [rng.randint(1, 100000) for _ in range(1000)]
    tests.append(case(a, [rng.randint(1, 1000) for _ in range(100000)]))
    a = [rng.randint(1, 100000) for _ in range(100000)]
    tests.append(case(a, [rng.randint(1, 100000) for _ in range(100000)]))
    return tests


# ===================== 2023-2024 =====================
def gen_hsg2023_b1_hoahoc():
    rng = _rng(202301)
    tests = ["10 10", "0 0", "1 2", "3 2", "100 100"]
    for _ in range(5):
        tests.append(f"{rng.randint(0, 10**9)} {rng.randint(0, 10**9)}")
    tests += [
        "1000000000000000000 1000000000000000000",
        "1000000000000000000 1",
        "1 1000000000000000000",
        "999999999999999999 999999999999999998",
        f"{rng.randint(10**17, 10**18)} {rng.randint(10**17, 10**18)}",
    ]
    return tests


def gen_hsg2023_b2_uocchung():
    rng = _rng(202302)
    tests = ["30 40", "2 4", "12 18", "100 100", "30 30"]
    for _ in range(7):
        A = rng.randint(1, 1000)
        B = rng.randint(1, 1000)
        while math.gcd(A, B) <= 1:
            B = rng.randint(1, 1000)
        tests.append(f"{A} {B}")
    tests += [
        "999999999999 999999999999",
        "1000000000000 1000000000000",
        "999999999989 999999999989",
    ]
    return tests


def gen_hsg2023_b3_trochoi():
    rng = _rng(202303)
    def case(M, items):
        return f"{len(items)} {M}\n" + "\n".join(f"{s} {e}" for s, e in items)
    tests = []
    for _ in range(6):
        N = rng.randint(1, 10)
        items = [(rng.randint(1, 100), rng.randint(1, 100)) for _ in range(N)]
        tests.append(case(2, items))
    for _ in range(6):
        N = rng.randint(1, 100)
        M = rng.randint(3, 100)
        items = [(rng.randint(1, 10**9), rng.randint(1, 10**9)) for _ in range(N)]
        tests.append(case(M, items))
    tests.append(case(10**9, [(10**9, 10**9)]))
    tests.append(case(10**9, [(rng.randint(1, 10**9), rng.randint(1, 10**9)) for _ in range(100000)]))
    tests.append(case(1000, [(rng.randint(1, 10**9), rng.randint(1, 10**9)) for _ in range(100000)]))
    return tests


def gen_hsg2023_b4_robot():
    rng = _rng(202304)
    def case(N, M, grid, qs, K):
        return f"{N} {M} {len(qs)} {K}\n" + _mat(grid) + "\n" + "\n".join(map(str, qs))
    def rand_grid(N, M, lo=1, hi=10**9):
        return [[rng.randint(lo, hi) for _ in range(M)] for _ in range(N)]
    tests = []
    # M=1 (tests 0..2)
    tests.append(case(3, 1, [[1], [2], [1]], [0, 1], 3))
    tests.append(case(1000, 1, rand_grid(1000, 1, 1, 10**9), [rng.randrange(1000000) for _ in range(1000)], 1000000))
    tests.append(case(1000, 1, rand_grid(1000, 1, 1, 10**9), [rng.randrange(10**9) for _ in range(100000)], 10**9))
    # M=2, Q < 1000 (tests 3..5)
    for N, Q in [(10, 10), (500, 500), (1000, 999)]:
        K = rng.randint(2, 10**9)
        grid = rand_grid(N, 2, 1, 10**9)
        qs = [rng.randrange(K) for _ in range(Q)]
        tests.append(case(N, 2, grid, qs, K))
    # M,N,K <= 300 (tests 6..9)
    for N, M, K, Q in [(10, 10, 7, 10), (100, 100, 100, 1000), (300, 300, 300, 5000), (300, 300, 100, 100000)]:
        grid = rand_grid(N, M, 1, 10**9)
        qs = [rng.randrange(K) for _ in range(Q)]
        tests.append(case(N, M, grid, qs, K))
    # unrestricted (tests 10..14)
    tests.append(case(1000, 1000, rand_grid(1000, 1000, 1, 10**9),
                      [rng.randrange(10**9) for _ in range(1000)], 10**9))
    K = 1
    tests.append(case(1000, 1000, rand_grid(1000, 1000, 1, 10**9), [0] * 100000, K))
    K = 10**6
    tests.append(case(1000, 1000, rand_grid(1000, 1000, 1, 10**9),
                      [rng.randrange(K) for _ in range(100000)], K))
    K = 10
    tests.append(case(500, 1000, rand_grid(500, 1000, 1, 10**9),
                      [rng.randrange(K) for _ in range(100000)], K))
    K = 999983
    tests.append(case(1000, 1000, rand_grid(1000, 1000, 1, 10**9),
                      [rng.randrange(K) for _ in range(100000)], K))
    return tests


def gen_hsg2023_b5_doantot():
    rng = _rng(202305)
    def case(ints):
        return f"{len(ints)}\n" + "\n".join(f"{l} {r}" for l, r in ints)
    # L=R, N<=30 (tests 0..4)
    tests = [
        case([(1, 1)]),
        case([(5, 5)]),
        case([(i % 5 + 1, i % 5 + 1) for i in range(10)]),
        case([(rng.randint(1, 10), rng.randint(1, 10)) for _ in range(15)]),
        case([(rng.randint(1, 10**9), rng.randint(1, 10**9)) for _ in range(30)]),
    ]
    # R <= 1000 (tests 5..11)
    tests.append("6\n1 3\n4 5\n5 7\n3 4\n8 10\n9 11")
    for N in [10, 100, 1000, 5000, 50000, 100000]:
        ints = []
        for _ in range(N):
            l = rng.randint(1, 1000)
            r = rng.randint(l, 1000)
            ints.append((l, r))
        tests.append(case(ints))
    # tests 12..14 unrestricted, N up to 1e5
    ints = []
    for _ in range(100000):
        l = rng.randint(1, 10**9)
        r = min(10**9, l + rng.randint(0, 10**6))
        ints.append((l, r))
    tests.append(case(ints))
    tests.append(case([(1, 10**9)] * 100000))
    ints = []
    for _ in range(100000):
        l = rng.randint(1, 10**9)
        r = min(10**9, l + rng.randint(0, 10**9))
        ints.append((l, r))
    tests.append(case(ints))
    return tests


# ===================== 2025-2026 =====================
def gen_hsg2025_b1_choxuan():
    rng = _rng(202501)
    tests = ["1000000\n50000", "350000\n50000", "200000\n50000",
             "1\n1", "7\n1"]
    for _ in range(5):
        tests.append(f"{rng.randint(1, 10**6)}\n{rng.randint(1, 10**6)}")
    tests += [
        "1000000000\n1",
        "1000000000\n142857142",
        "1000000000\n142857143",
        "1000000000\n1000000000",
        "999999999\n142857142",
    ]
    return tests


def gen_hsg2025_b2_canbang():
    rng = _rng(202502)
    def case(a, K):
        return f"{len(a)} {K}\n" + " ".join(map(str, a))
    tests = [case([4, 1, 7, 8, 5, 6], 1)]
    # K=1, N<=1000, 0<=Ai<=1000 (tests 0..9)
    for n in [1, 2, 5, 10, 50, 100, 500, 1000]:
        a = _distinct_sample(rng, 0, 1000, n)
        tests.append(case(a, 1))
    tests.append(case(list(range(0, 1000)), 1))
    # K=1, 0<=Ai<=1e6 (tests 10..12)
    tests.append(case(_distinct_sample(rng, 0, 10**6, 100000), 1))
    tests.append(case(list(range(0, 100000)), 1))
    tests.append(case([i * 10 for i in range(100000)] , 1))
    # general K (tests 13..14)
    tests.append(case([4, -1, 7, 8, 5, 6], 2))
    a = _distinct_sample(rng, -10**9, 10**9, 100000)
    tests.append(case(a, 1234567))
    return tests


def gen_hsg2025_b3_khoangcach():
    rng = _rng(202503)
    alpha = "abcdefghijklmnopqrstuvwxyz"
    def case(S, qs):
        return S + f"\n{len(qs)}\n" + "\n".join(f"{l} {r}" for l, r in qs)
    tests = []
    # 50%: Q=1, N<=1000 (tests 0..7)
    for n in [1, 2, 5, 10, 26, 100, 500, 1000]:
        S = "".join(rng.choice(alpha) for _ in range(n))
        tests.append(case(S, [(1, n)]))
    # 20%: Q=1, N up to 1e5 (tests 8..10)
    for n in [2000, 50000, 100000]:
        S = "".join(rng.choice(alpha) for _ in range(n))
        tests.append(case(S, [(1, n)]))
    # 20%: N<=1000 (tests 11..13)
    tests.append(case("abcyzz", [(1, 3), (2, 5), (5, 6)]))
    S = "".join(rng.choice(alpha) for _ in range(100))
    tests.append(case(S, [(rng.randint(1, 100), 0) for _ in range(100000)]))
    # fix query ranges for above
    tests[-1] = case(S, [(lambda l: (l, rng.randint(l, 100)))(rng.randint(1, 100)) for _ in range(100000)])
    S = "".join(rng.choice(alpha) for _ in range(1000))
    qs = [(lambda l: (l, rng.randint(l, 1000)))(rng.randint(1, 1000)) for _ in range(100000)]
    tests.append(case(S, qs))
    # 10%: unrestricted (test 14)
    S = "".join(rng.choice(alpha) for _ in range(100000))
    qs = [(lambda l: (l, rng.randint(l, 100000)))(rng.randint(1, 100000)) for _ in range(100000)]
    tests.append(case(S, qs))
    return tests


def gen_hsg2025_b4_xoadoan():
    rng = _rng(202504)
    def case(a, S):
        return f"{len(a)}\n" + " ".join(map(str, a)) + f"\n{S}"
    tests = ["3\n4 2 1\n0", "3\n1 2 0\n5", "1\n0\n0", "1\n5\n-1", "2\n1 1\n1"]
    tests.append(case([rng.randint(0, 100) for _ in range(100)], rng.randint(-10, 500)))
    # N<=5000 nonnegative (tests 6..8)
    for n in [500, 2000, 5000]:
        a = [rng.randint(0, 1000) for _ in range(n)]
        tests.append(case(a, rng.randint(-1000, sum(a) // 2)))
    # Ai>=0, N up to 1e5 (tests 9..11)
    tests.append(case([rng.randint(0, 10**9) for _ in range(10000)], rng.randint(0, 10**12)))
    tests.append(case(list(range(1, 50001)), 100000))
    tests.append(case([10**9] * 100000, 10**12))
    # unrestricted (tests 12..14)
    tests.append("5\n4 -5 4 4 -2\n0")
    tests.append("3\n1 2 3\n-2")
    a = [rng.randint(-10**9, 10**9) for _ in range(100000)]
    tests.append(case(a, rng.randint(-10**12, 10**12)))
    return tests


def gen_hsg2025_b5_bansung():
    rng = _rng(202505)
    def case(K, a):
        return f"{len(a)} {K}\n" + " ".join(map(str, a))
    tests = ["6 3\n6 7 1 3 2 1"]
    # N,K<=30, Ai<=30 (tests 0..4)
    for _ in range(4):
        n = rng.randint(1, 30); K = rng.randint(1, 30)
        a = [rng.randint(1, 30) for _ in range(n)]
        tests.append(case(K, a))
    # K=1 (tests 5..7)
    tests.append("3 1\n3 7 3")
    tests.append(case(1, [rng.randint(1, 10**9) for _ in range(100000)]))
    tests.append(case(1, [rng.randint(1, 10**9) for _ in range(200000)]))
    # N<=1000 (tests 8..11)
    for n, K in [(100, 100), (500, 1000), (1000, 10**9), (1000, 50000)]:
        a = [rng.randint(1, 10**9) for _ in range(n)]
        tests.append(case(K, a))
    # unrestricted (tests 12..14)
    tests.append(case(1000, [rng.randint(1, 10**9) for _ in range(100000)]))
    tests.append(case(50, [rng.randint(1, 10**9) for _ in range(200000)]))
    tests.append(case(10**9, [10**9] * 200000))
    return tests


# ===================== Bo sung: 2021 DELROW + 2024-2025 =====================
def _delrow_case(n, m, start):
    """Sinh bảng N x M có các cột đôi một khác nhau; thông tin phân biệt nằm ở các dòng start..start+L-1."""
    L = 1
    while 26 ** L < m:
        L += 1
    if start + L > n:
        raise ValueError("block exceeds n")
    rows = [None] * n
    for r in range(n):
        # Các dòng ngoài khối giống nhau trên mọi cột; đổi kí tự theo dòng cho đa dạng.
        rows[r] = bytearray(bytes([97 + (r % 26)]) * m)
    for j in range(m):
        v = j
        for t in range(L - 1, -1, -1):
            digit = v % 26
            v //= 26
            rows[start + t][j] = 97 + digit
    return f"{n} {m}\n" + b"\n".join(rows).decode() + "\n"


def gen_hsg2021_b3_delrow():
    return [
        "5 4\nqwpt\nabcf\nbvoa\nabka\nbbhb",
        _delrow_case(1, 26, 0),
        _delrow_case(2, 26, 0),
        _delrow_case(100, 100, 0),
        _delrow_case(100, 100, 98),
        _delrow_case(100, 100, 40),
        _delrow_case(500, 500, 0),
        _delrow_case(500, 500, 497),
        _delrow_case(500, 300, 250),
        _delrow_case(300, 500, 0),
        _delrow_case(499, 499, 100),
        _delrow_case(5000, 5000, 0),
        _delrow_case(5000, 5000, 4997),
        _delrow_case(5000, 4000, 2000),
        _delrow_case(3000, 5000, 0),
    ]


def gen_hsg2024_2025_b1_cathinh():
    rng = _rng(20242501)
    tests = [
        "8\n7\n3",
        "5\n5\n3",
        "10\n10\n11",
        "100\n200\n1",
        "99\n100\n10",
    ]
    tests += [
        "1000\n1000\n7",
        "999999\n123456\n789",
        "1000000\n1000000\n999983",
        f"{rng.randint(1000, 10**6)}\n{rng.randint(1000, 10**6)}\n{rng.randint(1, 10**4)}",
        f"{rng.randint(10**5, 10**6)}\n{rng.randint(10**5, 10**6)}\n{rng.randint(10**4, 10**5)}",
    ]
    tests += [
        "1000000000\n1000000000\n1",
        "1000000000\n999999999\n999999937",
        "1000000000\n999999999\n500000000",
        "999999937\n999999929\n123456789",
        "1000000000\n1\n1000000000",
    ]
    return tests


def gen_hsg2024_2025_b2_machdna():
    rng = _rng(20242502)
    tests = [
        # 0..2: |S|=2, chu so + nucleotide
        "1A",
        "9C",
        "4T",
        # 3..5: chi co mot loai nucleotide (mã nén chuẩn chỉ gồm một cặp)
        "100000A",
        "99999G",
        "12345T",
        # 6..11: cac doan dai < 10
        "1A1T1G1C",
        "9A1T9G1C",
    ]
    bases = "ATGC"
    for seed_idx in range(4):
        runs = 500 if seed_idx != 2 else 400
        parts = []
        for i in range(runs):
            if seed_idx == 0:
                b = bases[i % 4]
            elif seed_idx == 1:
                b = "AT"[i % 2]
            elif seed_idx == 2:
                b = bases[(i * 3 + 1) % 4]
            else:
                b = bases[(i * 5) % 4]
            parts.append(f"{rng.randint(1, 9)}{b}")
        tests.append("".join(parts))
    # 12..14: khong rang buoc them
    tests.append("5A2G1A11T1C")
    tests.append("".join("400" + bases[i % 4] for i in range(250)))
    tests.append("".join("1000" + bases[i % 4] for i in range(100)))
    return tests


def gen_hsg2024_2025_b3_dayden():
    rng = _rng(20242503)

    def case(n, m, q, k, xs, ps):
        return f"{n} {m} {q} {k}\n" + " ".join(map(str, xs)) + "\n" + " ".join(map(str, ps))

    tests = [
        "7 2 4 1\n3 5\n2 7 4 5",
        case(1, 1, 1, 0, [1], [1]),
        case(10, 1, 3, 10, [5], [1, 5, 10]),
        case(5, 3, 5, 0, [1, 1, 1], [1, 2, 3, 4, 5]),
    ]
    tests.append(case(1000, 1000, 1000, 0,
                      [rng.randint(1, 1000) for _ in range(1000)],
                      [rng.randint(1, 1000) for _ in range(1000)]))
    tests.append(case(1000, 1000, 1000, 500,
                      [rng.randint(1, 1000) for _ in range(1000)],
                      [rng.randint(1, 1000) for _ in range(1000)]))
    tests.append(case(20, 2, 8, 3, [10, 10], [1, 7, 8, 10, 13, 14, 20, 5]))
    tests.append(case(100, 50, 100, 10,
                      [rng.randint(1, 100) for _ in range(50)],
                      [rng.randint(1, 100) for _ in range(100)]))
    tests.append(case(1000, 999, 1000, 1,
                      [rng.randint(1, 1000) for _ in range(999)],
                      [rng.randint(1, 1000) for _ in range(1000)]))
    # N,M <= 1e5
    tests.append(case(100000, 1, 100000, 50000, [50000], list(range(1, 100001))))
    tests.append(case(100000, 100000, 100000, 0,
                      [rng.randint(1, 100000) for _ in range(100000)],
                      [rng.randint(1, 100000) for _ in range(100000)]))
    tests.append(case(99999, 100000, 100000, 12345,
                      [rng.randint(1, 99999) for _ in range(100000)],
                      [rng.randint(1, 99999) for _ in range(100000)]))
    # Khong rang buoc them
    tests.append(case(10**9, 100000, 100000, 123456789,
                      [rng.randint(1, 10**9) for _ in range(100000)],
                      [rng.randint(1, 10**9) for _ in range(100000)]))
    tests.append(case(10**9, 100000, 100000, 0,
                      [rng.randint(1, 10**9) for _ in range(100000)],
                      [rng.randint(1, 10**9) for _ in range(100000)]))
    tests.append(case(999999937, 99999, 100000, 500000000,
                      [rng.randint(1, 999999937) for _ in range(99999)],
                      [rng.randint(1, 999999937) for _ in range(100000)]))
    return tests


def gen_hsg2024_2025_b4_trochoi():
    rng = _rng(20242504)

    def case(n, queries):
        return f"{n} {len(queries)}\n" + "\n".join(f"{p} {x} {y}" for p, x, y in queries)

    def rand_queries(n, q, mode="random"):
        out = []
        for i in range(q):
            if mode == "same":
                p = max(1, min(n * n, 12345))
            elif mode == "row1":
                p = (i % min(q, n)) + 1
            else:
                p = rng.randint(1, n * n)
            out.append((p, rng.randint(1, n), rng.randint(1, n)))
        return out

    tests = [
        "5 3\n17 2 5\n5 4 2\n18 1 1",
        case(1, [(1, 1, 1)]),
        case(3, [(5, 1, 1), (9, 3, 3), (1, 2, 2), (8, 1, 1), (3, 3, 2)]),
        case(99, rand_queries(99, 100)),
        case(99, rand_queries(99, 100, "same")),
        case(5, rand_queries(5, 100)),
        case(1499, rand_queries(1499, 1500)),
        case(999, rand_queries(999, 1500)),
        case(1499, rand_queries(1499, 1000, "same")),
        case(101, rand_queries(101, 1500)),
        case(1499, rand_queries(1499, 1)),
        case(777, rand_queries(777, 1499)),
        case(29999, rand_queries(29999, 2000)),
        case(29999, rand_queries(29999, 2000, "row1")),
        case(29997, rand_queries(29997, 2000)),
    ]
    return tests


def gen_hsg2024_2025_b5_muahang():
    rng = _rng(20242505)

    def case(a, t, m):
        return f"{len(a)} {m}\n" + " ".join(map(str, a)) + "\n" + " ".join(map(str, t))

    def rand_t(n):
        return [rng.randint(1, 10**9) for _ in range(n)]

    tests = [
        case([1], [7], 1),
        case([1] * 100000, rand_t(100000), 1),
        case([1, 2], [5, 7], 2),
    ]
    perm = list(range(1, 1001))
    rng.shuffle(perm)
    tests.append(case(perm, rand_t(1000), 1000))
    perm = list(range(1, 100001))
    rng.shuffle(perm)
    tests.append(case(perm, rand_t(100000), 100000))
    # N <= 2000
    tests.append("5 2\n1 2 1 1 2\n5 10 6 8 3")
    tests.append(case([(i % 2) + 1 for i in range(2000)], rand_t(2000), 2))
    tests.append(case([(i % 100) + 1 for i in range(2000)], rand_t(2000), 100))
    m = 1000
    a = list(range(1, m + 1)) + [rng.randint(1, m) for _ in range(2000 - m)]
    rng.shuffle(a)
    tests.append(case(a, rand_t(2000), m))
    # Khong rang buoc them
    tests.append(case([(i % 2) + 1 for i in range(100000)], rand_t(100000), 2))
    tests.append(case([(i % 100) + 1 for i in range(100000)], rand_t(100000), 100))
    tests.append(case([(i % 1000) + 1 for i in range(100000)], rand_t(100000), 1000))
    m = 50000
    a = list(range(1, m + 1)) + list(range(1, m + 1))
    rng.shuffle(a)
    tests.append(case(a, rand_t(100000), m))
    perm = list(range(1, 100001))
    rng.shuffle(perm)
    tests.append(case(perm, rand_t(100000), 100000))
    tests.append(case([1] * 49999 + [2] + [3] * 49999, rand_t(99999), 3))
    return tests


GENERATORS = {
    "hsg2015_b1_phuong_trinh": gen_hsg2015_b1_phuong_trinh,
    "hsg2015_b2_chia_nhom": gen_hsg2015_b2_chia_nhom,
    "hsg2015_b3_max_x": gen_hsg2015_b3_max_x,
    "hsg2015_b4_bang_so": gen_hsg2015_b4_bang_so,
    "hsg2016_b1_tich_du": gen_hsg2016_b1_tich_du,
    "hsg2016_b2_diem_thuong": gen_hsg2016_b2_diem_thuong,
    "hsg2016_b3_tim_xau": gen_hsg2016_b3_tim_xau,
    "hsg2016_b4_di_chuyen_cay": gen_hsg2016_b4_di_chuyen_cay,
    "hsg2018_b1_so_dac_biet": gen_hsg2018_b1_so_dac_biet,
    "hsg2018_b2_tang_qua": gen_hsg2018_b2_tang_qua,
    "hsg2018_b3_xau_chung": gen_hsg2018_b3_xau_chung,
    "hsg2018_b4_lat_o": gen_hsg2018_b4_lat_o,
    "hsg2020_b1_k_chu_so": gen_hsg2020_b1_k_chu_so,
    "hsg2020_b2_chu_de": gen_hsg2020_b2_chu_de,
    "hsg2020_b3_nt_lon_nhat": gen_hsg2020_b3_nt_lon_nhat,
    "hsg2020_b4_mua_hang": gen_hsg2020_b4_mua_hang,
    "hsg2021_b1_maxpro": gen_hsg2021_b1_maxpro,
    "hsg2021_b2_vote": gen_hsg2021_b2_vote,
    "hsg2021_b4_itable": gen_hsg2021_b4_itable,
    "hsg2022_b1_drb": gen_hsg2022_b1_drb,
    "hsg2022_b2_arn": gen_hsg2022_b2_arn,
    "hsg2022_b3_tbg": gen_hsg2022_b3_tbg,
    "hsg2022_b4_hcn": gen_hsg2022_b4_hcn,
    "hsg2022_b5_vni": gen_hsg2022_b5_vni,
    "hsg2023_b1_hoahoc": gen_hsg2023_b1_hoahoc,
    "hsg2023_b2_uocchung": gen_hsg2023_b2_uocchung,
    "hsg2023_b3_trochoi": gen_hsg2023_b3_trochoi,
    "hsg2023_b4_robot": gen_hsg2023_b4_robot,
    "hsg2023_b5_doantot": gen_hsg2023_b5_doantot,
    "hsg2025_b1_choxuan": gen_hsg2025_b1_choxuan,
    "hsg2025_b2_canbang": gen_hsg2025_b2_canbang,
    "hsg2025_b3_khoangcach": gen_hsg2025_b3_khoangcach,
    "hsg2025_b4_xoadoan": gen_hsg2025_b4_xoadoan,
    "hsg2025_b5_bansung": gen_hsg2025_b5_bansung,
    "hsg2021_b3_delrow": gen_hsg2021_b3_delrow,
    "hsg2024_2025_b1_cathinh": gen_hsg2024_2025_b1_cathinh,
    "hsg2024_2025_b2_machdna": gen_hsg2024_2025_b2_machdna,
    "hsg2024_2025_b3_dayden": gen_hsg2024_2025_b3_dayden,
    "hsg2024_2025_b4_trochoi": gen_hsg2024_2025_b4_trochoi,
    "hsg2024_2025_b5_muahang": gen_hsg2024_2025_b5_muahang,
}

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh input cho 10 bai dau (moi bai 15 test)."""
import random
import string


def _rand_word(rng, lo=1, hi=10, alphabet=None):
    alphabet = alphabet or (string.ascii_letters + string.digits)
    return "".join(rng.choice(alphabet) for _ in range(rng.randint(lo, hi)))


def gen_demtu():
    rng = random.Random(1001)
    tests = [
        "Ha Noi  tp vi hoa   binh.\n",
        "hello\n",
        "   hello   world   \n",
        "a  b  c  d  e  f  g  h  i  j\n",
        "123 456 789 abc XYZ\n",
    ]
    while len(tests) < 15:
        parts = []
        nwords = rng.randint(1, 35)
        for i in range(nwords):
            parts.append(_rand_word(rng, 1, 10))
        seps = [rng.choice(["", "", " "]) + " " * rng.randint(1, 4) for _ in range(nwords)]
        s = "".join(p + sep for p, sep in zip(parts, seps))
        if rng.random() < 0.3:
            s = " " * rng.randint(1, 3) + s
        s = s[:255].rstrip("\n") + "\n"
        if s.strip():
            tests.append(s)
    return tests[:15]


def gen_tinhtong():
    rng = random.Random(1002)
    tests = [
        "toan 5000, ly 4500, hoa 4300a\n",
        "abcxyz\n",
        "0 00 000\n",
        "999999999\n",
        "a1b22c333d4444e55555z\n",
        "12ab34cd56\n",
    ]
    while len(tests) < 15:
        chunks = []
        total = 0
        length = 0
        while length < 250:
            r = rng.random()
            kind = "letters" if r < 0.25 else ("spaces" if r < 0.4 else "num")
            if kind == "letters":
                chunk = _rand_word(rng, 1, 6, string.ascii_letters)
            elif kind == "spaces":
                chunk = " " * rng.randint(1, 3)
            else:
                limit = min(500000, 1000000000 - total)
                if limit <= 0:
                    break
                elif rng.random() < 0.15 and limit >= 999999999:
                    chunk = "999999999"
                    total += 999999999
                else:
                    hi = min(limit, rng.choice([9, 99, 999, 9999, 999999]))
                    val = rng.randint(0, hi)
                    total += val
                    chunk = str(val)
            if not chunk or length + len(chunk) > 255:
                continue
            chunks.append(chunk)
            length += len(chunk)
            if length >= 250:
                break
        if not chunks:
            chunks = ["abc 123"]
        s = "".join(chunks)
        tests.append(s[:255] + "\n")
    return tests[:15]


def gen_tltp():
    rng = random.Random(1003)
    tests = ["1E\n", "0\n", "F\n", "10\n", "FF\n", "100\n", "ABCDEF\n",
             "F" * 15 + "\n", "800000000000000\n", "0001E\n"]
    while len(tests) < 15:
        ln = rng.choice([1, 2, 3, 5, 8, 11, 14])
        s = "".join(rng.choice("0123456789ABCDEF") for _ in range(ln))
        if ln > 1 and rng.random() < 0.8:
            s = rng.choice("123456789ABCDEF") + s[1:]
        tests.append(s + "\n")
    return tests[:15]


def gen_chuanhoa():
    rng = random.Random(1004)
    tests = [
        "nGuyEn Le  truOng  thanH\n",
        "a\n",
        "aBcD\n",
        "   le   vAn   aN   \n",
        "HOANG THI NGOC LAN\n",
        "nguyen van an\n",
    ]
    while len(tests) < 15:
        words = []
        for _ in range(rng.randint(1, 5)):
            words.append(_rand_word(rng, 1, 8, string.ascii_letters).swapcase() if rng.random() < 0.5
                         else _rand_word(rng, 1, 8, string.ascii_letters))
        sep = lambda: " " * rng.randint(1, 4)
        s = "".join(w + sep() for w in words).strip()
        if rng.random() < 0.3:
            s = "  " + s
        if rng.random() < 0.3:
            s += "   "
        s = s[:50]
        tests.append(s + "\n")
    return tests[:15]


def gen_tachhdt():
    return [
        "Nguyen Le Truong Thanh\n",
        "Nguyen Van An\n",
        "Tran Thi Thu Huong\n",
        "Le Quang Huy\n",
        "Pham Minh Anh\n",
        "Hoang Thi Ngoc Lan\n",
        "Vu Duc Thinh\n",
        "Dang Nguyen Bao Tram\n",
        "Bui Xuan Truong\n",
        "Do Hai Yen\n",
        "Ngo Thi Kim Oanh\n",
        "Duong Van Bach\n",
        "Ly Tieu Long\n",
        "Truong Cong Dinh\n",
        "Mai Thi Thanh Thao\n",
    ]


def gen_npbp():
    rng = random.Random(1006)
    tests = ["1010101111\n", "0\n", "1\n", "111\n", "1000\n",
             "1" + "0" * 199 + "\n", ("10" * 100) + "\n", "1" * 200 + "\n",
             "000101\n"]
    while len(tests) < 15:
        ln = rng.choice([4, 7, 12, 20, 50, 100, 150, 200])
        s = "".join(rng.choice("01") for _ in range(ln))
        if ln > 1 and rng.random() < 0.8:
            s = "1" + s[1:]
        tests.append(s + "\n")
    return tests[:15]


def gen_msnp():
    rng = random.Random(1007)
    tests = ["2A\n", "0\n", "F\n", "10\n", "FF\n", "ABCDEF\n",
             "F" * 50 + "\n", "1234567890ABCDEF\n", "00A\n"]
    while len(tests) < 15:
        ln = rng.choice([1, 3, 6, 10, 16, 25, 40, 50])
        s = "".join(rng.choice("0123456789ABCDEF") for _ in range(ln))
        if ln > 1 and rng.random() < 0.8:
            s = rng.choice("123456789ABCDEF") + s[1:]
        tests.append(s + "\n")
    return tests[:15]


def gen_demxau():
    rng = random.Random(1008)
    tests = [
        "abc\nabcdabc\n",
        "xyz\nabcabc\n",
        "abcd\nabc\n",
        "aa\naaaaa\n",
        "aba\nabababa\n",
        "a\nbanana\n",
        "abc\nabc\n",
        "abc\nababcabc\n",
    ]
    while len(tests) < 15:
        len2 = rng.randint(15, 255)
        s2 = "".join(rng.choice("abcde") for _ in range(len2))
        mode = rng.choice(["sub", "rand", "overlap", "none"])
        if mode == "sub":
            l1 = rng.randint(1, min(8, len2))
            start = rng.randint(0, len2 - l1)
            s1 = s2[start:start + l1]
        elif mode == "overlap":
            l1 = rng.randint(2, 6)
            s1 = ("a" * l1)
            s2 = "".join(rng.choice("aaab") for _ in range(len2))
        elif mode == "none":
            s1 = "zz"
            s2 = "".join(rng.choice("abcde") for _ in range(len2))
        else:
            s1 = "".join(rng.choice("abcde") for _ in range(rng.randint(1, 8)))
        tests.append(s1 + "\n" + s2 + "\n")
    return tests[:15]


def gen_xaughep():
    rng = random.Random(1009)
    tests = [
        "abcabcabc\n",
        "a\n",
        "aa\n",
        "aaaa\n",
        "abcabc\n",
        "abababa\n",
        "aaaaa\n",
        "a 1a 1a 1\n",
        "xyz123xyz123xyz123xyz123\n",
        "a" * 17 + "\n",
    ]
    while len(tests) < 15:
        mode = rng.choice(["period", "random", "allsame"])
        if mode == "period":
            d = rng.randint(1, 15)
            unit = "".join(rng.choice("abcXYZ019 ") for _ in range(d)).strip() or "a"
            k = rng.randint(2, 12)
            s = unit * k
            s = s[:255]
            if len(s) % len(unit) != 0:
                s = unit * (len(s) // len(unit))
        elif mode == "allsame":
            ch = rng.choice("aZ0")
            s = ch * rng.randint(2, 120)
        else:
            s = "".join(rng.choice("abcde") for _ in range(rng.randint(2, 200)))
        tests.append(s + "\n")
    return tests[:15]


def gen_npms():
    rng = random.Random(1010)
    tests = ["110101100\n", "0\n", "1\n", "1111\n", "10000\n",
             "1" + "0" * 199 + "\n", "1" * 200 + "\n", "11111111\n",
             "0001101\n"]
    while len(tests) < 15:
        ln = rng.choice([4, 8, 13, 24, 50, 99, 150, 200])
        s = "".join(rng.choice("01") for _ in range(ln))
        if ln > 1 and rng.random() < 0.8:
            s = "1" + s[1:]
        tests.append(s + "\n")
    return tests[:15]


GENERATORS_A = {
    0: gen_demtu,
    1: gen_tinhtong,
    2: gen_tltp,
    3: gen_chuanhoa,
    4: gen_tachhdt,
    5: gen_npbp,
    6: gen_msnp,
    7: gen_demxau,
    8: gen_xaughep,
    9: gen_npms,
}

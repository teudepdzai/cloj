#!/usr/bin/env python3
# -*- coding: utf-8 -*-
PROBLEMS = [
    {
        "slug": "prefix_sum",
        "title": "Tổng tiền tố",
        "desc": (
            "Cho mảng `A` gồm `n` số nguyên và `q` truy vấn có dạng `(l, r)`, "
            "tính tổng `A_l + A_{l+1} + ... + A_r`."
        ),
        "inp": (
            "- Dòng đầu gồm 2 số nguyên dương `n, q`.\n"
            "- Dòng thứ hai gồm `n` số nguyên `A_i`.\n"
            "- Mỗi dòng trong `q` dòng tiếp theo gồm 2 số nguyên `l, r` thể hiện một truy vấn."
        ),
        "out": "`q` dòng, mỗi dòng một số nguyên là kết quả cho các truy vấn.",
        "constraints": (
            "- `1 ≤ n, q ≤ 10^5`.\n"
            "- `|A_i| ≤ 10^9`.\n"
            "- `1 ≤ l ≤ r ≤ n`."
        ),
        "samples": [("5 3\n1 3 -2 3 4\n2 3\n1 4\n3 5", "1\n5\n5")],
        "time_limit": 1,
    },
    {
        "slug": "max_subarray",
        "title": "Mảng con có tổng lớn nhất",
        "desc": (
            "Cho mảng `A` gồm `n` số nguyên. Tìm mảng con có tổng lớn nhất.\n\n"
            "Một mảng con là một chuỗi các phần tử liên tục trong một mảng. Ví dụ, cho một "
            "mảng `B = [1, 2, 3, 4, 5]`, mảng `C = [2, 3, 4]` là một mảng con của `B`."
        ),
        "inp": (
            "- Dòng đầu gồm số nguyên dương `n`.\n"
            "- Dòng thứ hai gồm `n` số nguyên `A_i`."
        ),
        "out": "In ra một số nguyên là tổng lớn nhất của một mảng con.",
        "constraints": (
            "- `1 ≤ n ≤ 10^5`.\n"
            "- `|A_i| ≤ 10^9`."
        ),
        "samples": [("5\n1 3 -2 3 -5", "5")],
        "time_limit": 1,
    },
    {
        "slug": "balanced_substring",
        "title": "Xâu con cân bằng",
        "desc": (
            "Cho một xâu nhị phân `S`. Đếm số lượng xâu con có số lượng số `0` bằng số lượng số `1`.\n\n"
            "Một xâu con là một dãy liên tiếp các kí tự trong một xâu cho trước. Ví dụ ta có xâu "
            "`marisa` thì `ris` là một xâu con của `marisa`, nhưng `rsa` thì không phải."
        ),
        "inp": "Một dòng gồm xâu `S`.",
        "out": "In ra số lượng xâu con thỏa mãn.",
        "constraints": "- `1 ≤ |S| ≤ 10^5`.",
        "samples": [("10010", "4")],
        "time_limit": 1,
    },
    {
        "slug": "divisible_subarray",
        "title": "Mảng con chia hết cho d",
        "desc": (
            "Cho mảng `A` gồm `n` số nguyên. Đếm số lượng mảng con có tổng chia hết cho `d`.\n\n"
            "Một mảng con là một chuỗi các phần tử liên tục trong một mảng. Ví dụ, cho một "
            "mảng `B = [1, 2, 3, 4, 5]`, mảng `C = [2, 3, 4]` là một mảng con của `B`."
        ),
        "inp": (
            "- Dòng đầu gồm 2 số nguyên `n, d`.\n"
            "- Dòng thứ hai gồm `n` số nguyên `A_i`."
        ),
        "out": "Số lượng mảng con có tổng chia hết cho `d`.",
        "constraints": (
            "- `1 ≤ n, d ≤ 10^5`.\n"
            "- `|A_i| ≤ 10^9`."
        ),
        "samples": [("5 4\n1 3 -2 3 -5", "4")],
        "time_limit": 1,
    },
    {
        "slug": "exact_sum",
        "title": "Tổng dãy con",
        "desc": (
            "Cho mảng `A` độ dài `n` gồm các số nguyên. Đếm số lượng dãy con liên tiếp có tổng bằng `x`."
        ),
        "inp": (
            "- Dòng đầu tiên gồm hai số nguyên `n, x`.\n"
            "- Dòng thứ hai gồm `n` số nguyên `A_i`."
        ),
        "out": "In ra số lượng dãy con thỏa mãn.",
        "constraints": (
            "- `1 ≤ n ≤ 10^5`.\n"
            "- `-10^9 ≤ A_i, x ≤ 10^9`."
        ),
        "samples": [("4 5\n1 4 -5 5", "3")],
        "time_limit": 1,
    },
    {
        "slug": "array_game",
        "title": "Trò chơi trên mảng",
        "desc": (
            "Bạn đang chơi một trò chơi với mảng `A` chỉ gồm các phần tử giá trị `-1, 0, 1`.\n\n"
            "Bạn được chọn một số nguyên từ `1` đến `n` và sẽ nhận được số điểm là giá trị lớn hơn "
            "trong 2 biểu thức sau:\n\n"
            "`(A_1 + A_2 + ... + A_i) × (-1) + (A_{i+1} + ... + A_n)`\n\n"
            "hoặc\n\n"
            "`(A_1 + A_2 + ... + A_i) + (A_{i+1} + ... + A_n) × (-1)`"
        ),
        "inp": (
            "- Dòng đầu gồm số nguyên `n`.\n"
            "- Dòng thứ hai gồm `n` số nguyên `A_i`."
        ),
        "out": "Số điểm lớn nhất có thể.",
        "constraints": (
            "- `1 ≤ n ≤ 10^5`.\n"
            "- `A_i ∈ {-1, 0, 1}`."
        ),
        "samples": [("4\n1 1 1 -1", "4")],
        "time_limit": 1,
    },
]

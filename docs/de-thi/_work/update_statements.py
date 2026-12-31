#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cap nhat de bai 1193-1196: file I/O + mo ta subtask, bo hoan toan phan goi y."""
import pymysql

DB = dict(host="localhost", user="oj_app", password="12345", database="onlinejudge",
          charset="utf8mb4")

UPDATES = {
    1193: {
        "input": (
            "Tệp văn bản **TONG.INP** gồm một dòng duy nhất chứa số nguyên dương `N` "
            "(`N` có tối đa 100 chữ số).\n\n"
            "**Ràng buộc và chấm điểm:**\n\n"
            "- Subtask 1 (50% số điểm): 25 test, `N ≤ 2·10^9`.\n"
            "- Subtask 2 (50% số điểm): 25 test còn lại, `N` có tối đa 100 chữ số."
        ),
        "output": "Ghi ra tệp văn bản **TONG.OUT** một dòng duy nhất chứa tổng các chữ số lẻ của `N`.",
        "hint": "",
    },
    1194: {
        "input": (
            "Tệp văn bản **TICH.INP** gồm một dòng chứa ba số nguyên dương `a`, `b`, `c` "
            "(`1 ≤ a ≤ b ≤ 10^4`, `1 ≤ c ≤ 10^9`).\n\n"
            "**Ràng buộc và chấm điểm:**\n\n"
            "- Subtask 1 (30% số điểm): 20 test, `1 ≤ c ≤ 10`.\n"
            "- Subtask 2 (30% số điểm): 11 test, `10 < c ≤ 10^3`.\n"
            "- Subtask 3 (40% số điểm): 19 test, `10^3 < c ≤ 10^9` (toàn bộ ràng buộc còn lại)."
        ),
        "output": "Ghi ra tệp văn bản **TICH.OUT** số dư tìm được (một số nguyên trong khoảng `0` đến `c - 1`).",
        "hint": "",
    },
    1195: {
        "input": (
            "Tệp văn bản **BUS.INP**:\n\n"
            "- Dòng thứ nhất chứa hai số nguyên `n` và `h` (`3 ≤ n ≤ 1000`, `0 ≤ h ≤ 100`).\n"
            "- Từ dòng thứ 2 đến dòng thứ `n-1`, mỗi dòng thứ `i` (`2 ≤ i ≤ n-1`) chứa hai số nguyên "
            "`a_i`, `b_i` là số khách xuống xe và số khách lên xe tại bến thứ `i` (`0 ≤ a_i, b_i ≤ 100`).\n\n"
            "Dữ liệu đảm bảo tại mọi thời điểm số khách trên xe không âm.\n\n"
            "**Ràng buộc và chấm điểm:**\n\n"
            "- Subtask 1 (30% số điểm): 12 test, `3 ≤ n ≤ 100`.\n"
            "- Subtask 2 (30% số điểm): 15 test, `100 < n ≤ 500`.\n"
            "- Subtask 3 (40% số điểm): 23 test, `500 < n ≤ 1000` (toàn bộ ràng buộc còn lại)."
        ),
        "output": "Ghi ra tệp văn bản **BUS.OUT** số lượng khách lớn nhất trên xe tại một thời điểm nào đó trong quá trình xe buýt đi từ bến đầu đến bến cuối.",
        "hint": "",
    },
    1196: {
        "input": (
            "Tệp văn bản **ROBOT.INP**:\n\n"
            "- Dòng đầu chứa hai số nguyên dương `n` và `d` (`n ≤ 10^3`, `d ≤ 10^9`).\n"
            "- Dòng tiếp theo chứa `n` số nguyên dương `v_i` (`1 ≤ i ≤ n`), mỗi số không vượt quá `1000`.\n\n"
            "**Ràng buộc và chấm điểm:**\n\n"
            "- Subtask 1 (30% số điểm): 9 test, `1 ≤ n ≤ 100`.\n"
            "- Subtask 2 (30% số điểm): 20 test, `100 < n ≤ 500`.\n"
            "- Subtask 3 (40% số điểm): 21 test, `500 < n ≤ 1000` (toàn bộ ràng buộc còn lại)."
        ),
        "output": "Ghi ra tệp văn bản **ROBOT.OUT** một số nguyên là số lần vượt nhau của tất cả các robot.",
        "hint": "",
    },
}

conn = pymysql.connect(**DB)
try:
    with conn.cursor() as cur:
        for pid, fields in UPDATES.items():
            cur.execute(
                "UPDATE problem SET input=%s, output=%s, hint=%s WHERE id=%s",
                (fields["input"], fields["output"], fields["hint"], pid),
            )
            print("updated", pid, "rows", cur.rowcount)
        conn.commit()
        cur.execute("SELECT id,title,input,output,hint FROM problem WHERE id BETWEEN 1193 AND 1196 ORDER BY id")
        for r in cur.fetchall():
            print("=" * 60)
            print(r[0], r[1])
            print("INPUT :", r[2])
            print("OUTPUT:", r[3])
            print("HINT  :", repr(r[4]))
finally:
    conn.close()

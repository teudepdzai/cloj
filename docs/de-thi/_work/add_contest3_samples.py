#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Add sample input/output for contest 3 problems 1038, 1039, 1040."""
import pymysql

DB = dict(host="localhost", user="oj_app", password="12345",
          database="onlinejudge", charset="utf8mb4",
          cursorclass=pymysql.cursors.DictCursor)

SAMPLES = {
    1038: (
        "5\n2 3 5 4 6\n1 3 2 5 4",
        "Yes",
    ),
    1039: (
        "4\n6 5 6 7",
        "2 3",
    ),
    1040: (
        "5\n-2 0 1 2 3",
        "1",
    ),
}


def php_serialize_samples(values):
    parts = []
    for i, value in enumerate(values):
        b = value.encode("utf-8")
        parts.append(f'i:{i};s:{len(b)}:"{value}";')
    return f'a:{len(values)}:{{{"".join(parts)}}}'


def main():
    conn = pymysql.connect(**DB)
    conn.autocommit(True)
    cur = conn.cursor()
    cur.execute("SELECT id, title, sample_input, sample_output FROM problem WHERE id IN (1038,1039,1040) ORDER BY id")
    before = {r["id"]: r for r in cur.fetchall()}
    print("before:")
    for pid, r in before.items():
        print(pid, r["title"], r["sample_input"], r["sample_output"])

    for pid, (inp, out) in SAMPLES.items():
        si = php_serialize_samples([inp, "", ""])
        so = php_serialize_samples([out, "", ""])
        cur.execute("UPDATE problem SET sample_input=%s, sample_output=%s WHERE id=%s", (si, so, pid))
        print("updated", pid, "->", si, "|", so)

    cur.execute("SELECT id, title, sample_input, sample_output FROM problem WHERE id IN (1038,1039,1040) ORDER BY id")
    after = {r["id"]: r for r in cur.fetchall()}
    print("after:")
    for pid, r in after.items():
        print(pid, r["title"], r["sample_input"], r["sample_output"])
    conn.close()


if __name__ == "__main__":
    main()

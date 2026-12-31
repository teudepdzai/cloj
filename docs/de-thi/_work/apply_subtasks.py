#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chia test 1193-1196 thanh subtask: sap xep lai file test + tao file config."""
import json
import os
import pymysql

BASE = "/home/judge/onlinejudge/judge/data"


def read_test(pid, idx, ext):
    with open(os.path.join(BASE, str(pid), f"{idx}.{ext}"), encoding="utf-8") as f:
        return f.read()


def parse_1193(idx):
    s = read_test(1193, idx, "in").strip()
    return int(s)


def parse_1194(idx):
    a, b, c = map(int, read_test(1194, idx, "in").split())
    return a, b, c


def parse_1195(idx):
    lines = read_test(1195, idx, "in").strip().splitlines()
    n, h = map(int, lines[0].split())
    return n


def parse_1196(idx):
    lines = read_test(1196, idx, "in").strip().splitlines()
    n, d = map(int, lines[0].split())
    return n


PLANS = {
    1193: {
        "groups": [
            ("Subtask 1 (50%): N <= 2*10^9", 50,
             lambda i: parse_1193(i) <= 2 * 10**9),
            ("Subtask 2 (50%): N toi da 100 chu so", 50,
             lambda i: parse_1193(i) > 2 * 10**9),
        ],
        "expected": [25, 25],
        "reorder": False,
    },
    1194: {
        "groups": [
            ("Subtask 1 (30%): c <= 10", 30,
             lambda i: parse_1194(i)[2] <= 10),
            ("Subtask 2 (30%): 10 < c <= 10^3", 30,
             lambda i: 10 < parse_1194(i)[2] <= 10**3),
            ("Subtask 3 (40%): 10^3 < c <= 10^9", 40,
             lambda i: 10**3 < parse_1194(i)[2] <= 10**9),
        ],
        "expected": [20, 11, 19],
        "reorder": True,
    },
    1195: {
        "groups": [
            ("Subtask 1 (30%): n <= 100", 30,
             lambda i: parse_1195(i) <= 100),
            ("Subtask 2 (30%): 100 < n <= 500", 30,
             lambda i: 100 < parse_1195(i) <= 500),
            ("Subtask 3 (40%): 500 < n <= 1000", 40,
             lambda i: 500 < parse_1195(i) <= 1000),
        ],
        "expected": [12, 15, 23],
        "reorder": True,
    },
    1196: {
        "groups": [
            ("Subtask 1 (30%): n <= 100", 30,
             lambda i: parse_1196(i) <= 100),
            ("Subtask 2 (30%): 100 < n <= 500", 30,
             lambda i: 100 < parse_1196(i) <= 500),
            ("Subtask 3 (40%): 500 < n <= 1000", 40,
             lambda i: 500 < parse_1196(i) <= 1000),
        ],
        "expected": [9, 20, 21],
        "reorder": True,
    },
}


def backup_db():
    conn = pymysql.connect(host="localhost", user="oj_app", password="12345",
                           database="onlinejudge", charset="utf8mb4",
                           cursorclass=pymysql.cursors.DictCursor)
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM problem WHERE id BETWEEN 1193 AND 1196 ORDER BY id")
            rows = cur.fetchall()
    finally:
        conn.close()
    path = "/root/bikip_problems_1193_1196_before_subtasks.json"
    with open(path, "w", encoding="utf-8") as f:
        json.dump(rows, f, ensure_ascii=False, indent=2, default=str)
    print("backed up DB rows to", path)


def main():
    backup_db()
    for pid, plan in PLANS.items():
        groups = plan["groups"]
        group_indices = []
        for name, score, pred in groups:
            ids = [i for i in range(50) if pred(i)]
            group_indices.append(ids)
        counts = [len(x) for x in group_indices]
        if counts != plan["expected"]:
            raise SystemExit(f"pid {pid} group counts mismatch: {counts} != {plan['expected']}")
        all_ids = [i for g in group_indices for i in g]
        if sorted(all_ids) != list(range(50)):
            raise SystemExit(f"pid {pid} not partition of 0..49: {sorted(all_ids)}")
        print(f"pid {pid}: groups {counts} OK")

        if plan["reorder"]:
            new_order = all_ids
            data = {}
            for i in range(50):
                for ext in ("in", "out"):
                    data[(i, ext)] = read_test(pid, i, ext)
            d = os.path.join(BASE, str(pid))
            # Move old files to temporary names first.
            for i in range(50):
                for ext in ("in", "out"):
                    old = os.path.join(d, f"{i}.{ext}")
                    tmp = os.path.join(d, f".reorder_tmp_{i}.{ext}")
                    if os.path.exists(tmp):
                        os.remove(tmp)
                    os.rename(old, tmp)
            for new_i, old_i in enumerate(new_order):
                for ext in ("in", "out"):
                    tmp = os.path.join(d, f".reorder_tmp_{old_i}.{ext}")
                    new = os.path.join(d, f"{new_i}.{ext}")
                    os.rename(tmp, new)
            # Verify contents.
            for new_i, old_i in enumerate(new_order):
                for ext in ("in", "out"):
                    if read_test(pid, new_i, ext) != data[(old_i, ext)]:
                        raise SystemExit(f"verify failed pid {pid} new {new_i} old {old_i} {ext}")
            print(f"pid {pid}: reordered 50 tests -> {new_order}")

        # Write config
        lines = []
        start = 0
        for (name, score, _pred), cnt in zip(groups, plan["expected"]):
            end = start + cnt - 1
            lines.append(f"[{start}-{end}] {score}")
            start = end + 1
        cfg_path = os.path.join(BASE, str(pid), "config")
        with open(cfg_path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
        os.chmod(cfg_path, 0o644)
        print(f"pid {pid}: config -> {lines}")

    # Final sanity: verify new range boundaries satisfy intended predicates.
    print("== final verify ==")
    for pid, plan in PLANS.items():
        pos = 0
        for (name, score, pred), cnt in zip(plan["groups"], plan["expected"]):
            ids = list(range(pos, pos + cnt))
            if not all(pred(i) for i in ids):
                raise SystemExit(f"final verify failed pid {pid} group {name} ids {ids}")
            if any(pred(i) for i in range(50) if i not in ids):
                # only check disjointness within own group conditions; acceptable if earlier groups not matching due disjoint preds
                pass
            pos += cnt
        print(f"pid {pid}: final range predicates OK ({plan['expected']})")


if __name__ == "__main__":
    main()

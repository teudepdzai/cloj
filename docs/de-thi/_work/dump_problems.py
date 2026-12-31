#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dump contest 10 + 4 problems (1193-1196) to JSON de dung cho PDF."""
import json
import pymysql

DB = dict(host="localhost", user="oj_app", password="12345", database="onlinejudge",
          charset="utf8mb4")

conn = pymysql.connect(**DB)
try:
    with conn.cursor(pymysql.cursors.DictCursor) as cur:
        cur.execute("SELECT * FROM contest WHERE id=10")
        contest = cur.fetchone()
        cur.execute("""
            SELECT p.*, cp.num
            FROM contest_problem cp JOIN problem p ON p.id = cp.problem_id
            WHERE cp.contest_id=10 ORDER BY cp.num
        """)
        problems = cur.fetchall()
        for p in problems:
            for field in ("description", "input", "output", "sample_input", "sample_output", "hint"):
                val = p.get(field)
                if isinstance(val, str):
                    p[field] = val.replace("\r\n", "\n")
    out = {"contest": contest, "problems": problems}
finally:
    conn.close()

with open("/home/judge/onlinejudge/docs/de-thi/_work/problems.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2, default=str)

print("contest:", contest["id"], contest["title"], "status", contest["status"], "type", contest["type"])
for p in problems:
    print("=" * 80)
    print("NUM", p["num"], "ID", p["id"], "TITLE", p["title"])
    print("SOURCE:", p["source"], "| TAGS:", p["tags"], "| TL:", p["time_limit"], "| ML:", p["memory_limit"])
    print("-- description --")
    print(p["description"])
    print("-- input --")
    print(p["input"])
    print("-- output --")
    print(p["output"])
    print("-- hint --")
    print(p["hint"])
    print("-- sample_input --")
    print(repr(p["sample_input"]))
    print("-- sample_output --")
    print(repr(p["sample_output"]))

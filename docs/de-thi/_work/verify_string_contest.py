#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import pymysql

BASE = "/home/judge/onlinejudge/judge/data"
conn = pymysql.connect(host="localhost", user="oj_app", password="12345",
                       database="onlinejudge", charset="utf8mb4")
cur = conn.cursor()
ok = True

def check(cond, msg):
    global ok
    print(("OK   " if cond else "FAIL ") + msg)
    if not cond:
        ok = False

for pid in range(1197, 1217):
    d = os.path.join(BASE, str(pid))
    ins = [f for f in os.listdir(d) if f.endswith(".in")] if os.path.isdir(d) else []
    outs = [f for f in os.listdir(d) if f.endswith(".out")] if os.path.isdir(d) else []
    conf = open(os.path.join(d, "fileio.conf")).read().strip().replace("\n", " ") if os.path.isfile(os.path.join(d, "fileio.conf")) else "MISSING"
    check(len(ins) == 15 and len(outs) == 15, f"{pid}: {len(ins)} in, {len(outs)} out, {conf}")

cur.execute("SELECT COUNT(*) FROM problem WHERE id BETWEEN 1193 AND 1196 AND status=0")
check(cur.fetchone()[0] == 4, "exam problems 1193-1196 still hidden/intact")
cur.execute("SELECT COUNT(*) FROM contest_problem WHERE contest_id=10")
check(cur.fetchone()[0] == 4, "contest 10 still has 4 problems")
cur.execute("SELECT COUNT(*) FROM solution WHERE id BETWEEN 59 AND 64")
check(cur.fetchone()[0] == 6, "user submissions 59-64 intact")
cur.execute("SELECT COUNT(*) FROM solution WHERE id > 133")
check(cur.fetchone()[0] == 0, "no test solutions remain")
cur.execute("SELECT COUNT(*) FROM solution_info si LEFT JOIN solution s ON s.id=si.solution_id WHERE s.id IS NULL")
check(cur.fetchone()[0] == 0, "no orphan solution_info")
cur.execute("SELECT COUNT(*) FROM problem WHERE id BETWEEN 1197 AND 1216 AND (submit<>0 OR accepted<>0 OR solved<>0)")
check(cur.fetchone()[0] == 0, "all new problem counters clean")
cur.execute("SELECT id,title,spj,status,source,tags,time_limit,memory_limit FROM problem WHERE id IN (1197,1216) ORDER BY id")
for r in cur.fetchall():
    print("  problem:", r)
cur.execute("SELECT id,title,type,status FROM contest WHERE id=11")
print("  contest:", cur.fetchone())
cur.execute("SELECT COUNT(*) FROM contest_problem WHERE contest_id=11")
check(cur.fetchone()[0] == 20, "contest 11 has 20 problems")
print("RESULT:", "PASS" if ok else "FAIL")
conn.close()

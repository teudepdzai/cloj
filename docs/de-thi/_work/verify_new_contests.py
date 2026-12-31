#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import pymysql

BASE = "/home/judge/onlinejudge/judge/data"
conn = pymysql.connect(host="localhost", user="oj_app", password="12345",
                       database="onlinejudge", charset="utf8mb4")
cur = conn.cursor()

for first, last, contest_id, name in [(1217, 1222, 12, "prefix"), (1223, 1233, 13, "mang2c")]:
    print("==", name, "contest", contest_id)
    cur.execute("SELECT id,title,type,status,group_id,created_by,start_time,end_time FROM contest WHERE id=%s", (contest_id,))
    print("contest:", cur.fetchone())
    cur.execute("SELECT problem_id,num FROM contest_problem WHERE contest_id=%s ORDER BY num", (contest_id,))
    cps = cur.fetchall()
    print("contest_problem:", cps)
    cur.execute("SELECT user_id FROM contest_user WHERE contest_id=%s ORDER BY user_id", (contest_id,))
    print("contest_user:", [r[0] for r in cur.fetchall()])
    for pid in range(first, last + 1):
        d = os.path.join(BASE, str(pid))
        ins = sorted(f for f in os.listdir(d) if f.endswith(".in"))
        outs = sorted(f for f in os.listdir(d) if f.endswith(".out"))
        extras = sorted(f for f in os.listdir(d) if not (f.endswith(".in") or f.endswith(".out")))
        cur.execute("SELECT title,spj,status,memory_limit,time_limit,source,tags,hint,sample_input,sample_output FROM problem WHERE id=%s", (pid,))
        r = cur.fetchone()
        si, so = r[8], r[9]
        ok_ser = si.startswith("a:") and so.startswith("a:")
        print(pid, r[0], "tests", len(ins), len(outs), "extras", extras, "spj", r[1], "st", r[2],
              "mem", r[3], "tl", r[4], "src", r[5], "tags", r[6], "hint", repr(r[7]), "sample_ser", ok_ser)

cur.execute("SELECT id,title,type,status FROM contest WHERE id IN (10,11) ORDER BY id")
print("old contests:", cur.fetchall())
cur.execute("SELECT id,title,status FROM problem WHERE id BETWEEN 1193 AND 1196 ORDER BY id")
print("exam problems:", cur.fetchall())
cur.execute("SELECT COUNT(*) FROM contest_problem WHERE contest_id=10")
print("contest10 problems:", cur.fetchone()[0])
cur.execute("SELECT COUNT(*) FROM contest_problem WHERE contest_id=11")
print("contest11 problems:", cur.fetchone()[0])
cur.execute("SELECT MAX(id), COUNT(*) FROM solution")
print("solution max/count:", cur.fetchone())
cur.execute("SELECT COUNT(*) FROM solution_info si LEFT JOIN solution s ON s.id=si.solution_id WHERE s.id IS NULL")
print("orphan solution_info:", cur.fetchone()[0])
conn.close()

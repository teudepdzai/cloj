#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import glob, json, os, pymysql

conn = pymysql.connect(host="localhost", user="oj_app", password="12345",
                       database="onlinejudge", charset="utf8mb4",
                       cursorclass=pymysql.cursors.DictCursor)
try:
    with conn.cursor() as cur:
        cur.execute("SELECT id,title,status,type,start_time,end_time FROM contest ORDER BY id DESC LIMIT 10")
        print("== contests ==")
        for r in cur.fetchall():
            print(r)
        cur.execute("SELECT cp.contest_id, cp.problem_id, cp.num, p.title FROM contest_problem cp JOIN problem p ON p.id=cp.problem_id WHERE cp.contest_id=(SELECT MAX(id) FROM contest) ORDER BY cp.num")
        print("== latest contest problems ==")
        for r in cur.fetchall():
            print(r)
        cur.execute("SELECT id,problem_id,contest_id,created_by,language,result,status,score,pass_info,judge,time,memory,created_at,judgetime,LEFT(source,160) AS src_head, LENGTH(source) AS srclen FROM solution ORDER BY id DESC LIMIT 25")
        print("== latest solutions ==")
        for r in cur.fetchall():
            print("-" * 70)
            for k, v in r.items():
                print(f"{k}: {v!r}")
        print("== solutions with result >= 4 and latest ==")
        cur.execute("SELECT id,problem_id,contest_id,created_by,language,result,score,pass_info,judge,created_at,judgetime,source FROM solution ORDER BY id DESC LIMIT 8")
        rows = cur.fetchall()
        for r in rows:
            print("=" * 70)
            print({k: r[k] for k in ("id","problem_id","contest_id","created_by","language","result","score","pass_info","judge","created_at","judgetime","source") if k != "source"})
            cur.execute("SELECT run_info FROM solution_info WHERE solution_id=%s", (r["id"],))
            si = cur.fetchone()
            if si and si["run_info"]:
                txt = si["run_info"]
                print("run_info head:", txt[:500])
                if "not allowed" in txt or "error" in txt.lower():
                    print("run_info contains error; full len", len(txt))
            else:
                print("no solution_info")
            if r["id"] == rows[0]["id"]:
                print("SOURCE:\n", r["source"][:3000])
finally:
    conn.close()

print("== judge logs tail ==")
logpath = "/home/judge/onlinejudge/judge/log/client.log"
if os.path.exists(logpath):
    lines = open(logpath, errors="ignore").read().splitlines()
    for ln in lines[-160:]:
        print(ln)
else:
    print("no client.log")

print("== okcalls files ==")
for p in glob.glob("/home/judge/onlinejudge/judge/src/okcalls*"):
    print(p)

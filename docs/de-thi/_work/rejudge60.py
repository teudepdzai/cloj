#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cham lai submission 60 (Python bi loi do code) de hien traceback that."""
import json
import time
import pymysql

conn = pymysql.connect(host="localhost", user="oj_app", password="12345",
                       database="onlinejudge", charset="utf8mb4",
                       cursorclass=pymysql.cursors.DictCursor, autocommit=True)
with conn.cursor() as cur:
    cur.execute("SELECT id,problem_id,result,score,pass_info,created_by FROM solution WHERE id=60")
    print("before:", cur.fetchone())
    cur.execute("SELECT id,solved,submit,accepted FROM problem WHERE id=1195")
    print("problem before:", cur.fetchone())
    cur.execute("UPDATE solution SET result=0, time=0, memory=0, score=0, pass_info='0/0' WHERE id=60")
    conn.commit()

deadline = time.time() + 60
row = None
while time.time() < deadline:
    time.sleep(1)
    with conn.cursor() as cur:
        cur.execute("SELECT id,problem_id,result,score,pass_info,time,memory FROM solution WHERE id=60")
        row = cur.fetchone()
    if row and row["result"] > 3:
        break

print("after:", row)
with conn.cursor() as cur:
    cur.execute("SELECT run_info FROM solution_info WHERE solution_id=60")
    ri = cur.fetchone()
    if ri:
        d = json.loads(ri["run_info"])
        logs = []
        for st in d.get("subtasks", []):
            for c in st.get("cases", []):
                logs.append(c.get("checker_log", ""))
        print("checker_logs distinct:", sorted(set(logs)))
    cur.execute("SELECT id,solved,submit,accepted FROM problem WHERE id=1195")
    print("problem after:", cur.fetchone())
    cur.execute("SELECT COUNT(*) AS n FROM solution_info si LEFT JOIN solution s ON s.id=si.solution_id WHERE s.id IS NULL")
    print("orphans:", cur.fetchone()["n"])
conn.close()

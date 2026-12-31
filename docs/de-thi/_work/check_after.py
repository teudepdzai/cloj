#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import pymysql
conn = pymysql.connect(host="localhost", user="oj_app", password="12345",
                       database="onlinejudge", charset="utf8mb4",
                       cursorclass=pymysql.cursors.DictCursor, autocommit=True)
with conn.cursor() as cur:
    cur.execute("SELECT id,problem_id,language,result,score,pass_info,created_at,judgetime,created_by FROM solution ORDER BY id DESC LIMIT 12")
    print("== solutions ==")
    for r in cur.fetchall():
        print(r)
    cur.execute("SELECT id,solved,submit,accepted FROM problem WHERE id BETWEEN 1193 AND 1196 ORDER BY id")
    print("== problem counters ==")
    for r in cur.fetchall():
        print(r)
    cur.execute("SELECT si.solution_id, LENGTH(si.run_info) len FROM solution_info si LEFT JOIN solution s ON s.id=si.solution_id WHERE s.id IS NULL ORDER BY si.solution_id")
    print("== orphan solution_info ==")
    rows = cur.fetchall()
    print(rows)
    print("orphan count", len(rows))
conn.close()

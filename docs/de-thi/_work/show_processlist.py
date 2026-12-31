#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import pymysql
conn = pymysql.connect(host="localhost", user="oj_app", password="12345",
                       database="onlinejudge", charset="utf8mb4", autocommit=True)
with conn.cursor() as cur:
    cur.execute("SHOW FULL PROCESSLIST")
    for r in cur.fetchall():
        print(r)
    cur.execute("SELECT COUNT(*), IFNULL(MAX(id),0) FROM solution")
    print("solution max:", cur.fetchone())
    cur.execute("SELECT si.solution_id, LENGTH(si.run_info) FROM solution_info si LEFT JOIN solution s ON s.id=si.solution_id WHERE s.id IS NULL ORDER BY si.solution_id")
    print("orphans:", cur.fetchall())
conn.close()

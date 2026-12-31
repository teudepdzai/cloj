#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import pymysql
conn = pymysql.connect(host="localhost", user="oj_app", password="12345",
                       database="onlinejudge", charset="utf8mb4", autocommit=True)
with conn.cursor() as cur:
    cur.execute("SELECT si.solution_id FROM solution_info si LEFT JOIN solution s ON s.id=si.solution_id WHERE s.id IS NULL ORDER BY si.solution_id")
    ids = [r[0] for r in cur.fetchall()]
    print("orphan ids:", ids)
    for sid in ids:
        cur.execute("DELETE FROM solution_info WHERE solution_id=%s", (sid,))
    cur.execute("SELECT COUNT(*) FROM solution_info si LEFT JOIN solution s ON s.id=si.solution_id WHERE s.id IS NULL")
    print("orphans remaining:", cur.fetchone()[0])
    cur.execute("SELECT id,solved,submit,accepted FROM problem WHERE id BETWEEN 1193 AND 1196 ORDER BY id")
    print("counters:", cur.fetchall())
    cur.execute("SELECT COUNT(*), IFNULL(MAX(id),0) FROM solution")
    print("solutions:", cur.fetchone())
conn.close()

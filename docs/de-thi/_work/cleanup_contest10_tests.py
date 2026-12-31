#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import pymysql
conn = pymysql.connect(host="localhost", user="oj_app", password="12345",
                       database="onlinejudge", charset="utf8mb4", autocommit=True)
try:
    with conn.cursor() as cur:
        cur.execute("SELECT id,problem_id,contest_id,created_by,language,result,score,pass_info,LEFT(source,60) FROM solution WHERE problem_id BETWEEN 1193 AND 1196 OR contest_id=10 ORDER BY id")
        rows = cur.fetchall()
        print("rows before:", len(rows))
        for r in rows:
            print(r)
        ids = [r[0] for r in rows]
        if ids:
            fmt = ",".join(["%s"] * len(ids))
            cur.execute(f"DELETE FROM solution_info WHERE solution_id IN ({fmt})", ids)
            cur.execute(f"DELETE FROM solution WHERE id IN ({fmt})", ids)
        for pid in (1193, 1194, 1195, 1196):
            cur.execute("UPDATE problem SET submit=0, accepted=0, solved=0 WHERE id=%s", (pid,))
        cur.execute("SELECT COUNT(*) FROM solution WHERE problem_id BETWEEN 1193 AND 1196 OR contest_id=10")
        print("rows after:", cur.fetchone()[0])
        cur.execute("SELECT COUNT(*) FROM solution_info si LEFT JOIN solution s ON s.id=si.solution_id WHERE s.id IS NULL")
        print("orphan solution_info:", cur.fetchone()[0])
        cur.execute("SELECT id,title,submit,accepted,solved FROM problem WHERE id BETWEEN 1193 AND 1196 ORDER BY id")
        print("problem counters:", cur.fetchall())
        cur.execute("SELECT COUNT(*) FROM contest_user WHERE contest_id=10")
        print("contest_user contest10:", cur.fetchone()[0])
finally:
    conn.close()

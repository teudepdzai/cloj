#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dọn các bài nộp thử bị sót (id > 254), khôi phục bộ đếm và AUTO_INCREMENT."""
import pymysql

conn = pymysql.connect(host="localhost", user="oj_app", password="12345",
                       database="onlinejudge", charset="utf8mb4",
                       autocommit=False)
try:
    cur = conn.cursor()
    cur.execute("DELETE FROM solution_info WHERE solution_id > 254")
    cur.execute("DELETE FROM solution WHERE id > 254")
    cur.execute("DELETE si FROM solution_info si LEFT JOIN solution s ON s.id = si.solution_id WHERE s.id IS NULL")
    # Baselines trước khi kiểm thử: 1234 có 4 bài nộp, 2 AC của user 2; các bài khác 0.
    cur.execute("UPDATE problem SET submit=4, accepted=2, solved=0 WHERE id=1234")
    cur.execute("UPDATE problem SET submit=0, accepted=0, solved=0 WHERE id BETWEEN 1235 AND 1271")
    cur.execute("ALTER TABLE solution AUTO_INCREMENT = 255")
    conn.commit()
    cur.execute("SELECT COUNT(*), MIN(id), MAX(id) FROM solution")
    print("solutions:", cur.fetchone())
    cur.execute("SELECT COUNT(*) FROM solution_info")
    print("solution_info:", cur.fetchone())
    cur.execute("SELECT id, problem_id, created_by, result, score FROM solution WHERE id > 240 ORDER BY id")
    for row in cur.fetchall():
        print("row:", row)
    cur.execute("SELECT id, submit, accepted, solved FROM problem WHERE id BETWEEN 1234 AND 1271 AND (submit<>0 OR accepted<>0 OR solved<>0)")
    print("nonzero problem counters:", cur.fetchall())
    cur.execute("SHOW TABLE STATUS LIKE 'solution'")
    print("auto_increment:", cur.fetchone()[10])
finally:
    conn.close()

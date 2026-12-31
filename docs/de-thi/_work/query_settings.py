#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import pymysql
conn = pymysql.connect(host="localhost", user="oj_app", password="12345",
                       database="onlinejudge", charset="utf8mb4")
try:
    with conn.cursor() as cur:
        cur.execute("SHOW TABLES")
        print([r[0] for r in cur.fetchall()])
        try:
            cur.execute("SELECT * FROM setting")
            for r in cur.fetchall():
                print(r)
        except Exception as e:
            print("setting err", e)
finally:
    conn.close()

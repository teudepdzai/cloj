#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os, glob, pymysql
conn = pymysql.connect(host="localhost", user="oj_app", password="12345",
                       database="onlinejudge", charset="utf8mb4",
                       cursorclass=pymysql.cursors.DictCursor)
try:
    with conn.cursor() as cur:
        cur.execute("SELECT COUNT(*) c FROM problem")
        print("problems total:", cur.fetchone()["c"])
        cur.execute("SELECT source, COUNT(*) c FROM problem GROUP BY source ORDER BY c DESC")
        for r in cur.fetchall():
            print("source:", r["source"], r["c"])
        cur.execute("SELECT id,contest_id,COUNT(*) c FROM contest_problem GROUP BY id,contest_id ORDER BY contest_id")
        print("contest_problem counts:")
        for r in cur.fetchall():
            print(r)
        cur.execute("SELECT id,title,source,LEFT(description,90) d,LEFT(input,160) i,LEFT(output,100) o,LENGTH(hint) hl FROM problem WHERE id IN (1003,1023,1035,1058,1063,1064,1100,1171,1192) ORDER BY id")
        for r in cur.fetchall():
            print("=" * 50)
            for k, v in r.items():
                print(k, ":", v)
finally:
    conn.close()
print("config files under judge/data:")
for path in glob.glob("/home/judge/onlinejudge/judge/data/*/config"):
    print(" ", path)
print("dirs with non-in/out/fileio.conf files:")
for d in sorted(glob.glob("/home/judge/onlinejudge/judge/data/*")):
    if not os.path.isdir(d):
        continue
    others = [x for x in os.listdir(d) if not (x.endswith(".in") or x.endswith(".out"))]
    if others:
        print(" ", os.path.basename(d), others)

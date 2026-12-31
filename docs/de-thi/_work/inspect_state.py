#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import glob
import os
import subprocess
import pymysql

print("== processes ==")
for pid in sorted(os.listdir("/proc")):
    if not pid.isdigit():
        continue
    try:
        cmd = open(f"/proc/{pid}/cmdline", "rb").read().replace(b"\x00", b" ").decode("utf-8", "replace").strip()
    except Exception:
        continue
    if "dispatcher" in cmd or "judge/judge" in cmd or "php-fpm" in cmd:
        print(pid, cmd)

print("== systemd/service files mentioning dispatcher ==")
for pattern in ["/etc/systemd/system/*", "/etc/init.d/*", "/home/judge/onlinejudge/scripts/*", "/home/judge/onlinejudge/*.sh"]:
    for f in glob.glob(pattern):
        if os.path.isfile(f):
            try:
                txt = open(f, errors="ignore").read()
            except Exception:
                continue
            if "dispatcher" in txt:
                print("FILE:", f)
                for ln in txt.splitlines():
                    if "dispatcher" in ln or "ExecStart" in ln:
                        print("   ", ln[:220])

print("== judge config.ini ==")
cfg = "/home/judge/onlinejudge/judge/config.ini"
if os.path.exists(cfg):
    print(open(cfg, errors="ignore").read())

print("== DB hints ==")
conn = pymysql.connect(host="localhost", user="oj_app", password="12345",
                       database="onlinejudge", charset="utf8mb4",
                       cursorclass=pymysql.cursors.DictCursor)
try:
    with conn.cursor() as cur:
        cur.execute("SELECT id,title,source,LENGTH(hint) AS hlen, LEFT(hint,120) AS h FROM problem WHERE hint IS NOT NULL AND LENGTH(hint)>0 ORDER BY id")
        rows = cur.fetchall()
        print("nonempty hints:", len(rows))
        for r in rows[:30]:
            print(r)
        cur.execute("SELECT id,title,status,input,output,hint FROM problem WHERE id BETWEEN 1193 AND 1196 ORDER BY id")
        for r in cur.fetchall():
            print("=" * 60)
            for k, v in r.items():
                print(k, ":", v)
finally:
    conn.close()

print("== test data dirs ==")
for pid in (1193, 1194, 1195, 1196):
    d = f"/home/judge/onlinejudge/judge/data/{pid}"
    print(pid, "in:", len(glob.glob(d + "/*.in")), "out:", len(glob.glob(d + "/*.out")),
          "other:", sorted(x for x in os.listdir(d) if not x.endswith(".in") and not x.endswith(".out")))
    for name in ("0.in", "0.out", "1.in", "1.out"):
        p = os.path.join(d, name)
        if os.path.exists(p):
            print(" ", name, repr(open(p).read()[:160]))

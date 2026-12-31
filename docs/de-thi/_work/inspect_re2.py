#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, os, pymysql
conn = pymysql.connect(host="localhost", user="oj_app", password="12345",
                       database="onlinejudge", charset="utf8mb4",
                       cursorclass=pymysql.cursors.DictCursor)
try:
    with conn.cursor() as cur:
        for sid in (60, 61, 58):
            cur.execute("SELECT * FROM solution WHERE id=%s", (sid,))
            r = cur.fetchone()
            print("=" * 70)
            if not r:
                print("solution", sid, "missing")
                continue
            for k, v in r.items():
                if k == "source":
                    print("source repr:", repr(v))
                    print("source:\n", v)
                else:
                    print(k, ":", v)
            cur.execute("SELECT run_info FROM solution_info WHERE solution_id=%s", (sid,))
            si = cur.fetchone()
            if si:
                try:
                    d = json.loads(si["run_info"])
                    print("run_info:", json.dumps(d, ensure_ascii=False, indent=2)[:6000])
                except Exception as e:
                    print("run_info raw:", si["run_info"][:2000], e)
finally:
    conn.close()

print("== processes ==")
for pid in sorted(os.listdir("/proc")):
    if not pid.isdigit():
        continue
    try:
        cmd = open(f"/proc/{pid}/cmdline", "rb").read().replace(b"\x00", b" ").decode("utf-8", "replace").strip()
    except Exception:
        continue
    if any(x in cmd for x in ("dispatcher", "judge/judge", "python", "Main")):
        print(pid, cmd[:300])
print("== judge run dirs ==")
for root, dirs, files in os.walk("/home/judge/onlinejudge/judge/run"):
    if root.count("/") <= 6:
        print(root, files[:30])
    if root.count("/") > 6:
        dirs[:] = []

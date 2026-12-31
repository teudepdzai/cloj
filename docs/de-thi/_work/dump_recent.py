#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json
import pymysql

conn = pymysql.connect(host="localhost", user="oj_app", password="12345",
                       database="onlinejudge", charset="utf8mb4",
                       cursorclass=pymysql.cursors.DictCursor)
try:
    with conn.cursor() as cur:
        cur.execute("SHOW TABLES")
        print("TABLES:", [list(r.values())[0] for r in cur.fetchall()])
        for t in ("language", "solution_language", "oj_language"):
            try:
                cur.execute("SELECT * FROM %s ORDER BY 1" % t)
                print("==", t, "==")
                for r in cur.fetchall():
                    print(r)
            except Exception as e:
                pass
        for sid in (62, 61, 60, 59, 58, 57, 25, 23):
            cur.execute("SELECT * FROM solution WHERE id=%s", (sid,))
            r = cur.fetchone()
            print("=" * 70)
            if not r:
                print("solution", sid, "missing")
                continue
            for k, v in r.items():
                if k == "source":
                    print("source repr:", repr(v))
                    print(v)
                else:
                    print(k, ":", v)
            cur.execute("SELECT run_info FROM solution_info WHERE solution_id=%s", (sid,))
            si = cur.fetchone()
            if si and si["run_info"]:
                try:
                    d = json.loads(si["run_info"])
                    print("RUN INFO SUMMARY:")
                    for st in d.get("subtasks", []):
                        cases = st.get("cases", [])
                        print("  subtask", {k: st.get(k) for k in ("name", "score", "passed", "total", "verdict")}, "cases", len(cases))
                        for c in cases[:2]:
                            print("    verdict", c.get("verdict"), "exit", c.get("exit_code"), "time", c.get("time"),
                                  "log", repr(c.get("checker_log"))[:400])
                            print("    input", repr(c.get("input"))[:200], "output", repr(c.get("output"))[:200], "user_output", repr(c.get("user_output"))[:200])
                    if "cases" in d:
                        for c in d.get("cases", [])[:2]:
                            print("  case verdict", c.get("verdict"), "log", repr(c.get("checker_log"))[:400])
                except Exception as e:
                    print("run_info parse error", e, repr(si["run_info"][:1000]))
            else:
                print("no run_info")
finally:
    conn.close()

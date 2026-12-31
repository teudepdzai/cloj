#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os, time, json, pymysql
conn = pymysql.connect(host="localhost", user="oj_app", password="12345",
                       database="onlinejudge", charset="utf8mb4",
                       cursorclass=pymysql.cursors.DictCursor, autocommit=True)
print("get_autocommit:", conn.get_autocommit())
p = "/home/judge/onlinejudge/judge/log/client.log"
st = os.stat(p)
print("client.log mtime:", time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(st.st_mtime)),
      "size", st.st_size, "now", time.strftime("%Y-%m-%d %H:%M:%S"))
with conn.cursor() as cur:
    cur.execute("SELECT si.solution_id, si.run_info FROM solution_info si LEFT JOIN solution s ON s.id=si.solution_id WHERE s.id IS NULL ORDER BY si.solution_id")
    for row in cur.fetchall():
        sid = row["solution_id"]
        d = json.loads(row["run_info"])
        print("=" * 60)
        print("orphan solution_info", sid, "subtasks", len(d.get("subtasks", [])))
        total_cases = 0
        for st in d.get("subtasks", []):
            cases = st.get("cases", [])
            total_cases += len(cases)
            c = cases[0] if cases else {}
            print(" subtask score", st.get("score"), "cases", len(cases),
                  "verdicts", [x.get("verdict") for x in cases[:4]])
            for x in cases[:1]:
                print("   first case verdict", x.get("verdict"), "exit", x.get("exit_code"),
                      "time", x.get("time"), "log", repr(x.get("checker_log"))[:500])
        print(" total cases", total_cases)
conn.close()

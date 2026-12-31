#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kiem tra sua loi Python Runtime Error / exit code khong 0 tren judge moi."""
import json
import time
import pymysql

DB = dict(host="localhost", user="oj_app", password="12345", database="onlinejudge",
          charset="utf8mb4", autocommit=True)

PY_AC = """import sys
sys.stdin = open('BUS.INP', 'r')
sys.stdout = open('BUS.OUT', 'w')
n, h = map(int, input().split())
s = h
x = h
for i in range(n - 2):
    a, b = map(int, input().split())
    s = s - a + b
    x = max(x, s)
print(x)
"""

PY_AC_EXIT = PY_AC + "exit(0)\n"

PY_WRONG_STDIN = """import sys
sys.stdin = open('BUS.INP', 'r')
sys.stdin = open('BUS.OUT', 'w')
n, h = map(int, input().split())
s = h
x = h
for i in range(n - 2):
    a, b = map(int, input().split())
    s = s - a + b
    x = max(x, s)
print(x)
"""

PY_RAISE = """import sys
sys.stdin = open('BUS.INP', 'r')
sys.stdout = open('BUS.OUT', 'w')
raise ValueError('boom')
"""

CPP_NONZERO = """#include <bits/stdc++.h>
using namespace std;
int main(){ return 1; }
"""

CPP_NOFILE = """#include <bits/stdc++.h>
using namespace std;
int main(){ long long a,b; cin>>a>>b; cout<<a+b<<"\\n"; return 0; }
"""

# pid, src, lang, label, expected_result, expected_score, expected_pass, substring in checker_log
TESTS = [
    (1195, PY_AC, 3, "python-ac", 4, 100, "50/50", None),
    (1195, PY_AC_EXIT, 3, "python-exit-builtin", 4, 100, "50/50", None),
    (1195, PY_WRONG_STDIN, 3, "python-stdin-write-only", 10, 0, "0/50", "UnsupportedOperation: not readable"),
    (1195, PY_RAISE, 3, "python-uncaught-exception", 10, 0, "0/50", "ValueError: boom"),
    (1195, CPP_NONZERO, 1, "cpp-exit-1", 10, 0, "0/50", None),
    (1195, CPP_NOFILE, 1, "cpp-nofile-wa", 6, 0, "0/50", None),
]


def main():
    conn = pymysql.connect(**DB)
    with conn.cursor() as cur:
        cur.execute("SELECT COUNT(*), IFNULL(MAX(id),0) FROM solution")
        print("solution baseline:", cur.fetchone())
        cur.execute("SELECT id,solved,submit,accepted FROM problem WHERE id=1195")
        baseline = cur.fetchone()
        print("problem 1195 baseline:", baseline)

    inserted = []
    conn.autocommit(True)
    with conn.cursor() as cur:
        for pid, src, lang, label, exp_res, exp_score, exp_pass, exp_sub in TESTS:
            cur.execute(
                "INSERT INTO solution (problem_id,time,memory,created_at,source,result,language,contest_id,status,code_length,created_by) "
                "VALUES (%s,0,0,NOW(),%s,0,%s,10,0,%s,1)",
                (pid, src, lang, len(src)))
            sid = cur.lastrowid
            inserted.append((sid, label, exp_res, exp_score, exp_pass, exp_sub))
            print("inserted", sid, label)
        conn.commit()

    pending = {sid: (label, exp_res, exp_score, exp_pass, exp_sub)
               for sid, label, exp_res, exp_score, exp_pass, exp_sub in inserted}
    results = {}
    deadline = time.time() + 120
    while pending and time.time() < deadline:
        time.sleep(1)
        with conn.cursor() as cur:
            for sid in list(pending):
                cur.execute("SELECT result,score,pass_info FROM solution WHERE id=%s", (sid,))
                r = cur.fetchone()
                if r and r[0] > 3:
                    results[sid] = r
                    print("  done", sid, r)
                    pending.pop(sid)
        conn.commit()

    ok = True

    def check(cond, msg):
        nonlocal ok
        print(("  OK   " if cond else "  FAIL ") + msg)
        if not cond:
            ok = False

    for sid, label, exp_res, exp_score, exp_pass, exp_sub in inserted:
        print("-" * 60)
        print(f"solution {sid} [{label}]")
        r = results.get(sid)
        check(r is not None, "judged before timeout")
        if not r:
            continue
        result, score, pass_info = int(r[0]), int(r[1]), r[2]
        print(f"  result={result} score={score} pass_info={pass_info}")
        check(result == exp_res, f"result {result} == {exp_res}")
        check(score == exp_score, f"score {score} == {exp_score}")
        check(pass_info == exp_pass, f"pass_info {pass_info!r} == {exp_pass!r}")
        with conn.cursor() as cur:
            cur.execute("SELECT run_info FROM solution_info WHERE solution_id=%s", (sid,))
            row = cur.fetchone()
        check(row is not None and bool(row[0]), "solution_info exists")
        if row and row[0]:
            data = json.loads(row[0])
            logs = []
            for st in data.get("subtasks", []):
                for c in st.get("cases", []):
                    logs.append(c.get("checker_log", ""))
                    if c.get("verdict") != 4:
                        print("  first failed case:", {k: c.get(k) for k in ("verdict", "exit_code", "time", "memory")},
                              "checker_log=", repr(c.get("checker_log", ""))[:400])
                        break
                else:
                    continue
                break
            joined = "\n".join(logs)
            check("not allowed system call" not in joined, "no 'not allowed system call' in checker_log")
            if exp_sub is not None:
                check(exp_sub in joined, f"checker_log contains {exp_sub!r}")
            if label.startswith("python-ac") or label == "python-exit-builtin":
                counts = [len(st.get("cases", [])) for st in data.get("subtasks", [])]
                check(counts == [12, 15, 23], f"subtask case counts {counts} == [12, 15, 23]")
                check(all(c.get("verdict") == 4 for st in data["subtasks"] for c in st["cases"]),
                      "all 50 cases AC")

    # Cleanup only injected rows and restore problem counters
    with conn.cursor() as cur:
        ids = [sid for sid, *_ in inserted]
        fmt = ",".join(["%s"] * len(ids))
        cur.execute(f"DELETE FROM solution_info WHERE solution_id IN ({fmt})", ids)
        cur.execute(f"DELETE FROM solution WHERE id IN ({fmt})", ids)
        cur.execute("UPDATE problem SET solved=%s, submit=%s, accepted=%s WHERE id=1195", baseline[1:])
        cur.execute("SELECT COUNT(*) FROM solution WHERE id IN (%s)" % fmt, ids)
        print("leftover test solutions:", cur.fetchone()[0])
        cur.execute("SELECT id,result,score,pass_info,created_by FROM solution WHERE problem_id BETWEEN 1193 AND 1196 ORDER BY id")
        print("remaining solutions 1193-1196:", cur.fetchall())
        cur.execute("SELECT id,solved,submit,accepted FROM problem WHERE id=1195")
        print("problem 1195 counters after:", cur.fetchone())
        cur.execute("SELECT COUNT(*) FROM solution_info si LEFT JOIN solution s ON s.id=si.solution_id WHERE s.id IS NULL")
        print("orphan solution_info:", cur.fetchone()[0])
        conn.commit()
    conn.close()
    print("RESULT:", "PASS" if ok else "FAIL")
    raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()

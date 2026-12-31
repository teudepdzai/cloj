#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Test judge TLE vs RE classification after ptrace event-stop fix.
Creates temporary submissions on problem 1234 and removes them afterwards.
Never touches existing user submissions.
"""
import json
import os
import sys
import time
import pymysql

WORK = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, WORK)
from thcs2017_meta import PROBLEMS

DB = dict(host="localhost", user="oj_app", password="12345",
          database="onlinejudge", charset="utf8mb4",
          cursorclass=pymysql.cursors.DictCursor)
TEST_PID = 1234
TEST_CONTEST = 14

META = PROBLEMS[0]
SOLVER_CODE = open(os.path.join(WORK, "thcs2017_solvers.py"), encoding="utf-8").read()
WRAPPER = f'''
def _judge_main():
    with open({META["infile"]!r}, encoding="utf-8") as f:
        data = f.read()
    ans = solve_{META["slug"]}(data)
    with open({META["outfile"]!r}, "w", encoding="utf-8") as f:
        f.write(ans)

_judge_main()
'''
SOURCE_AC = SOLVER_CODE + WRAPPER
SOURCE_TLE = "x = 0\nwhile True:\n    x += 1\n"
SOURCE_RE = "raise ValueError('boom')\n"


def insert_solution(cur, source):
    cur.execute(
        "INSERT INTO solution (problem_id,time,memory,created_at,source,result,language,contest_id,status,hidden,code_length,score,pass_info,created_by) "
        "VALUES (%s,0,0,NOW(),%s,0,3,%s,1,0,%s,0,'0/15',1)",
        (TEST_PID, source, TEST_CONTEST, len(source)))
    return cur.lastrowid


def wait_done(cur, sid, timeout=180):
    deadline = time.monotonic() + timeout
    started = time.monotonic()
    while time.monotonic() < deadline:
        cur.execute("SELECT id,result,time,memory,score,pass_info,judgetime FROM solution WHERE id=%s", (sid,))
        row = cur.fetchone()
        if row and row["result"] >= 4 and row["judgetime"] is not None:
            return row
        time.sleep(1)
    return row


def main():
    conn = pymysql.connect(**DB)
    conn.autocommit(True)
    cur = conn.cursor()
    cur.execute("SELECT solved, submit, accepted FROM problem WHERE id=%s", (TEST_PID,))
    baseline = cur.fetchone()
    cur.execute("SELECT COALESCE(MAX(id),0) AS m FROM solution")
    max_before = cur.fetchone()["m"]
    cur.execute("SELECT id,result FROM solution WHERE id IN (219,220,221) ORDER BY id")
    user_before = cur.fetchall()
    print("baseline problem", baseline, "max solution", max_before, "user submissions", user_before)
    failures = []
    created = []

    def check(cond, msg):
        print(("  OK   " if cond else "  FAIL ") + msg)
        if not cond:
            failures.append(msg)

    try:
        cases = [
            ("AC", SOURCE_AC, 4),
            ("RE", SOURCE_RE, 10),
            ("TLE", SOURCE_TLE, 7),
        ]
        for name, source, expected in cases:
            sid = insert_solution(cur, source)
            created.append(sid)
            row = wait_done(cur, sid)
            print(f"  [{name}] sid={sid} row={row}")
            check(row is not None and row["result"] == expected,
                  f"{name} verdict = {expected} (got {row['result'] if row else None})")
            cur.execute("SELECT run_info FROM solution_info WHERE solution_id=%s", (sid,))
            info = cur.fetchone()
            if info and info["run_info"]:
                data = json.loads(info["run_info"])
                verdicts = [c.get("verdict") for st in data.get("subtasks", []) for c in st.get("cases", [])]
                bad_logs = [c.get("checker_log") for st in data.get("subtasks", []) for c in st.get("cases", [])
                            if "not allowed system call" in (c.get("checker_log") or "")]
                print(f"  [{name}] case verdicts={verdicts} bad_logs={bad_logs[:2]}")
                check(all(v == expected for v in verdicts), f"{name} all case verdicts = {expected} ({verdicts})")
                check(not bad_logs, f"{name} has no 'not allowed system call' log")
                if expected == 7:
                    times = [c.get("time", 0) for st in data.get("subtasks", []) for c in st.get("cases", [])]
                    print(f"  [{name}] case times={times}")
                    check(all(t >= 3000 for t in times), f"{name} times reflect CPU limit (~4s) ({times})")
            else:
                check(False, f"{name} solution_info present")
    finally:
        for sid in created:
            try:
                cur.execute("DELETE FROM solution_info WHERE solution_id=%s", (sid,))
                cur.execute("DELETE FROM solution WHERE id=%s", (sid,))
            except Exception as e:
                print("cleanup error for", sid, e)
        cur.execute("UPDATE problem SET solved=%s, submit=%s, accepted=%s WHERE id=%s",
                    (baseline["solved"], baseline["submit"], baseline["accepted"], TEST_PID))
        cur.execute("SELECT COUNT(*) AS n FROM solution_info si LEFT JOIN solution s ON s.id=si.solution_id WHERE s.id IS NULL")
        orphans = cur.fetchone()["n"]
        cur.execute("SELECT solved, submit, accepted FROM problem WHERE id=%s", (TEST_PID,))
        final = cur.fetchone()
        cur.execute("SELECT id,result FROM solution WHERE id IN (219,220,221) ORDER BY id")
        user_after = cur.fetchall()
        cur.execute("SELECT COALESCE(MAX(id),0) AS m FROM solution")
        max_after = cur.fetchone()["m"]
        print("final problem", final, "orphans", orphans, "max solution", max_after, "user submissions", user_after)
        check(orphans == 0, "no orphan solution_info")
        check(final == baseline, "problem counters restored")
        check(user_after == user_before, "existing user submissions 219-221 untouched")
        conn.close()
    if failures:
        print("FAILURES:", failures)
        sys.exit(1)
    print("ALL JUDGE CLASSIFICATION TESTS PASSED")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Test 11 bai contest mang 2 chieu bang submission Python that su qua judge."""
import json
import os
import sys
import time
import pymysql

WORK = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, WORK)
from mang2c_meta import PROBLEMS

FIRST_ID = 1223
CONTEST_ID = 13
DB = dict(host="localhost", user="oj_app", password="12345",
          database="onlinejudge", charset="utf8mb4",
          cursorclass=pymysql.cursors.DictCursor)

SOLVER_CODE = open(os.path.join(WORK, "mang2c_solvers.py"), encoding="utf-8").read()

WRONG_LATGACH = r'''
def main():
    with open("LATGACH.INP", encoding="utf-8") as f:
        data = f.read()
    with open("LATGACH.OUT", "w", encoding="utf-8") as f:
        f.write("0 0 0 0\n")

main()
'''


def make_source(meta):
    if meta.get("infile"):
        wrapper = f'''
def _judge_main():
    with open({meta["infile"]!r}, encoding="utf-8") as f:
        data = f.read()
    ans = solve_{meta["slug"]}(data)
    with open({meta["outfile"]!r}, "w", encoding="utf-8") as f:
        f.write(ans)

_judge_main()
'''
    else:
        wrapper = f'''
def _judge_main():
    import sys
    data = sys.stdin.read()
    ans = solve_{meta["slug"]}(data)
    sys.stdout.write(ans)

_judge_main()
'''
    return SOLVER_CODE + wrapper


def main():
    metas = PROBLEMS
    assert len(metas) == 11
    conn = pymysql.connect(**DB)
    cur = conn.cursor()
    cur.execute("SELECT id, solved, submit, accepted FROM problem WHERE id BETWEEN %s AND %s ORDER BY id",
                (FIRST_ID, FIRST_ID + 10))
    baseline = {r["id"]: (r["solved"], r["submit"], r["accepted"]) for r in cur.fetchall()}
    cur.execute("SELECT COALESCE(MAX(id),0) AS m FROM solution")
    max_before = cur.fetchone()["m"]
    print("baseline max solution:", max_before)

    tests = []
    for i, meta in enumerate(metas):
        pid = FIRST_ID + i
        tests.append((pid, make_source(meta), f"{meta['slug']}", 4, 100, "15/15"))
    tests.append((1230, WRONG_LATGACH, "lat_gach-wrong", -1, -1, None))

    inserted = []
    conn.autocommit(True)
    try:
        for pid, src, label, exp_res, exp_score, exp_pass in tests:
            cur.execute(
                "INSERT INTO solution (problem_id,time,memory,created_at,source,result,language,contest_id,status,code_length,created_by) "
                "VALUES (%s,0,0,NOW(),%s,0,3,%s,0,%s,1)",
                (pid, src, CONTEST_ID, len(src)))
            sid = cur.lastrowid
            inserted.append((sid, pid, label, exp_res, exp_score, exp_pass))
            print("inserted", sid, pid, label)
        conn.commit()

        pending = {sid: (pid, label, exp_res, exp_score, exp_pass)
                   for sid, pid, label, exp_res, exp_score, exp_pass in inserted}
        results = {}
        deadline = time.time() + 900
        while pending and time.time() < deadline:
            time.sleep(1)
            cur.execute("SELECT id,result,score,pass_info FROM solution WHERE id IN (%s)" %
                        ",".join(str(s) for s in pending))
            for r in cur.fetchall():
                if r["result"] > 3:
                    results[r["id"]] = r
                    pending.pop(r["id"], None)
                    print("  done", r["id"], r["result"], r["score"], r["pass_info"])
        ok = True

        def check(cond, msg):
            nonlocal ok
            print(("  OK  " if cond else "  FAIL") + " " + msg)
            if not cond:
                ok = False

        for sid, pid, label, exp_res, exp_score, exp_pass in inserted:
            r = results.get(sid)
            check(r is not None, f"solution {sid} pid={pid} {label} judged")
            if not r:
                continue
            result, score, pass_info = int(r["result"]), int(r["score"]), r["pass_info"]
            print(f"  -> {label}: result={result} score={score} pass_info={pass_info}")
            if exp_res == 4:
                check(result == 4, f"result {result} == 4")
                check(score == 100, f"score {score} == 100")
                check(pass_info == "15/15", f"pass_info {pass_info} == 15/15")
                cur.execute("SELECT run_info FROM solution_info WHERE solution_id=%s", (sid,))
                row = cur.fetchone()
                check(row is not None and bool(row["run_info"]), "solution_info exists")
                if row and row["run_info"]:
                    data = json.loads(row["run_info"])
                    subs = data.get("subtasks", [])
                    total_cases = sum(len(st.get("cases", [])) for st in subs)
                    all_ac = all(c.get("verdict") == 4 for st in subs for c in st.get("cases", []))
                    check(total_cases == 15 and all_ac, f"all {total_cases} cases AC")
            else:
                check(result != 4 and score < 100, "wrong lat_gach rejected (<100)")
            cur.execute("SELECT result FROM solution WHERE id=%s", (sid,))
            if cur.fetchone()["result"] > 3:
                cur.execute("SELECT COUNT(*) AS n FROM solution_info WHERE solution_id=%s", (sid,))
                check(cur.fetchone()["n"] >= 1, "solution_info row written")
        print("RESULT:", "PASS" if ok else "FAIL")
        return 0 if ok else 1
    finally:
        ids = [sid for sid, *_ in inserted]
        if ids:
            cur.execute("DELETE FROM solution WHERE id IN (%s)" % ",".join(map(str, ids)))
            cur.execute("DELETE FROM solution_info WHERE solution_id IN (%s)" % ",".join(map(str, ids)))
        for pid in range(FIRST_ID, FIRST_ID + 11):
            cur.execute("SELECT COUNT(*) AS s, SUM(result=4) AS a FROM solution WHERE problem_id=%s", (pid,))
            r = cur.fetchone()
            submit = int(r["s"] or 0)
            accepted = int(r["a"] or 0) if r["a"] is not None else 0
            solved0 = baseline[pid][0]
            cur.execute("UPDATE problem SET submit=%s, accepted=%s, solved=%s WHERE id=%s",
                        (submit, accepted, solved0, pid))
        cur.execute("DELETE si FROM solution_info si LEFT JOIN solution s ON s.id=si.solution_id WHERE s.id IS NULL")
        cur.execute("SELECT IFNULL(MAX(id),0) AS m FROM solution WHERE id > %s", (max_before,))
        print("after cleanup max id above baseline:", cur.fetchone()["m"])
        cur.execute("SELECT id,solved,submit,accepted FROM problem WHERE id BETWEEN %s AND %s ORDER BY id",
                    (FIRST_ID, FIRST_ID + 10))
        print("counters:", [(r["id"], r["solved"], r["submit"], r["accepted"]) for r in cur.fetchall()])
        cur.execute("SELECT COUNT(*) AS n FROM solution_info si LEFT JOIN solution s ON s.id=si.solution_id WHERE s.id IS NULL")
        print("orphans:", cur.fetchone()["n"])
        conn.close()


if __name__ == "__main__":
    sys.exit(main())

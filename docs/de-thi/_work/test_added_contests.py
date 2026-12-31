#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kiểm tra 6 bài bổ sung (1272..1277) qua judge thật, rồi dọn sạch."""
import json
import os
import sys
import time
import pymysql

WORK = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, WORK)
from hsg_meta import PROBLEMS

FIRST = 1272  # PROBLEMS[34..39]
DB = dict(host="localhost", user="oj_app", password="12345",
          database="onlinejudge", charset="utf8mb4",
          cursorclass=pymysql.cursors.DictCursor)
PY_CODE = open(os.path.join(WORK, "hsg_solvers.py"), encoding="utf-8").read()
CPP_DIR = os.path.join(WORK, "cpp_ref")
CPP_OVERRIDES = {1272: "hsg_delrow.cpp", 1276: "hsg_trochoi_2425.cpp", 1277: "hsg_muahang_2425.cpp"}
EXPECTED_SUBSCORES = {
    1272: [40, 30, 30],
    1273: [30, 30, 40],
    1274: [20, 20, 40, 20],
    1275: [60, 20, 20],
    1276: [40, 40, 20],
    1277: [10, 30, 30, 30],
}


def py_source(meta):
    slug = meta["slug"]
    return PY_CODE + f'''

def _judge_main():
    with open({meta["infile"]!r}, encoding="utf-8") as f:
        data = f.read()
    ans = solve_{slug}(data)
    with open({meta["outfile"]!r}, "w", encoding="utf-8") as f:
        f.write(ans)

_judge_main()
'''


def main():
    added = PROBLEMS[34:]
    assert len(added) == 6
    specs = []
    for i, meta in enumerate(added):
        pid = FIRST + i
        if pid in CPP_OVERRIDES:
            src = open(os.path.join(CPP_DIR, CPP_OVERRIDES[pid]), encoding="utf-8").read()
            lang = 1
        else:
            src = py_source(meta)
            lang = 3
        cid = 16 if pid == 1272 else 18
        specs.append(dict(pid=pid, src=src, lang=lang, label=meta["slug"], cid=cid))

    conn = pymysql.connect(**DB)
    cur = conn.cursor()
    conn.autocommit(True)
    cur.execute("SELECT id, solved, submit, accepted FROM problem WHERE id BETWEEN 1272 AND 1277 ORDER BY id")
    baseline = {r["id"]: (r["solved"], r["submit"], r["accepted"]) for r in cur.fetchall()}
    cur.execute("SELECT COALESCE(MAX(id),0) AS m FROM solution")
    max_before = cur.fetchone()["m"]
    cur.execute("SELECT COUNT(*) AS n FROM solution_info")
    info_before = cur.fetchone()["n"]
    print("baseline max solution:", max_before, "solution_info:", info_before, "problem counters:", baseline, flush=True)

    inserted = []
    ok = True
    try:
        for sp in specs:
            cur.execute(
                "INSERT INTO solution (problem_id,time,memory,created_at,source,result,language,contest_id,status,code_length,created_by) "
                "VALUES (%s,0,0,NOW(),%s,0,%s,%s,0,%s,1)",
                (sp["pid"], sp["src"], sp["lang"], sp["cid"], len(sp["src"])))
            sp["sid"] = cur.lastrowid
            inserted.append(sp)
            print("  inserted", sp["sid"], sp["pid"], sp["label"], "lang", sp["lang"], flush=True)
        pending = {sp["sid"]: sp for sp in inserted}
        deadline = time.time() + 900
        while pending and time.time() < deadline:
            time.sleep(1)
            ids = ",".join(str(x) for x in pending)
            cur.execute("SELECT id,result,score,pass_info,time,memory FROM solution WHERE id IN (%s)" % ids)
            for r in cur.fetchall():
                if r["result"] > 3:
                    pending.pop(r["id"], None)
                    print("  done", r["id"], "res", r["result"], "score", r["score"],
                          "pass", r["pass_info"], "time", r["time"], flush=True)
        for sid, sp in pending.items():
            print("  TIMEOUT waiting", sid, sp["pid"], sp["label"], flush=True)
            ok = False

        for sp in inserted:
            sid = sp["sid"]
            cur.execute("SELECT id,result,score,pass_info,time,memory FROM solution WHERE id=%s", (sid,))
            r = cur.fetchone()
            if not r or r["result"] != 4 or r["score"] != 100 or r["pass_info"] != "15/15":
                print("  BAD", sid, sp["pid"], sp["label"], r, flush=True)
                ok = False
                continue
            data = {}
            for _ in range(30):
                cur.execute("SELECT run_info FROM solution_info WHERE solution_id=%s", (sid,))
                row = cur.fetchone()
                data = json.loads(row["run_info"]) if row and row["run_info"] else {}
                subs = data.get("subtasks", [])
                if sum(len(st.get("cases", [])) for st in subs) == 15:
                    break
                time.sleep(0.3)
            subs = data.get("subtasks", [])
            scores = [st.get("score") for st in subs]
            total_cases = sum(len(st.get("cases", [])) for st in subs)
            all_ac = all(c.get("verdict") == 4 for st in subs for c in st.get("cases", []))
            if total_cases != 15 or not all_ac or scores != EXPECTED_SUBSCORES[sp["pid"]]:
                print("  BAD run_info", sid, sp["pid"], "cases", total_cases, "all_ac", all_ac, "scores", scores, flush=True)
                ok = False
            else:
                print(f"  OK sol={sid} pid={sp['pid']} {sp['label']}: AC 100 15/15 subtasks={scores}", flush=True)
    finally:
        ids = [sp["sid"] for sp in inserted]
        if ids:
            cur.execute("DELETE FROM solution_info WHERE solution_id IN (%s)" % ",".join(map(str, ids)))
            cur.execute("DELETE FROM solution WHERE id IN (%s)" % ",".join(map(str, ids)))
        cur.execute("DELETE si FROM solution_info si LEFT JOIN solution s ON s.id=si.solution_id WHERE s.id IS NULL")
        for pid, (solved, submit, accepted) in baseline.items():
            cur.execute("UPDATE problem SET solved=%s, submit=%s, accepted=%s WHERE id=%s",
                        (solved, submit, accepted, pid))
        cur.execute("ALTER TABLE solution AUTO_INCREMENT = %s", (max_before + 1,))
        cur.execute("SELECT COUNT(*) AS n, COALESCE(MAX(id),0) AS m FROM solution")
        after = cur.fetchone()
        cur.execute("SELECT COUNT(*) AS n FROM solution_info")
        info_after = cur.fetchone()["n"]
        cur.execute("SELECT COUNT(*) AS n FROM solution_info si LEFT JOIN solution s ON s.id=si.solution_id WHERE s.id IS NULL")
        orphans = cur.fetchone()["n"]
        print("cleanup:", after, "solution_info", info_after, "orphans", orphans, flush=True)
        cur.execute("SELECT id,solved,submit,accepted FROM problem WHERE id BETWEEN 1272 AND 1277 ORDER BY id")
        restored = all(tuple(r[k] for k in ("solved", "submit", "accepted")) == baseline[r["id"]] for r in cur.fetchall())
        print("cleanup counters restored:", restored, flush=True)
        ok = ok and after["n"] == info_before == info_after and after["m"] == max_before and orphans == 0 and restored
        conn.close()
    print("ADDED JUDGE RESULT:", "PASS" if ok else "FAIL", flush=True)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

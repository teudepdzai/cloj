#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Submit reference solutions for all 38 HSG problems (1234..1271) through real judge, verify AC 100/15/15, cleanup."""
import json
import os
import sys
import time
import pymysql

WORK = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, WORK)
from hsg_meta import PROBLEMS as NEW_PROBLEMS
from thcs2017_meta import PROBLEMS as OLD_PROBLEMS

FIRST = 1238
DB = dict(host="localhost", user="oj_app", password="12345",
          database="onlinejudge", charset="utf8mb4",
          cursorclass=pymysql.cursors.DictCursor)

HSG_SOLVER_CODE = open(os.path.join(WORK, "hsg_solvers.py"), encoding="utf-8").read()
THCS_SOLVER_CODE = open(os.path.join(WORK, "thcs2017_solvers.py"), encoding="utf-8").read()
CPP_DIR = os.path.join(WORK, "cpp_ref")
CPP_OVERRIDES = {1253: "hsg2020_b4.cpp", 1260: "hsg2022_b4.cpp", 1271: "hsg2025_b5.cpp"}


def py_source(solver_code, meta):
    slug = meta["slug"]
    wrapper = f'''

def _judge_main():
    with open({meta["infile"]!r}, encoding="utf-8") as f:
        data = f.read()
    ans = solve_{slug}(data)
    with open({meta["outfile"]!r}, "w", encoding="utf-8") as f:
        f.write(ans)

_judge_main()
'''
    return solver_code + wrapper


def build_specs():
    specs = []
    # 2015-2016 new problems + 2017 reused
    for i, meta in enumerate(OLD_PROBLEMS):
        pid = 1234 + i
        specs.append(dict(pid=pid, src=py_source(THCS_SOLVER_CODE, meta), lang=3,
                          label=f"2017-{meta['slug']}", cid=15))
    contest_of = {}
    for pid in range(1238, 1246):
        contest_of[pid] = 15
    for pid in range(1246, 1262):
        contest_of[pid] = 16
    for pid in range(1262, 1267):
        contest_of[pid] = 17
    for pid in range(1267, 1272):
        contest_of[pid] = 18
    for i, meta in enumerate(NEW_PROBLEMS):
        pid = FIRST + i
        if pid in CPP_OVERRIDES:
            src = open(os.path.join(CPP_DIR, CPP_OVERRIDES[pid]), encoding="utf-8").read()
            lang = 1
        else:
            src = py_source(HSG_SOLVER_CODE, meta)
            lang = 3
        specs.append(dict(pid=pid, src=src, lang=lang, label=meta["slug"], cid=contest_of[pid]))
    return specs


def main():
    specs = build_specs()
    assert len(specs) == 38, len(specs)
    conn = pymysql.connect(**DB)
    cur = conn.cursor()
    conn.autocommit(True)
    cur.execute("SELECT id, solved, submit, accepted FROM problem WHERE id BETWEEN 1234 AND 1271 ORDER BY id")
    baseline = {r["id"]: (r["solved"], r["submit"], r["accepted"]) for r in cur.fetchall()}
    cur.execute("SELECT COALESCE(MAX(id),0) AS m FROM solution")
    max_before = cur.fetchone()["m"]
    cur.execute("SELECT COUNT(*) AS n FROM solution_info")
    info_before = cur.fetchone()["n"]
    print("baseline max solution:", max_before, "solution_info:", info_before, flush=True)

    inserted = []
    try:
        # Chia batch 10 bài/lượt để tránh chờ quá lâu và dễ theo dõi.
        for bstart in range(0, len(specs), 10):
            batch = specs[bstart:bstart + 10]
            batch_ids = []
            for sp in batch:
                cur.execute(
                    "INSERT INTO solution (problem_id,time,memory,created_at,source,result,language,contest_id,status,code_length,created_by) "
                    "VALUES (%s,0,0,NOW(),%s,0,%s,%s,0,%s,1)",
                    (sp["pid"], sp["src"], sp["lang"], sp["cid"], len(sp["src"])))
                sid = cur.lastrowid
                sp["sid"] = sid
                inserted.append(sp)
                batch_ids.append(sid)
                print("  inserted", sid, sp["pid"], sp["label"], "lang", sp["lang"], flush=True)
            pending = {sp["sid"]: sp for sp in batch}
            results = {}
            deadline = time.time() + 900
            while pending and time.time() < deadline:
                time.sleep(1)
                ids = ",".join(str(x) for x in pending)
                cur.execute("SELECT id,result,score,pass_info,time,memory FROM solution WHERE id IN (%s)" % ids)
                for r in cur.fetchall():
                    if r["result"] > 3:
                        results[r["id"]] = r
                        pending.pop(r["id"], None)
                        print("  done", r["id"], "res", r["result"], "score", r["score"],
                              "pass", r["pass_info"], "time", r["time"], flush=True)
            for sid, sp in pending.items():
                print("  TIMEOUT waiting solution", sid, sp["pid"], sp["label"], flush=True)

        ok = True
        def check(cond, msg):
            nonlocal ok
            if not cond:
                ok = False
                print("  FAIL", msg, flush=True)
        for sp in inserted:
            sid = sp["sid"]
            cur.execute("SELECT id,result,score,pass_info,time,memory FROM solution WHERE id=%s", (sid,))
            r = cur.fetchone()
            if not r or r["result"] != 4 or r["score"] != 100 or r["pass_info"] != "15/15":
                print("  BAD", sid, sp["pid"], sp["label"], r, flush=True)
                ok = False
                continue
            cur.execute("SELECT run_info FROM solution_info WHERE solution_id=%s", (sid,))
            row = cur.fetchone()
            if not row or not row["run_info"]:
                print("  NO run_info", sid, sp["pid"], flush=True)
                ok = False
                continue
            data = json.loads(row["run_info"])
            subs = data.get("subtasks", [])
            total_cases = sum(len(st.get("cases", [])) for st in subs)
            all_ac = all(c.get("verdict") == 4 for st in subs for c in st.get("cases", []))
            sub_scores = [st.get("score") for st in subs]
            if total_cases != 15 or not all_ac:
                print("  BAD run_info", sid, sp["pid"], "cases", total_cases, "all_ac", all_ac, "subs", subs, flush=True)
                ok = False
            # in đậm kết quả từng bài
            print(f"  OK  sol={sid:4d} pid={sp['pid']} {sp['label']}: AC 100 15/15 subtasks={sub_scores}", flush=True)
        print("JUDGE REFERENCE RESULT:", "PASS" if ok else "FAIL", flush=True)
        return 0 if ok else 1
    finally:
        ids = [sp["sid"] for sp in inserted]
        # Xoá solution_info trước rồi solution (FK cascade cũng an toàn), sau đó dọn orphan.
        if ids:
            cur.execute("DELETE FROM solution_info WHERE solution_id IN (%s)" % ",".join(map(str, ids)))
            cur.execute("DELETE FROM solution WHERE id IN (%s)" % ",".join(map(str, ids)))
        cur.execute("DELETE si FROM solution_info si LEFT JOIN solution s ON s.id=si.solution_id WHERE s.id IS NULL")
        for pid, (solved, submit, accepted) in baseline.items():
            cur.execute("UPDATE problem SET solved=%s, submit=%s, accepted=%s WHERE id=%s",
                        (solved, submit, accepted, pid))
        cur.execute("SELECT IFNULL(MAX(id),0) AS m FROM solution")
        max_after = cur.fetchone()["m"]
        if max_after == max_before:
            try:
                cur.execute("ALTER TABLE solution AUTO_INCREMENT = %s", (max_before + 1,))
            except Exception as e:
                print("auto_increment reset warning:", e)
        cur.execute("SELECT COUNT(*) AS n FROM solution")
        cnt = cur.fetchone()["n"]
        cur.execute("SELECT COUNT(*) AS n FROM solution_info si LEFT JOIN solution s ON s.id=si.solution_id WHERE s.id IS NULL")
        orphans = cur.fetchone()["n"]
        cur.execute("SELECT COUNT(*) AS n FROM solution WHERE id > %s", (max_before,))
        above = cur.fetchone()["n"]
        print("cleanup: max_after=", max_after, "solutions=", cnt, "orphans=", orphans, "above_baseline=", above, flush=True)
        cur.execute("SELECT id,solved,submit,accepted FROM problem WHERE id BETWEEN 1234 AND 1271 ORDER BY id")
        restored = all(tuple(r[k] for k in ("solved", "submit", "accepted")) == baseline[r["id"]] for r in cur.fetchall())
        print("cleanup counters restored:", restored, flush=True)
        conn.close()


if __name__ == "__main__":
    sys.exit(main())

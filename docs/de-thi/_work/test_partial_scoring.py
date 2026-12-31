#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kiểm tra chấm điểm từng phần: C++ long long qua nhóm 70% MAXPRO (<=1e9), tràn ở nhóm 30% (<=1e18)."""
import json
import pymysql
import time
import sys

DB = dict(host="localhost", user="oj_app", password="12345",
          database="onlinejudge", charset="utf8mb4",
          cursorclass=pymysql.cursors.DictCursor)
PID = 1254
CID = 16
CPP = r'''
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    ifstream fin("MAXPRO.INP");
    ofstream fout("MAXPRO.OUT");
    long long a, b, c, M;
    fin >> a >> b >> c >> M;
    long long best = max(a * b, max(a * c, b * c));
    fout << best % M << "\n";
    return 0;
}
'''

conn = pymysql.connect(**DB)
conn.autocommit(True)
cur = conn.cursor()
cur.execute("SELECT solved, submit, accepted FROM problem WHERE id=%s", (PID,))
base = cur.fetchone()
cur.execute("SELECT COALESCE(MAX(id),0) AS m, COUNT(*) AS n FROM solution")
before = cur.fetchone()
cur.execute("SELECT COUNT(*) AS n FROM solution_info")
info_before = cur.fetchone()["n"]
print("baseline:", base, before, "solution_info", info_before)

sid = None
ok = True
try:
    cur.execute(
        "INSERT INTO solution (problem_id,time,memory,created_at,source,result,language,contest_id,status,code_length,created_by) "
        "VALUES (%s,0,0,NOW(),%s,0,1,%s,0,%s,1)",
        (PID, CPP, CID, len(CPP)))
    sid = cur.lastrowid
    print("inserted solution", sid)
    deadline = time.time() + 180
    row = None
    while time.time() < deadline:
        time.sleep(1)
        cur.execute("SELECT id,result,score,pass_info,time,memory FROM solution WHERE id=%s", (sid,))
        row = cur.fetchone()
        if row and row["result"] > 3:
            break
    print("judge result:", row)
    data = {}
    for _ in range(20):
        cur.execute("SELECT run_info FROM solution_info WHERE solution_id=%s", (sid,))
        ri = cur.fetchone()
        data = json.loads(ri["run_info"]) if ri and ri["run_info"] else {}
        subs = data.get("subtasks", [])
        if len(subs) == 2 and subs[0].get("cases") and subs[1].get("cases"):
            break
        time.sleep(0.5)
    subs = data.get("subtasks", [])
    print("subtasks:", [(st.get("score"), len(st.get("cases", [])),
                          sum(1 for c in st.get("cases", []) if c.get("verdict") == 4)) for st in subs])
    ok = bool(row and row["result"] != 4 and row["score"] == 70
              and len(subs) == 2
              and len(subs[0].get("cases", [])) == 10
              and all(c.get("verdict") == 4 for c in subs[0].get("cases", []))
              and len(subs[1].get("cases", [])) >= 1
              and any(c.get("verdict") != 4 for c in subs[1].get("cases", [])))
    print("partial scoring:", "PASS" if ok else "FAIL")
finally:
    if sid is not None:
        cur.execute("DELETE FROM solution_info WHERE solution_id=%s", (sid,))
        cur.execute("DELETE FROM solution WHERE id=%s", (sid,))
    cur.execute("DELETE si FROM solution_info si LEFT JOIN solution s ON s.id=si.solution_id WHERE s.id IS NULL")
    cur.execute("UPDATE problem SET solved=%s, submit=%s, accepted=%s WHERE id=%s",
                (base["solved"], base["submit"], base["accepted"], PID))
    cur.execute("ALTER TABLE solution AUTO_INCREMENT = %s", (before["m"] + 1,))
    cur.execute("SELECT COUNT(*) AS n, COALESCE(MAX(id),0) AS m FROM solution")
    after = cur.fetchone()
    cur.execute("SELECT COUNT(*) AS n FROM solution_info")
    info_after = cur.fetchone()["n"]
    print("cleanup:", after, "solution_info", info_after)
    conn.close()
    ok = ok and after["n"] == before["n"] and after["m"] == before["m"] and info_after == info_before
    sys.exit(0 if ok else 1)

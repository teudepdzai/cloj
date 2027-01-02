#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""End-to-end HTTP test for admin delete / rejudge / hide submissions.
Creates one temporary contest submission on problem 1234 and removes it afterwards.
Never touches existing submissions.
"""
import os
import re
import sys
import time
import pwd
import pymysql
import requests

WORK = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, WORK)
from thcs2017_meta import PROBLEMS

BASE = "http://localhost"
DB = dict(host="localhost", user="oj_app", password="12345",
          database="onlinejudge", charset="utf8mb4",
          cursorclass=pymysql.cursors.DictCursor)
SESS_DIR = "/var/lib/php/sessions"

SOLVER_CODE = open(os.path.join(WORK, "thcs2017_solvers.py"), encoding="utf-8").read()
META = PROBLEMS[0]
WRAPPER = f'''
def _judge_main():
    with open({META["infile"]!r}, encoding="utf-8") as f:
        data = f.read()
    ans = solve_{META["slug"]}(data)
    with open({META["outfile"]!r}, "w", encoding="utf-8") as f:
        f.write(ans)

_judge_main()
'''
SOURCE = SOLVER_CODE + WRAPPER
TEST_PID = 1234
TEST_CONTEST = 14


def make_session(uid, auth_key):
    sid = f"clojtest{uid}{int(time.time())}{os.getpid()}"
    path = os.path.join(SESS_DIR, "sess_" + sid)
    content = f'__flash|a:0:{{}}__id|i:{uid};__authKey|s:32:"{auth_key}";'
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    pw = pwd.getpwnam("www-data")
    os.chown(path, pw.pw_uid, pw.pw_gid)
    os.chmod(path, 0o600)
    return sid, path


class Client:
    def __init__(self, sid):
        self.sid = sid
        self.s = requests.Session()

    def get(self, url, **kw):
        return self.s.get(url, cookies={"PHPSESSID": self.sid}, **kw)

    def post(self, url, **kw):
        return self.s.post(url, cookies={"PHPSESSID": self.sid}, **kw)

    @property
    def cookies(self):
        return self.s.cookies


def make_client(sid):
    return Client(sid)


def csrf_from(session, path):
    r = session.get(BASE + path, allow_redirects=True, timeout=30)
    m = re.search(r'<meta\s+name="csrf-token"\s+content="([^"]+)"', r.text)
    if not m:
        m = re.search(r'<meta\s+content="([^"]+)"\s+name="csrf-token"', r.text)
    token = m.group(1) if m else session.s.cookies.get("_csrf")
    assert token, f"no csrf token from {path} (status {r.status_code})"
    return token


def main():
    conn = pymysql.connect(**DB)
    conn.autocommit(True)
    cur = conn.cursor()
    cur.execute("SELECT solved, submit, accepted FROM problem WHERE id=%s", (TEST_PID,))
    baseline = cur.fetchone()
    cur.execute("SELECT COALESCE(MAX(id),0) AS m FROM solution")
    max_before = cur.fetchone()["m"]
    cur.execute("SHOW TABLE STATUS LIKE 'solution'")
    ai_row = cur.fetchone()
    solution_ai = int(ai_row["Auto_increment"]) if ai_row and ai_row.get("Auto_increment") else max_before + 1
    cur.execute("SELECT COUNT(*) AS n FROM solution_info si LEFT JOIN solution s ON s.id=si.solution_id WHERE s.id IS NULL")
    orphans_before = cur.fetchone()["n"]
    print("baseline problem", baseline, "max solution", max_before, "orphans", orphans_before)

    cur.execute("SELECT id, auth_key FROM user WHERE id IN (1,2) ORDER BY id")
    users = {r["id"]: r["auth_key"] for r in cur.fetchall()}
    sessions = {}
    test_id = None
    failures = []

    def check(cond, msg):
        print(("  OK   " if cond else "  FAIL ") + msg)
        if not cond:
            failures.append(msg)

    try:
        sessions[1] = make_session(1, users[1])
        sessions[2] = make_session(2, users[2])
        admin = make_client(sessions[1][0])
        player = make_client(sessions[2][0])
        guest = requests.Session()

        # insert one temporary submission in contest 14, already WA -> judge won't pick it up
        cur.execute(
            "INSERT INTO solution (problem_id,time,memory,created_at,source,result,language,contest_id,status,hidden,code_length,score,pass_info,created_by) "
            "VALUES (%s,10,100,NOW(),%s,6,3,%s,1,0,%s,0,'1/15',2)",
            (TEST_PID, SOURCE, TEST_CONTEST, len(SOURCE)))
        test_id = cur.lastrowid
        print("inserted temporary test solution", test_id)

        cur.execute("SELECT IFNULL(MAX(id),0) AS m FROM solution")
        check(cur.fetchone()["m"] == test_id, f"test solution id {test_id} is newest")

        # --- admin pages ---
        r = admin.get(BASE + "/admin/solution/index", timeout=30)
        check(r.status_code == 200, "admin /admin/solution/index -> 200")
        check(f"/solution/detail?id={test_id}" in r.text, "admin submissions page lists test id")
        check(("Chấm lại" in r.text) and ("Ẩn" in r.text) and ("Xóa" in r.text), "admin submissions page has Vietnamese action buttons")
        check("Quản lý bài nộp" in r.text and "Bài nộp" in r.text, "admin submissions page has Vietnamese title/nav")

        r = admin.get(BASE + f"/solution/detail?id={test_id}", timeout=30)
        check(r.status_code == 200, "admin solution detail -> 200")
        check("/admin/solution/rejudge" in r.text and "/admin/solution/delete" in r.text and "/admin/solution/hide" in r.text, "detail page has admin action links")

        r = admin.get(BASE + f"/contest/status?id={TEST_CONTEST}", timeout=30)
        check(r.status_code == 200, "admin contest status -> 200")
        check(f"/solution/detail?id={test_id}" in r.text and "/admin/solution/delete" in r.text, "admin contest status shows test submission actions")

        r = admin.get(BASE + f"/admin/contest/status?id={TEST_CONTEST}", timeout=30)
        check(r.status_code == 200, "admin module contest status -> 200")
        check(f"/solution/detail?id={test_id}" in r.text and "/admin/solution/hide" in r.text, "admin-module contest status shows test submission actions")

        # --- public pages before hide ---
        r = guest.get(BASE + f"/solution/detail?id={test_id}", timeout=30, allow_redirects=False)
        check(r.status_code in (302, 303) and "/site/login" in r.headers.get("Location", ""),
              "guest solution detail bi chuyen huong dang nhap")
        r = player.get(BASE + f"/solution/detail?id={test_id}", timeout=30)
        check(r.status_code == 200, "player solution detail before hide -> 200")
        check("/admin/solution/delete" not in r.text, "player detail page has no admin action links")
        r = player.get(BASE + f"/contest/status?id={TEST_CONTEST}", timeout=30)
        check(r.status_code == 200, "contest participant contest status -> 200")
        check(f"/solution/detail?id={test_id}" in r.text, "contest participant contest status shows visible test submission")
        r = player.get(BASE + "/solution/index", timeout=30)
        check(r.status_code == 200 and f"/solution/detail?id={test_id}" in r.text, "player global status shows visible test submission")
        r = player.get(BASE + f"/solution/verdict?id={test_id}", timeout=30)
        check(r.status_code == 200, "player verdict endpoint before hide -> 200")

        # --- authorization / CSRF / verb tests ---
        r = guest.post(BASE + f"/admin/solution/hide?id={test_id}&hidden=1", timeout=30, allow_redirects=False)
        cur.execute("SELECT hidden FROM solution WHERE id=%s", (test_id,))
        check(r.status_code in (302, 401, 403) and cur.fetchone()["hidden"] == 0, f"guest POST hide rejected ({r.status_code})")

        r = player.get(BASE + "/admin/solution/index", timeout=30, allow_redirects=False)
        check(r.status_code == 403, f"non-admin GET /admin/solution/index -> 403 (got {r.status_code})")
        player_token = csrf_from(player, "/solution/index")
        r = player.post(BASE + f"/admin/solution/hide?id={test_id}&hidden=1", data={"_csrf": player_token}, timeout=30, allow_redirects=False)
        cur.execute("SELECT hidden FROM solution WHERE id=%s", (test_id,))
        check(r.status_code == 403 and cur.fetchone()["hidden"] == 0, f"non-admin POST hide -> 403, unchanged (got {r.status_code})")

        admin_token = csrf_from(admin, "/admin/solution/index")
        r = admin.get(BASE + f"/admin/solution/delete?id={test_id}", timeout=30, allow_redirects=False)
        check(r.status_code == 405, f"GET delete rejected 405 (got {r.status_code})")
        r = admin.post(BASE + f"/admin/solution/delete?id={test_id}", data={"_csrf": "invalid"}, timeout=30, allow_redirects=False)
        cur.execute("SELECT COUNT(*) AS n FROM solution WHERE id=%s", (test_id,))
        check(r.status_code == 400 and cur.fetchone()["n"] == 1, f"bad CSRF delete rejected 400, row kept (got {r.status_code})")

        # --- hide ---
        ret = "/admin/solution/index"
        r = admin.post(
            BASE + f"/admin/solution/hide?id={test_id}&hidden=1&return={requests.utils.quote(ret, safe='')}",
            data={"_csrf": admin_token}, timeout=30, allow_redirects=False)
        check(r.status_code == 302, f"admin POST hide -> 302 (got {r.status_code})")
        cur.execute("SELECT hidden FROM solution WHERE id=%s", (test_id,))
        check(cur.fetchone()["hidden"] == 1, "DB hidden=1 after hide")

        r = guest.get(BASE + f"/solution/detail?id={test_id}", timeout=30, allow_redirects=False)
        check(r.status_code in (302, 303) and "/site/login" in r.headers.get("Location", ""),
              "guest detail of hidden -> redirect login")
        r = player.get(BASE + f"/solution/detail?id={test_id}", timeout=30)
        check(r.status_code == 404, f"player detail of hidden -> 404 (got {r.status_code})")
        r = player.get(BASE + f"/solution/verdict?id={test_id}", timeout=30)
        check(r.status_code == 404, f"player verdict of hidden -> 404 (got {r.status_code})")
        r = player.get(BASE + f"/solution/source?id={test_id}", timeout=30)
        check(r.status_code == 404, f"player source of hidden -> 404 (got {r.status_code})")
        r = player.get(BASE + f"/solution/result?id={test_id}", timeout=30)
        check(r.status_code == 404, f"player result of hidden -> 404 (got {r.status_code})")
        r = player.get(BASE + f"/contest/status?id={TEST_CONTEST}", timeout=30)
        check(f"/solution/detail?id={test_id}" not in r.text, "contest participant contest status excludes hidden submission")
        r = player.get(BASE + "/solution/index", timeout=30)
        check(f"/solution/detail?id={test_id}" not in r.text, "player global status excludes hidden submission")

        r = admin.get(BASE + f"/contest/status?id={TEST_CONTEST}", timeout=30)
        check(r.status_code == 200 and f"/solution/detail?id={test_id}" in r.text and "Đang ẩn" in r.text, "admin still sees hidden submission with label in contest status")
        r = admin.get(BASE + f"/solution/detail?id={test_id}", timeout=30)
        check(r.status_code == 200 and "/admin/solution/delete" in r.text and "Đang ẩn" in r.text, "admin detail of hidden submission still available with label")
        r = admin.get(BASE + f"/admin/solution/index?SolutionSearch[hidden]=1", timeout=30)
        check(r.status_code == 200 and f"/solution/detail?id={test_id}" in r.text, "admin can filter hidden submissions")

        # --- unhide ---
        r = admin.post(
            BASE + f"/admin/solution/hide?id={test_id}&hidden=0&return={requests.utils.quote(ret, safe='')}",
            data={"_csrf": admin_token}, timeout=30, allow_redirects=False)
        check(r.status_code == 302, f"admin POST unhide -> 302 (got {r.status_code})")
        cur.execute("SELECT hidden FROM solution WHERE id=%s", (test_id,))
        check(cur.fetchone()["hidden"] == 0, "DB hidden=0 after unhide")
        r = player.get(BASE + f"/contest/status?id={TEST_CONTEST}", timeout=30)
        check(f"/solution/detail?id={test_id}" in r.text, "contest participant contest status shows submission after unhide")
        r = player.get(BASE + "/solution/index", timeout=30)
        check(f"/solution/detail?id={test_id}" in r.text, "player global status shows submission after unhide")

        # hide again, then rejudge while hidden
        r = admin.post(
            BASE + f"/admin/solution/hide?id={test_id}&hidden=1&return={requests.utils.quote(ret, safe='')}",
            data={"_csrf": admin_token}, timeout=30, allow_redirects=False)
        check(r.status_code == 302, "admin POST hide again -> 302")

        # --- single rejudge ---
        r = admin.post(
            BASE + f"/admin/solution/rejudge?id={test_id}&return={requests.utils.quote(ret, safe='')}",
            data={"_csrf": admin_token}, timeout=30, allow_redirects=False)
        check(r.status_code == 302, f"admin POST single rejudge -> 302 (got {r.status_code})")

        deadline = time.monotonic() + 120
        row = None
        while time.monotonic() < deadline:
            cur.execute("SELECT id,result,time,memory,score,pass_info,hidden FROM solution WHERE id=%s", (test_id,))
            row = cur.fetchone()
            if row and row["result"] >= 4:
                break
            time.sleep(1)
        check(row is not None and row["result"] == 4, f"single rejudge produced AC (row={row})")
        check(row is not None and int(row["score"]) == 100 and row["pass_info"] == "15/15", "single rejudge score=100 pass_info=15/15")
        check(row is not None and row["hidden"] == 1, "hidden flag preserved across rejudge")
        info_deadline = time.monotonic() + 10
        info_count = 0
        while time.monotonic() < info_deadline:
            cur.execute("SELECT COUNT(*) AS n FROM solution_info WHERE solution_id=%s", (test_id,))
            info_count = cur.fetchone()["n"]
            if info_count >= 1:
                break
            time.sleep(0.5)
        check(info_count >= 1, "solution_info written after rejudge")
        cur.execute("SELECT accepted,submit FROM problem WHERE id=%s", (TEST_PID,))
        cnt = cur.fetchone()
        check(cnt["accepted"] == baseline["accepted"] + 1 and cnt["submit"] == baseline["submit"] + 1,
              f"problem counters updated after rejudge ({cnt}, baseline {baseline})")

        # --- bulk rejudge via existing admin Rejudge page (run_id) ---
        r = admin.get(BASE + "/admin/rejudge/index", timeout=30)
        check(r.status_code == 200, "admin rejudge page -> 200")
        bulk_token = csrf_from(admin, "/admin/rejudge/index")
        r = admin.post(
            BASE + "/admin/rejudge/index",
            data={"_csrf": bulk_token, "Rejudge[run_id]": str(test_id), "Rejudge[problem_id]": "", "Rejudge[contest_id]": ""},
            timeout=30, allow_redirects=False)
        check(r.status_code == 302, f"admin POST bulk rejudge run_id -> 302 (got {r.status_code})")
        deadline = time.monotonic() + 120
        row = None
        started = time.monotonic()
        while time.monotonic() < deadline:
            cur.execute("SELECT id,result,score,pass_info,hidden,judgetime FROM solution WHERE id=%s", (test_id,))
            row = cur.fetchone()
            print("  bulk poll", round(time.monotonic() - started, 1), row)
            if row and row["result"] >= 4:
                break
            time.sleep(1)
        check(row is not None and row["result"] == 4 and int(row["score"]) == 100 and row["pass_info"] == "15/15",
              f"bulk rejudge produced AC 100 (row={row})")
        check(row is not None and row["hidden"] == 1, "hidden flag preserved across bulk rejudge")
        info_deadline = time.monotonic() + 10
        info_count = 0
        while time.monotonic() < info_deadline:
            cur.execute("SELECT COUNT(*) AS n FROM solution_info WHERE solution_id=%s", (test_id,))
            info_count = cur.fetchone()["n"]
            if info_count >= 1:
                break
            time.sleep(0.5)
        check(info_count >= 1, "solution_info present after bulk rejudge")

        # --- delete (currently hidden) ---
        r = admin.post(
            BASE + f"/admin/solution/delete?id={test_id}&return={requests.utils.quote(ret, safe='')}",
            data={"_csrf": admin_token}, timeout=30, allow_redirects=False)
        check(r.status_code == 302, f"admin POST delete -> 302 (got {r.status_code})")
        if r.status_code == 302:
            check(r.headers.get("Location", "").endswith(ret), f"delete redirects back to return url (got {r.headers.get('Location')})")
        cur.execute("SELECT COUNT(*) AS n FROM solution WHERE id=%s", (test_id,))
        check(cur.fetchone()["n"] == 0, "solution row deleted")
        cur.execute("SELECT COUNT(*) AS n FROM solution_info WHERE solution_id=%s", (test_id,))
        check(cur.fetchone()["n"] == 0, "solution_info row deleted")
        cur.execute("SELECT solved,submit,accepted FROM problem WHERE id=%s", (TEST_PID,))
        after = cur.fetchone()
        check(after == baseline, f"problem counters restored ({after} vs {baseline})")

        # --- delete detail redirect fallback ---
        # (no extra row needed; covered by code path check)
    finally:
        if test_id is not None:
            cur.execute("DELETE FROM solution_info WHERE solution_id=%s", (test_id,))
            cur.execute("DELETE FROM solution WHERE id=%s", (test_id,))
        cur.execute("UPDATE problem SET solved=%s, submit=%s, accepted=%s WHERE id=%s",
                    (baseline["solved"], baseline["submit"], baseline["accepted"], TEST_PID))
        cur.execute("ALTER TABLE solution AUTO_INCREMENT = %s", (solution_ai,))
        for _, path in sessions.values():
            try:
                os.unlink(path)
            except FileNotFoundError:
                pass
        cur.execute("SELECT COUNT(*) AS n FROM solution_info si LEFT JOIN solution s ON s.id=si.solution_id WHERE s.id IS NULL")
        orphans = cur.fetchone()["n"]
        cur.execute("SELECT COUNT(*) AS n FROM solution WHERE id=%s", (test_id if test_id else -1,))
        leftovers = cur.fetchone()["n"]
        cur.execute("SELECT solved,submit,accepted FROM problem WHERE id=%s", (TEST_PID,))
        final = cur.fetchone()
        print("cleanup: leftovers", leftovers, "orphans", orphans, "(before", orphans_before, ") problem", final)
        check(leftovers == 0 and orphans == 0 and final == baseline, "cleanup left no test row/orphan and baseline counters intact")
        conn.close()

    print("RESULT:", "PASS" if not failures else "FAIL")
    for f in failures:
        print("  -", f)
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())

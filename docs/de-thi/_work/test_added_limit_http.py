#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""HTTP E2E test giới hạn 3 lượt nộp cho bài mới MUAHANG (2024–2025) – problem 1277."""
import os, re, subprocess, sys, time, pwd
import pymysql, requests

BASE = "http://localhost"
DB = dict(host="localhost", user="oj_app", password="12345",
          database="onlinejudge", charset="utf8mb4",
          cursorclass=pymysql.cursors.DictCursor)
SESS_DIR = "/var/lib/php/sessions"
PID = 1277
PNUM = 4
CONTEST = 18


def flush_cache():
    """Flush cache Yii — bắt buộc sau khi UPDATE problem bằng SQL thô."""
    subprocess.run(["php", "yii", "cache/flush-all"], cwd="/home/judge/onlinejudge",
                   capture_output=True, text=True)


def make_session(uid, auth_key):
    sid = f"clojlim{uid}{int(time.time())}{os.getpid()}"
    path = os.path.join(SESS_DIR, "sess_" + sid)
    with open(path, "w", encoding="utf-8") as f:
        f.write(f'__flash|a:0:{{}}__id|i:{uid};__authKey|s:32:"{auth_key}";')
    pw = pwd.getpwnam("www-data")
    os.chown(path, pw.pw_uid, pw.pw_gid)
    os.chmod(path, 0o600)
    return sid, path


def csrf_from(r):
    m = re.search(r'name="_csrf"\s+value="([^"]+)"', r.text)
    if not m:
        m = re.search(r'name="csrf-token"\s+content="([^"]+)"', r.text)
    assert m, "csrf token not found"
    return m.group(1)


def main():
    conn = pymysql.connect(**DB)
    conn.autocommit(True)
    cur = conn.cursor()
    cur.execute("SELECT submit_limit, solved, submit, accepted FROM problem WHERE id=%s", (PID,))
    base_prob = cur.fetchone()
    cur.execute("SELECT COALESCE(MAX(id),0) AS m FROM solution")
    max_before = cur.fetchone()["m"]
    cur.execute("SELECT COUNT(*) AS n FROM solution WHERE problem_id=%s AND created_by=2 AND hidden=0", (PID,))
    existing = cur.fetchone()["n"]
    print("base:", base_prob, "existing user2 visible:", existing, "max sol:", max_before)

    cur.execute("SELECT auth_key FROM user WHERE id=2")
    auth = cur.fetchone()["auth_key"]
    sid, spath = make_session(2, auth)
    s = requests.Session()
    cookies = {"PHPSESSID": sid}
    inserted = []
    ok = True

    def check(cond, msg):
        nonlocal ok
        print(("  OK   " if cond else "  FAIL ") + msg)
        if not cond:
            ok = False

    try:
        # tự đặt giới hạn 3 (test độc lập với baseline 5) + flush cache
        cur.execute("UPDATE problem SET submit_limit=3 WHERE id=%s", (PID,))
        flush_cache()
        # 3 temporary WA submissions so judge does not pick them up
        for i in range(3):
            cur.execute(
                "INSERT INTO solution (problem_id,time,memory,created_at,source,result,language,contest_id,status,hidden,code_length,score,pass_info,created_by) "
                "VALUES (%s,1,1,NOW(),'x',6,3,%s,1,0,1,0,'0/15',2)", (PID, CONTEST))
            inserted.append(cur.lastrowid)
        print("inserted temp:", inserted)
        r = s.get(BASE + f"/contest/problem?id={CONTEST}&pid={PNUM}", cookies=cookies, timeout=30)
        token = csrf_from(r)
        check(r.status_code == 200, "GET contest problem 200")
        check("Lượt nộp bài: đã dùng <strong>3/3</strong> — còn lại <strong>0</strong> lượt." in r.text,
              "contest page shows 3/3 used, 0 left")
        check("Bạn đã dùng hết 3/3 lượt nộp bài cho bài này. Không thể nộp thêm." in r.text,
              "contest page hides submit form")
        data = {
            "_csrf": token,
            "Solution[language]": "3",
            "Solution[source]": "print(1)",
        }
        r = s.post(BASE + f"/contest/problem?id={CONTEST}&pid={PNUM}", data=data,
                   cookies=cookies, allow_redirects=True, timeout=30)
        check(r.status_code == 200, "POST rejected page 200")
        check("Bạn đã dùng hết 3/3 lượt nộp bài cho bài này. Không thể nộp thêm." in r.text,
              "POST shows Vietnamese exhausted flash")
        cur.execute("SELECT COUNT(*) AS n FROM solution WHERE problem_id=%s AND created_by=2 AND hidden=0", (PID,))
        check(cur.fetchone()["n"] == existing + 3, "no 4th solution created")
        r2 = s.get(BASE + f"/problem/view?id={PID}", cookies=cookies, timeout=30)
        check(r2.status_code == 200, "GET standalone problem 200")
        check("Lượt nộp bài: đã dùng <strong>3/3</strong> — còn lại <strong>0</strong> lượt." in r2.text,
              "standalone page shows 3/3 used")
        check("Bạn đã dùng hết 3/3 lượt nộp bài cho bài này. Không thể nộp thêm." in r2.text,
              "standalone page hides submit form")
    finally:
        if inserted:
            cur.execute("DELETE FROM solution WHERE id IN (%s)" % ",".join(map(str, inserted)))
        # phòng hờ: xóa mọi solution POST sinh ra trong lúc test (nếu cache cũ làm lọt check)
        cur.execute("DELETE FROM solution WHERE id > %s AND problem_id=%s AND created_by=2",
                    (max_before, PID))
        cur.execute("UPDATE problem SET submit_limit=%s, solved=%s, submit=%s, accepted=%s WHERE id=%s",
                    (base_prob["submit_limit"], base_prob["solved"], base_prob["submit"], base_prob["accepted"], PID))
        flush_cache()
        cur.execute("DELETE si FROM solution_info si LEFT JOIN solution s ON s.id=si.solution_id WHERE s.id IS NULL")
        cur.execute("ALTER TABLE solution AUTO_INCREMENT = %s", (max_before + 1,))
        cur.execute("SELECT COUNT(*) AS n, COALESCE(MAX(id),0) AS m FROM solution")
        row = cur.fetchone()
        print("after cleanup: count", row["n"], "max id", row["m"],
              "auto_increment reset to", max_before + 1)
        conn.close()
        try:
            os.remove(spath)
        except OSError:
            pass
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

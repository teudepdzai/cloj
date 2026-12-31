#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kiểm tra học sinh thấy điểm ngay trong contest IOI (dùng 1 bản ghi tạm rồi dọn sạch)."""
import json
import os
import pwd
import re
import sys
import time
import pymysql
import requests

BASE = "http://localhost"
DB = dict(host="localhost", user="oj_app", password="12345",
          database="onlinejudge", charset="utf8mb4",
          cursorclass=pymysql.cursors.DictCursor)
SESS_DIR = "/var/lib/php/sessions"


def make_session(uid, auth_key, tag):
    sid = f"clojioi{tag}{uid}{int(time.time())}{os.getpid()}"
    path = os.path.join(SESS_DIR, "sess_" + sid)
    with open(path, "w", encoding="utf-8") as f:
        f.write(f'__flash|a:0:{{}}__id|i:{uid};__authKey|s:32:"{auth_key}";')
    pw = pwd.getpwnam("www-data")
    os.chown(path, pw.pw_uid, pw.pw_gid)
    os.chmod(path, 0o600)
    return sid, path


def main():
    conn = pymysql.connect(**DB)
    conn.autocommit(True)
    cur = conn.cursor()
    cur.execute("SELECT COALESCE(MAX(id),0) AS m FROM solution")
    max_before = cur.fetchone()["m"]
    cur.execute("SELECT COUNT(*) AS n FROM solution_info")
    info_before = cur.fetchone()["n"]
    cur.execute("SELECT id, auth_key FROM user WHERE id IN (2,3) ORDER BY id")
    auths = {r["id"]: r["auth_key"] for r in cur.fetchall()}
    sid2, spath2 = make_session(2, auths[2], "s")
    sid3, spath3 = make_session(3, auths[3], "o")
    c2 = {"PHPSESSID": sid2}
    c3 = {"PHPSESSID": sid3}
    temp_id = None
    ok = True

    def check(cond, msg):
        nonlocal ok
        print(("  OK   " if cond else "  FAIL ") + msg)
        if not cond:
            ok = False

    try:
        cur.execute(
            "INSERT INTO solution (problem_id,time,memory,created_at,source,result,language,contest_id,status,hidden,code_length,score,pass_info,created_by) "
            "VALUES (%s,10,100,NOW(),'x',6,3,15,1,0,1,60,'8/15',2)", (1238,))
        temp_id = cur.lastrowid
        print("temp solution id:", temp_id)

        # Học sinh khác (user3) xem bảng xếp hạng contest 15
        r = requests.get(BASE + "/contest/standing?id=15", cookies=c3, timeout=30)
        check(r.status_code == 200, "user3 GET standing contest 15 -> 200")
        check("Scoreboard is frozen" not in r.text, "bảng xếp hạng không bị khóa/ẩn")
        check("table-rank" in r.text and "khoi" in r.text, "bảng xếp hạng IOI hiển thị học sinh và điểm")
        check(re.search(r">\s*60\s*<", r.text) is not None, "user3 thấy điểm 60 của user2 trên bảng xếp hạng")
        check("Total score" in r.text and "Ghi chú: số thứ nhất là điểm của các test đã qua" in r.text,
              "đúng giao diện IOI công khai điểm")

        # Trang trạng thái bài nộp cũng hiện điểm cho học sinh khác
        r = requests.get(BASE + "/contest/status?id=15", cookies=c3, timeout=30)
        check(r.status_code == 200, "user3 GET status contest 15 -> 200")
        check(re.search(r">\s*60\s*<", r.text) is not None, "user3 thấy cột điểm 60 trong status")

        # API verdict trả điểm cho IOI
        r = requests.get(BASE + f"/solution/verdict?id={temp_id}", cookies=c3, timeout=30)
        try:
            js = json.loads(r.text)
        except Exception:
            js = {}
        check(r.status_code == 200 and js.get("score") == 60, "API verdict trả score=60 cho IOI")

        # Chủ bài nộp thấy điểm ngay ở trang bài
        r = requests.get(BASE + "/contest/problem?id=15&pid=0", cookies=c2, timeout=30)
        check(r.status_code == 200 and "60 điểm" in r.text and "(8/15 test đúng)" in r.text,
              "trang bài hiển thị ngay 60 điểm và 8/15 test đúng của user2")
        check("Lượt nộp bài: đã dùng <strong>1/5</strong>" in r.text,
              "trang bài vẫn hiển thị đúng lượt nộp")

        # Tất cả 4 contest HSG đều là IOI và không bị ẩn bảng xếp hạng
        for cid in (15, 16, 17, 18):
            r = requests.get(BASE + f"/contest/standing?id={cid}", cookies=c2, timeout=30)
            check(r.status_code == 200 and "table-rank" in r.text and "Scoreboard is frozen" not in r.text,
                  f"contest {cid}: học sinh xem được bảng điểm IOI")
    finally:
        if temp_id is not None:
            cur.execute("DELETE FROM solution_info WHERE solution_id=%s", (temp_id,))
            cur.execute("DELETE FROM solution WHERE id=%s", (temp_id,))
        cur.execute("ALTER TABLE solution AUTO_INCREMENT = %s", (max_before + 1,))
        cur.execute("SELECT COUNT(*) AS n, COALESCE(MAX(id),0) AS m FROM solution")
        row = cur.fetchone()
        cur.execute("SELECT COUNT(*) AS n FROM solution_info")
        info_after = cur.fetchone()["n"]
        cur.execute("SELECT id,submit,accepted,solved FROM problem WHERE id=1238")
        p = cur.fetchone()
        print("cleanup:", row, "solution_info", info_after, "problem1238", p)
        ok = ok and row["m"] == max_before and info_after == info_before
        conn.close()
        for pth in (spath2, spath3):
            try:
                os.remove(pth)
            except OSError:
                pass
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

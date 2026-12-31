#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kiểm tra trường 'Số lần nộp bài' trên form admin qua HTTP thật:
   - form hiển thị ô nhập (bỏ trống = không giới hạn)
   - POST bỏ trống => submit_limit=0 trong DB
   - POST số => lưu đúng
   Dùng problem tạm 1277, khôi phục nguyên trạng sau khi test."""
import json
import os
import pwd
import re
import subprocess
import sys
import time
import pymysql
import requests

BASE = "http://localhost"
WORK = "/home/judge/onlinejudge/docs/de-thi/_work"
DB = dict(host="localhost", user="oj_app", password="12345",
          database="onlinejudge", charset="utf8mb4",
          cursorclass=pymysql.cursors.DictCursor)
SESS_DIR = "/var/lib/php/sessions"
PID = 1277


def make_session(uid, auth_key, tag):
    sid = f"clojadml{tag}{uid}{int(time.time())}{os.getpid()}"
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
    cur.execute("SELECT id, auth_key FROM user WHERE id=1")
    u = cur.fetchone()
    sid, spath = make_session(u["id"], u["auth_key"], "x")
    c = {"PHPSESSID": sid}
    ok = True

    def check(cond, msg):
        nonlocal ok
        print(("  OK   " if cond else "  FAIL ") + msg)
        if not cond:
            ok = False

    def db_limit():
        cur.execute("SELECT submit_limit FROM problem WHERE id=%s", (PID,))
        return cur.fetchone()["submit_limit"]

    # snapshot nguyên bản để khôi phục sau test
    cur.execute("SELECT * FROM problem WHERE id=%s", (PID,))
    orig_row = cur.fetchone()

    try:
        out = subprocess.run(["php", os.path.join(WORK, "dump_problem_form.php"), str(PID)],
                             capture_output=True, text=True, check=True)
        fields = json.loads(out.stdout)
        check(fields["submit_limit"] == "5", "problem 1277 đang có submit_limit=5")

        # 1) GET form sửa bài: trường mới hiển thị đúng
        r = requests.get(BASE + f"/admin/problem/update?id={PID}", cookies=c, timeout=30)
        check(r.status_code == 200, f"GET /admin/problem/update -> {r.status_code}")
        check('name="Problem[submit_limit]"' in r.text, "form có ô nhập Problem[submit_limit]")
        check("Số lần nộp bài" in r.text, "form có nhãn 'Số lần nộp bài'")
        check("Không giới hạn" in r.text, "ô nhập có placeholder 'Không giới hạn'")
        check("Bỏ trống nếu không giới hạn" in r.text, "có gợi ý bỏ trống = không giới hạn")
        m = re.search(r'<input[^>]*name="Problem\[submit_limit\]"[^>]*>', r.text)
        check(m is not None and 'value="5"' in m.group(0), "ô nhập hiển thị giá trị hiện tại 5")
        cm = re.search(r'name="_csrf"[^>]*value="([^"]+)"', r.text)
        check(cm is not None, "lấy được CSRF token từ form")
        csrf = cm.group(1) if cm else ""

        # 2) POST bỏ trống => 0 (không giới hạn)
        post = {"_csrf": csrf}
        for k, v in fields.items():
            post["Problem[" + k + "]"] = v
        post["Problem[submit_limit]"] = ""
        r = requests.post(BASE + f"/admin/problem/update?id={PID}", data=post,
                          cookies=c, timeout=30)
        check(r.status_code == 200, f"POST submit_limit rỗng -> {r.status_code}")
        check(db_limit() == 0, "POST bỏ trống => DB submit_limit=0 (không giới hạn)")

        # 3) POST số 5 => khôi phục giới hạn
        post["Problem[submit_limit]"] = "5"
        r = requests.post(BASE + f"/admin/problem/update?id={PID}", data=post,
                          cookies=c, timeout=30)
        check(r.status_code == 200, f"POST submit_limit=5 -> {r.status_code}")
        check(db_limit() == 5, "POST số 5 => DB submit_limit=5")

        # 4) Form tạo bài mới cũng có trường này
        r = requests.get(BASE + "/admin/problem/create", cookies=c, timeout=30)
        check(r.status_code == 200 and 'name="Problem[submit_limit]"' in r.text
              and "Số lần nộp bài" in r.text,
              "form tạo bài mới có trường submit_limit")

        # 5) Form sửa bài HSG khác hiển thị đúng giá trị 5
        r = requests.get(BASE + "/admin/problem/update?id=1234", cookies=c, timeout=30)
        m = re.search(r'<input[^>]*name="Problem\[submit_limit\]"[^>]*>', r.text)
        check(r.status_code == 200 and m is not None and 'value="5"' in m.group(0),
              "form sửa bài 1234 hiển thị submit_limit=5")
    finally:
        # khôi phục nguyên bản (kể cả sample/updated_at do vòng POST ghi lại)
        sets = ", ".join(f"`{k}`=%s" for k in orig_row if k != "id")
        vals = [v for k, v in orig_row.items() if k != "id"]
        cur.execute(f"UPDATE problem SET {sets} WHERE id=%s", (*vals, PID))
        cur.execute("SELECT submit_limit FROM problem WHERE id=%s", (PID,))
        print("final submit_limit 1277:", cur.fetchone()["submit_limit"])
        conn.close()
        try:
            os.remove(spath)
        except OSError:
            pass
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

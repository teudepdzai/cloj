#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""E2E kiểm tra đợt sửa logic tương tác:
   1. Khách bị chặn khỏi diễn đàn (redirect login, không ghi DB)
   2. User đăng nhập trả lời bình thường; status tự ý trong POST bị ép về PUBLIC
   3. Tìm kiếm bài: không rò rỉ bài ẩn (4 bài status=0); q rỗng không lỗi
   Dọn sạch hàng tạm sau khi chạy."""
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
    sid = f"clojlogic{tag}{uid}{int(time.time())}{os.getpid()}"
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
    ok = True
    temp_id = None
    sp = None

    def check(cond, msg):
        nonlocal ok
        print(("  OK   " if cond else "  FAIL ") + msg)
        if not cond:
            ok = False

    try:
        cur.execute("SELECT COUNT(*) AS n FROM discuss")
        n0 = cur.fetchone()["n"]
        cur.execute("SELECT COALESCE(MAX(id),0) AS m FROM discuss")
        max_id0 = cur.fetchone()["m"]

        def csrf_of(text):
            m = re.search(r'name="_csrf"[^>]*value="([^"]+)"', text)
            if not m:
                m = re.search(r'name="csrf-token"\s+content="([^"]+)"', text)
            return m.group(1) if m else ""

        # ---- 1. khách bị chặn ----
        g = requests.Session()
        r = g.get(BASE + "/discuss/view?id=1", timeout=30, allow_redirects=False)
        check(r.status_code in (302, 303) and "/site/login" in r.headers.get("Location", ""),
              f"khách GET thảo luận -> redirect login (status={r.status_code})")
        r = g.get(BASE + "/site/login", timeout=30)
        token = csrf_of(r.text)
        check(bool(token), "trang đăng nhập có CSRF token cho khách")
        r = g.post(BASE + "/discuss/view?id=1",
                   data={"Discuss[content]": "zz guest probe", "_csrf": token},
                   allow_redirects=False, timeout=30)
        loc = r.headers.get("Location", "")
        check(r.status_code in (302, 303) and "site/login" in loc,
              f"khách POST phản hồi -> redirect login (status={r.status_code}, Location={loc or '-'})")
        cur.execute("SELECT COUNT(*) AS n FROM discuss")
        check(cur.fetchone()["n"] == n0, "phản hồi của khách KHÔNG được ghi xuống DB")

        # ---- 2. user đăng nhập trả lời + status bị ép ----
        cur.execute("SELECT auth_key FROM user WHERE id=2")
        auth = cur.fetchone()["auth_key"]
        sid, sp = make_session(2, auth, "u")
        stu = requests.Session()
        stu.cookies.set("PHPSESSID", sid)
        r = stu.get(BASE + "/discuss/view?id=1", timeout=30)
        token = csrf_of(r.text)
        r = stu.post(BASE + "/discuss/view?id=1",
                     data={"Discuss[content]": "zz probe logic",
                           "Discuss[status]": "2", "_csrf": token},
                     timeout=30)
        cur.execute("SELECT id, status, created_by, content FROM discuss WHERE id > %s ORDER BY id", (max_id0,))
        row = cur.fetchone()
        check(row is not None and row["content"] == "zz probe logic" and row["created_by"] == 2,
              f"user đăng nhập trả lời được bình thường (status POST={r.status_code})")
        check(row is not None and row["status"] == 1,
              f"Discuss[status]=2 trong POST bị ép về PUBLIC=1 (thực tế {row['status'] if row else None})")
        if row:
            temp_id = row["id"]

        # ---- 3. tìm kiếm không rò rỉ bài ẩn (học sinh đã đăng nhập) ----
        r = g.get(BASE + "/problem/index", timeout=30, allow_redirects=False)
        check(r.status_code in (302, 303) and "/site/login" in r.headers.get("Location", ""),
              "khách GET /problem/index bị chuyển hướng đăng nhập")
        r = stu.get(BASE + "/problem/index", timeout=30)
        tok2 = csrf_of(r.text)
        check(r.status_code == 200 and bool(tok2), "học sinh vào /problem/index + có CSRF token")

        def search(q):
            return stu.post(BASE + "/problem/index",
                            data={"q": q, "_csrf": tok2}, timeout=30)

        r = search("Tổng các chữ số lẻ")
        check(r.status_code == 200 and "Tổng các chữ số lẻ" not in r.text,
              f"tìm kiếm không lộ bài ẩn 1193 (status={r.status_code})")
        r = search("Đua Robot")
        check(r.status_code == 200 and "Đua Robot" not in r.text,
              "tìm kiếm không lộ bài ẩn 1196 (Đua Robot)")
        r = search("Phương trình")
        check(r.status_code == 200 and "Phương trình" in r.text,
              "tìm bài hiển thị vẫn hoạt động (Phương trình)")
        r = stu.post(BASE + "/problem/index", data={"_csrf": tok2}, timeout=30)
        check(r.status_code == 200, "POST q rỗng không gây lỗi (isset guard)")
    finally:
        if temp_id is not None and temp_id > 1:
            cur.execute("DELETE FROM discuss WHERE parent_id=%s", (temp_id,))
            cur.execute("DELETE FROM discuss WHERE id=%s", (temp_id,))
            cur.execute("SELECT COUNT(*) AS n FROM discuss")
            print("cleanup: discuss còn", cur.fetchone()["n"], "(ban đầu", n0, ")")
        conn.close()
        if sp:
            try:
                os.remove(sp)
            except OSError:
                pass
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

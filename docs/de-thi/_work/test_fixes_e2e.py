#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""E2E kiểm tra đợt sửa lỗi đợt 1 + bảo mật:
   A. /admin, /admin/update, /solution/result, verdict JSON, robots.txt, chặn PHP uploads
   B. Đăng nhập: DISABLE/INACTIVE bị chặn, ACTIVE bình thường
   C. Quên mật khẩu: SMTP chết -> báo lỗi thân thiện, không 500
   D. Upload test data: CRLF->LF, không rỗng, chống path traversal
   Tự dọn sạch mọi dữ liệu tạm sau khi chạy."""
import os
import pwd
import re
import secrets
import subprocess
import sys
import time
import pymysql
import requests

BASE = "http://localhost"
DATA = "/home/judge/onlinejudge/judge/data"
DB = dict(host="localhost", user="oj_app", password="12345",
          database="onlinejudge", charset="utf8mb4",
          cursorclass=pymysql.cursors.DictCursor)
SESS_DIR = "/var/lib/php/sessions"


def make_session(uid, auth_key, tag):
    sid = f"clojfix{tag}{uid}{int(time.time())}{os.getpid()}"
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
    tmp_users = []
    sessions_files = []

    def check(cond, msg):
        nonlocal ok
        print(("  OK   " if cond else "  FAIL ") + msg)
        if not cond:
            ok = False

    try:
        # ============ A. Các trang GET ============
        guest = requests.Session()

        r = guest.get(BASE + "/robots.txt", timeout=30)
        check(r.status_code == 200 and "Disallow: /admin" in r.text,
              "robots.txt 200 + có Disallow /admin")

        up = "/home/judge/onlinejudge/web/uploads/zz_probe.php"
        with open(up, "w") as f:
            f.write("<?php echo 'PWNED';")
        try:
            r = guest.get(BASE + "/uploads/zz_probe.php", timeout=30)
            check(r.status_code == 403 and "PWNED" not in r.text,
                  f"nginx chặn thực thi PHP trong /uploads (status {r.status_code})")
        finally:
            os.remove(up)

        cur.execute("SELECT id, auth_key FROM user WHERE id=1")
        u1 = cur.fetchone()
        sid1, sp1 = make_session(u1["id"], u1["auth_key"], "a")
        sessions_files.append(sp1)
        adm = requests.Session()
        adm.cookies.set("PHPSESSID", sid1)
        # requests KHÔNG gửi Accept-Language -> đúng điều kiện gây lỗi 500 trước đây
        r = adm.get(BASE + "/admin", timeout=30)
        check(r.status_code == 200, f"/admin dashboard 200 khi thiếu Accept-Language (thực tế {r.status_code})")
        r = adm.get(BASE + "/admin/update/index", timeout=30)
        check(r.status_code == 200, f"/admin/update/index 200 (thực tế {r.status_code})")
        check(("cập nhật" in r.text.lower()) or ("update" in r.text.lower()),
              "trang update hiện nội dung/thông báo (không crash)")

        cur.execute("SELECT id, auth_key FROM user WHERE id=2")
        u2 = cur.fetchone()
        sid2, sp2 = make_session(u2["id"], u2["auth_key"], "b")
        sessions_files.append(sp2)
        stu = requests.Session()
        stu.cookies.set("PHPSESSID", sid2)

        r = stu.get(BASE + "/solution/result?id=251", timeout=30)
        check(r.status_code == 200 and len(r.text) > 50 and "chưa được phép" in r.text,
              "/solution/result contest OI chưa kết thúc: hiện thông báo, không trắng trang")
        r = stu.get(BASE + "/solution/result?id=264", timeout=30)
        check(r.status_code == 200 and "solution-view" in r.text,
              "/solution/result contest IOI: xem được kết quả chi tiết (điểm công khai)")
        r = guest.get(BASE + "/solution/result?id=1", timeout=30, allow_redirects=False)
        check(r.status_code in (302, 303)
              and "/site/login" in r.headers.get("Location", ""),
              "/solution/result bài tự do: khách bị chuyển hướng đăng nhập")

        r = stu.get(BASE + "/solution/verdict?id=264", timeout=30)
        ct = r.headers.get("Content-Type", "")
        try:
            js = r.json()
        except Exception:
            js = {}
        check("json" in ct.lower() and js.get("score") == 100,
              f"verdict: Content-Type {ct or '(trống)'} + JSON hợp lệ (score={js.get('score')})")

        # ============ B. Đăng nhập chặn user không ACTIVE ============
        ph = subprocess.run(
            ["php", "-r", "echo password_hash('PerfTest123', PASSWORD_BCRYPT);"],
            capture_output=True, text=True, check=True).stdout.strip()
        check(ph.startswith("$2y$"), "sinh bcrypt hash bằng PHP")

        def create_tmp_user(username, status):
            cur.execute(
                "INSERT INTO user (username,nickname,auth_key,password_hash,email,status,role,language,created_at,verification_token) "
                "VALUES (%s,%s,%s,%s,%s,%s,10,1,NOW(),'')",
                (username, username, secrets.token_hex(16), ph,
                 f"{username}@example.invalid", status))
            tmp_users.append(cur.lastrowid)

        def try_login(username, password="PerfTest123"):
            s = requests.Session()
            r = s.get(BASE + "/site/login", timeout=30)
            m = re.search(r'name="_csrf"[^>]*value="([^"]+)"', r.text)
            token = m.group(1) if m else ""
            return s, s.post(BASE + "/site/login",
                             data={"LoginForm[username]": username,
                                   "LoginForm[password]": password,
                                   "_csrf": token}, timeout=30)

        def is_logged_in(s):
            r = s.get(BASE + "/user/setting", timeout=30)
            return 'name="LoginForm[username]"' not in r.text

        create_tmp_user("zztest_disable", 8)
        s, r = try_login("zztest_disable")
        check("vô hiệu" in r.text and not is_logged_in(s),
              "user DISABLE (status=8): đăng nhập bị chặn + thông báo 'vô hiệu hoá'")

        create_tmp_user("zztest_inactive", 9)
        s, r = try_login("zztest_inactive")
        check("chưa được kích hoạt" in r.text and not is_logged_in(s),
              "user INACTIVE (status=9): đăng nhập bị chặn + thông báo 'chưa được kích hoạt'")

        create_tmp_user("zztest_active", 10)
        s, r = try_login("zztest_active")
        check(is_logged_in(s), "user ACTIVE (status=10): đăng nhập bình thường")
        if is_logged_in(s):
            s.get(BASE + "/site/logout", timeout=30)
            check(not is_logged_in(s), "logout hoạt động sau khi login")

        # sai mật khẩu vẫn phải bị chặn
        s, r = try_login("zztest_disable", "SaiMatKhau123")
        check(not is_logged_in(s), "sai mật khẩu: không đăng nhập được")

        # ============ C. Quên mật khẩu với SMTP chết ============
        cur.execute("SELECT email FROM user WHERE id=2")
        email2 = cur.fetchone()["email"]
        g = requests.Session()
        r = g.get(BASE + "/site/request-password-reset", timeout=30)
        m = re.search(r'name="_csrf"[^>]*value="([^"]+)"', r.text)
        token = m.group(1) if m else ""
        t0 = time.time()
        r = g.post(BASE + "/site/request-password-reset",
                   data={"PasswordResetRequestForm[email]": email2, "_csrf": token},
                   timeout=90)
        dt = time.time() - t0
        check(r.status_code == 200 and "could not be sent" in r.text,
              f"quên mật khẩu: SMTP không gửi được -> báo lỗi thân thiện, không 500 ({r.status_code}, {dt:.1f}s)")

        # ============ D. Upload test data ============
        pid = 1277
        r = adm.get(BASE + f"/admin/problem/test-data?id={pid}", timeout=30)
        check(r.status_code == 200, "GET /admin/problem/test-data 200")

        files = {"file": ("zz_probe.in", b"line1\r\nline2\r\n", "application/octet-stream")}
        r = adm.post(BASE + f"/admin/problem/test-data?id={pid}", files=files, timeout=30)
        check(r.status_code == 200, "POST upload zz_probe.in -> 200")
        p = os.path.join(DATA, str(pid), "zz_probe.in")
        content = open(p, "rb").read() if os.path.exists(p) else None
        check(content == b"line1\nline2\n",
              f"file upload KHÔNG rỗng + CRLF đã đổi LF (content={content!r})")

        files = {"file": ("../../zz_evil.in", b"x\r\n", "application/octet-stream")}
        r = adm.post(BASE + f"/admin/problem/test-data?id={pid}", files=files, timeout=30)
        check(r.status_code == 200, "POST filename chứa '../' -> 200")
        check(os.path.exists(os.path.join(DATA, str(pid), "zz_evil.in")),
              "filename '../' được basename vào trong thư mục bài")
        check(not os.path.exists(os.path.join(DATA, "zz_evil.in")),
              "không có file rác ở gốc judge/data")
        check(not os.path.exists("/home/judge/onlinejudge/judge/zz_evil.in"),
              "không có file rác ở judge/")
        for fn in ("zz_probe.in", "zz_evil.in"):
            try:
                os.remove(os.path.join(DATA, str(pid), fn))
            except OSError:
                pass
    finally:
        if tmp_users:
            cur.execute("DELETE FROM user WHERE id IN (%s)" % ",".join(map(str, tmp_users)))
            cur.execute("ALTER TABLE user AUTO_INCREMENT = 5")
            cur.execute("SELECT COUNT(*) AS n FROM user")
            print("cleanup: user còn lại", cur.fetchone()["n"])
        conn.close()
        for pth in sessions_files:
            try:
                os.remove(pth)
            except OSError:
                pass
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

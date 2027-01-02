#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Smoke test toàn bộ các route chính của CLOJ với 3 vai trò: khách, học sinh, admin.
Báo lỗi 5xx, trang trống, dấu vết exception trong response.
Khách chỉ được xem trang chủ + luồng đăng nhập/xác thực; mọi trang nội dung phải
chuyển hướng về /site/login."""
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

ERR_PAT = re.compile(
    r"Internal Server Error|An internal server error|Fatal error|ParseError|"
    r"yii\\base\\|yii\\web\\Error|Undefined (variable|index|property)|"
    r"SQLSTATE|Stack trace:", re.I)


def make_session(uid, auth_key, tag):
    sid = f"clojaudit{tag}{uid}{int(time.time())}{os.getpid()}"
    path = os.path.join(SESS_DIR, "sess_" + sid)
    with open(path, "w", encoding="utf-8") as f:
        f.write(f'__flash|a:0:{{}}__id|i:{uid};__authKey|s:32:"{auth_key}";')
    pw = pwd.getpwnam("www-data")
    os.chown(path, pw.pw_uid, pw.pw_gid)
    os.chmod(path, 0o600)
    return sid, path


def main():
    conn = pymysql.connect(**DB)
    cur = conn.cursor()
    cur.execute("SELECT id, auth_key FROM user WHERE id IN (1,2) ORDER BY id")
    auths = {r["id"]: r["auth_key"] for r in cur.fetchall()}
    sid_s, path_s = make_session(2, auths[2], "s")
    sid_a, path_a = make_session(1, auths[1], "a")
    guest = requests.Session()
    stu = requests.Session(); stu.cookies.set("PHPSESSID", sid_s)
    adm = requests.Session(); adm.cookies.set("PHPSESSID", sid_a)
    sessions = {"guest": guest, "student": stu, "admin": adm}
    created = [path_s, path_a]
    results = []

    def hit(role, path, expect=(200,), note="", allow_redirects=True):
        s = sessions[role]
        t0 = time.monotonic()
        try:
            r = s.get(BASE + path, timeout=30, allow_redirects=allow_redirects)
        except Exception as e:
            results.append((role, path, "EXC", str(e)[:80], note))
            return
        dt = time.monotonic() - t0
        status = r.status_code
        body = r.text
        flag = "OK " if status in expect else "BAD"
        detail = ""
        if status >= 500:
            flag = "ERR"
            m = ERR_PAT.search(body)
            detail = (m.group(0) if m else "5xx")[:60]
        elif status not in expect and status < 400:
            m = ERR_PAT.search(body)
            if m:
                flag = "WARN"
                detail = m.group(0)[:60]
        elif len(body) < 20 and status == 200:
            flag = "WARN"; detail = "empty body"
        if (role == "guest" and status in (302, 303)
                and "/site/login" not in r.headers.get("Location", "")):
            flag = "BAD"; detail = "Location thiếu /site/login"
        if dt > 10:
            flag = "SLOW" if flag == "OK " else flag
            detail += f" {dt:.1f}s"
        results.append((role, path, flag, f"{status} {detail}".strip(), note))

    # ---------- GUEST ----------
    for p in ["/", "/site/login", "/site/request-password-reset",
              "/site/resend-verification-email"]:
        hit("guest", p, (200,), allow_redirects=False)
    for p in ["/site/about", "/site/contact", "/site/judge-status",
              "/site/print", "/site/construction", "/site/news?id=1",
              "/contest/index", "/contest/view?id=15", "/contest/standing?id=15",
              "/problem/index", "/p/1238", "/solution/index", "/solution/result?id=1",
              "/rating/index", "/rating/problem", "/user/view?id=2",
              "/discuss/update", "/discuss/view?id=1", "/wiki/index",
              "/homework/update", "/group/index", "/user/setting",
              "/admin", "/polygon", "/polygon/problem/index"]:
        hit("guest", p, (302, 303), "khách -> chuyển hướng login", allow_redirects=False)
    hit("guest", "/page-khong-ton-tai-xyz", (404,), "route lạ giữ 404", allow_redirects=False)

    # ---------- STUDENT (user2) ----------
    for cid in (15, 16, 17, 18):
        hit("student", f"/contest/view?id={cid}")
        hit("student", f"/contest/standing?id={cid}")
        hit("student", f"/contest/status?id={cid}")
        hit("student", f"/contest/user?id={cid}")
        hit("student", f"/contest/clarify?id={cid}")
        hit("student", f"/contest/problem?id={cid}&pid=0")
    hit("student", "/contest/problem?id=15&pid=8")
    hit("student", "/contest/editorial?id=15", (200, 302, 403), "chưa kết thúc")
    hit("student", "/contest/print?id=15", (200, 302, 403, 400), "contest online -> từ chối đẹp")
    hit("student", "/contest/register?id=15", (200, 302), "đã đăng ký rồi")
    hit("student", "/p/1238")
    hit("student", "/problem/statistics?id=1238", (200, 302, 403))
    hit("student", "/problem/discuss?id=1238", (200, 302, 403))
    hit("student", "/problem/solution?id=1238", (200, 302, 403), "đáp án")
    hit("student", "/solution/index")
    for sid_ in (251, 253):
        hit("student", f"/solution/result?id={sid_}")
        hit("student", f"/solution/source?id={sid_}", (200, 302, 403))
        hit("student", f"/solution/detail?id={sid_}", (200, 302, 403))
    hit("student", "/solution/verdict?id=253")
    hit("student", "/solution/verdict?id=99999", (200, 302, 403, 404))
    hit("student", "/user/view?id=2")
    hit("student", "/user/view?id=3")
    hit("student", "/user/setting")
    hit("student", "/rating/index", (200, 302, 404))
    hit("student", "/rating/problem", (200, 302, 404))
    hit("student", "/site/judge-status")
    hit("student", "/wiki/index", (200, 302, 404))
    hit("student", "/discuss/index", (200, 302, 404))
    hit("student", "/homework/index", (200, 302, 404))
    hit("student", "/group/index", (200, 302, 404))
    hit("student", "/polygon", (200, 302, 403))
    hit("student", "/admin", (200, 302, 403), "học sinh vào admin -> 403")
    hit("student", "/admin/problem/index", (200, 302, 403), "học sinh vào admin -> 403")

    # ---------- ADMIN (user1) ----------
    for p in ["/admin", "/admin/solution/compare", "/admin/problem/index", "/admin/problem/update?id=1238",
              "/admin/contest/index", "/admin/contest/update?id=15",
              "/admin/user/index", "/admin/solution/index",
              "/admin/setting/index", "/admin/news/index",
              "/admin/rejudge/index", "/admin/update/index"]:
        hit("admin", p, (200, 302))
    hit("admin", "/user/view?id=1")
    hit("admin", "/rating/index")

    try:
        print(f"{'ROLE':8} {'PATH':46} {'FLAG':5} STATUS/DETAIL")
        bad = 0
        for role, path, flag, detail, note in results:
            mark = " " if flag == "OK " else "*"
            if flag != "OK ":
                bad += 1
            print(f"{mark}{role:7} {path:46} {flag:5} {detail} {note}")
        print(f"\nTỔNG: {len(results)} request, bất thường: {bad}")
    finally:
        conn.close()
        for p in created:
            try:
                os.remove(p)
            except OSError:
                pass
    return 0


if __name__ == "__main__":
    sys.exit(main())

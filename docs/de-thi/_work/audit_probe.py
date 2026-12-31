#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Probe các endpoint nghi vấn: timing /user/login, /site/login, verdict, result."""
import os
import pwd
import time
import pymysql
import requests

BASE = "http://localhost"
DB = dict(host="localhost", user="oj_app", password="12345",
          database="onlinejudge", charset="utf8mb4",
          cursorclass=pymysql.cursors.DictCursor)
SESS_DIR = "/var/lib/php/sessions"


def make_session(uid, auth_key, tag):
    sid = f"clojprobe{tag}{uid}{int(time.time())}{os.getpid()}"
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
    cur.execute("SELECT id, auth_key FROM user WHERE id=2")
    u = cur.fetchone()
    sid, spath = make_session(u["id"], u["auth_key"], "p")
    stu = requests.Session()
    stu.cookies.set("PHPSESSID", sid)
    guest = requests.Session()
    try:
        for url in ["/user/login", "/site/login", "/site/login"]:
            t0 = time.time()
            r = guest.get(BASE + url, timeout=90)
            print(f"guest GET {url:20} -> {r.status_code} {round(time.time()-t0,2)}s len={len(r.text)}")
        for sid_ in (251, 253, 264):
            t0 = time.time()
            r = stu.get(BASE + f"/solution/verdict?id={sid_}", timeout=90)
            print(f"verdict id={sid_:4} -> {r.status_code} {round(time.time()-t0,2)}s "
                  f"len={len(r.text)} ctype={r.headers.get('Content-Type')} body={r.text[:120]!r}")
        for sid_ in (251, 253):
            r = stu.get(BASE + f"/solution/result?id={sid_}", timeout=90)
            print(f"result  id={sid_:4} -> {r.status_code} len={len(r.text)} body={r.text[:150]!r}")
        # guest thấy gì ở trang contest chưa đăng ký?
        r = guest.get(BASE + "/contest/view?id=15", timeout=30)
        print("guest contest/view?id=15 ->", r.status_code,
              "FORBIDDEN-PAGE" if ("chưa đăng ký" in r.text or "not registered" in r.text.lower()
                                   or "register" in r.text.lower()) else "REAL-CONTENT?",
              "len=", len(r.text))
        r = guest.get(BASE + "/contest/standing?id=15", timeout=30)
        print("guest contest/standing?id=15 ->", r.status_code, "len=", len(r.text),
              "có tên học sinh?" , ("khoi" in r.text))
        r = guest.get(BASE + "/admin", timeout=30)
        print("guest /admin ->", r.status_code, "len=", len(r.text),
              "login-page?" , ("login" in r.text.lower() or "Đăng nhập" in r.text))
        r = guest.get(BASE + "/user/setting", timeout=30)
        print("guest /user/setting ->", r.status_code, "len=", len(r.text),
              "login-page?", ("login" in r.text.lower() or "Đăng nhập" in r.text))
        r = guest.get(BASE + "/contest/view?id=14", timeout=30)
        print("guest contest/view?id=14 (OI, cũ) ->", r.status_code, "len=", len(r.text))
    finally:
        conn.close()
        try:
            os.remove(spath)
        except OSError:
            pass


if __name__ == "__main__":
    main()

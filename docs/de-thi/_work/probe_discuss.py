#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chẩn đoán POST /discuss/view: tách bạch POST và redirect sau đó."""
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
    sid = f"clojpd{tag}{uid}{int(time.time())}{os.getpid()}"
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
    cur.execute("SELECT COALESCE(MAX(id),0) m FROM discuss")
    max0 = cur.fetchone()["m"]
    cur.execute("SELECT auth_key FROM user WHERE id=2")
    sid, sp = make_session(2, cur.fetchone()["auth_key"], "p")
    s = requests.Session()
    s.cookies.set("PHPSESSID", sid)
    temp_id = None
    try:
        r = s.get(BASE + "/discuss/view?id=1", timeout=30)
        print("GET ->", r.status_code, "len", len(r.text),
              "cookie:", s.cookies.get("PHPSESSID", "-")[:20])
        m = re.search(r'name="_csrf"[^>]*value="([^"]+)"', r.text)
        token = m.group(1) if m else ""
        print("token hidden:", (token[:16] + "...") if token else "(KHÔNG TÌM THẤY)")
        spath = os.path.join(SESS_DIR, "sess_" + s.cookies.get("PHPSESSID", ""))
        if os.path.exists(spath):
            data = open(spath, "rb").read()
            print("session file có csrf?", b"csrf" in data.lower(), "len", len(data))
        r = s.post(BASE + "/discuss/view?id=1",
                   data={"Discuss[content]": "zz probe2", "_csrf": token},
                   allow_redirects=False, timeout=30)
        print("POST ->", r.status_code, "Location:", r.headers.get("Location", "-"))
        if r.status_code == 400:
            print("400 body:", re.sub(r"\s+", " ", r.text)[:200])
        if r.status_code in (301, 302):
            r2 = s.get(BASE + "/discuss/view?id=1", timeout=30)
            print("GET sau refresh ->", r2.status_code, "len", len(r2.text))
        cur.execute("SELECT id, status, created_by, content, LEFT(COALESCE(content,''),20) c FROM discuss WHERE id > %s", (max0,))
        row = cur.fetchone()
        print("row mới:", row)
        temp_id = row["id"] if row else None
    finally:
        if temp_id:
            cur.execute("DELETE FROM discuss WHERE id=%s", (temp_id,))
            print("đã xóa row tạm", temp_id)
        conn.close()
        os.remove(sp)


if __name__ == "__main__":
    main()

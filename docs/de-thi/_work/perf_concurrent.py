#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Đo khả năng đồng thời: N request song song vào trang nặng nhất (standing 17 bài).
So sánh với giới hạn worker cũ (5) — kỳ vọng tất cả Xong trong 1 đợt."""
import os
import pwd
import sys
import time
from concurrent.futures import ThreadPoolExecutor
import pymysql
import requests

BASE = "http://localhost"
DB = dict(host="localhost", user="oj_app", password="12345",
          database="onlinejudge", charset="utf8mb4",
          cursorclass=pymysql.cursors.DictCursor)
SESS_DIR = "/var/lib/php/sessions"
N_WORKERS = int(sys.argv[1]) if len(sys.argv) > 1 else 16
URL = sys.argv[2] if len(sys.argv) > 2 else "/contest/standing?id=16"


def make_session(uid, auth_key, tag):
    sid = f"clojconc{tag}{uid}{int(time.monotonic())}{os.getpid()}"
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
    sid, spath = make_session(u["id"], u["auth_key"], "c")
    cookies = {"PHPSESSID": sid}
    try:
        # warm-up
        requests.get(BASE + URL, cookies=cookies, timeout=60)

        def one(i):
            t0 = time.monotonic()
            r = requests.get(BASE + URL, cookies=cookies, timeout=60)
            return (time.monotonic() - t0) * 1000, r.status_code

        t0 = time.monotonic()
        with ThreadPoolExecutor(max_workers=N_WORKERS) as ex:
            res = list(ex.map(one, range(N_WORKERS)))
        wall = (time.monotonic() - t0) * 1000
        times = sorted(x[0] for x in res)
        codes = {x[1] for x in res}
        print(f"{N_WORKERS} request song song -> {URL}")
        print(f"  wall time cả đợt: {wall:.0f} ms")
        print(f"  avg/req: {sum(times)/len(times):.1f} ms | p95: {times[int(len(times)*0.95)-1]:.1f} ms | max: {times[-1]:.1f} ms")
        print(f"  status codes: {codes}")
    finally:
        conn.close()
        try:
            os.remove(spath)
        except OSError:
            pass


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Đo hiệu suất web: độ trễ các trang chính (khách + học sinh), kiểm tra gzip.
Chạy: python3 perf_web_bench.py [nhãn]  — in số liệu để so sánh trước/sau."""
import os
import pwd
import statistics
import sys
import time
import pymysql
import requests

BASE = "http://localhost"
DB = dict(host="localhost", user="oj_app", password="12345",
          database="onlinejudge", charset="utf8mb4",
          cursorclass=pymysql.cursors.DictCursor)
SESS_DIR = "/var/lib/php/sessions"
N = 8

PAGES_STUDENT = [
    ("/", "trang chủ"),
    ("/problem/index", "danh sách bài"),
    ("/p/1238", "trang bài 1238"),
    ("/contest/view?id=16", "contest 16 view"),
    ("/contest/standing?id=16", "contest 16 xếp hạng (17 bài)"),
    ("/contest/status?id=16", "contest 16 trạng thái nộp"),
    ("/contest/problem?id=15&pid=0", "contest 15 trang bài"),
    ("/solution/index", "danh sách bài nộp"),
]
PAGES_GUEST = [
    ("/", "trang chủ (khách)"),
    ("/problem/index", "danh sách bài (khách)"),
]


def make_session(uid, auth_key, tag):
    sid = f"clojperf{tag}{uid}{int(time.monotonic())}{os.getpid()}"
    path = os.path.join(SESS_DIR, "sess_" + sid)
    with open(path, "w", encoding="utf-8") as f:
        f.write(f'__flash|a:0:{{}}__id|i:{uid};__authKey|s:32:"{auth_key}";')
    pw = pwd.getpwnam("www-data")
    os.chown(path, pw.pw_uid, pw.pw_gid)
    os.chmod(path, 0o600)
    return sid, path


def bench(sess, pages, label):
    rows = []
    for url, name in pages:
        ts = []
        for _ in range(N):
            t0 = time.monotonic()
            r = sess.get(BASE + url, timeout=60)
            ts.append((time.monotonic() - t0) * 1000)
            code = r.status_code
        ts.sort()
        avg = statistics.mean(ts)
        p95 = ts[int(len(ts) * 0.95) - 1] if len(ts) >= 20 else ts[-1]
        rows.append((name, url, code, avg, p95, ts[-1]))
    print(f"\n=== {label} ({N} request/trang) ===")
    print(f"{'TRANG':38} {'CODE':5} {'AVG(ms)':>8} {'P95':>8} {'MAX':>8}")
    tot = 0.0
    for name, url, code, avg, p95, mx in rows:
        tot += avg
        print(f"{name:38} {code:5} {avg:8.1f} {p95:8.1f} {mx:8.1f}")
    print(f"{'TỔNG AVG':38} {'':5} {tot:8.1f}")
    return tot


def main():
    label = sys.argv[1] if len(sys.argv) > 1 else "bench"
    conn = pymysql.connect(**DB)
    cur = conn.cursor()
    cur.execute("SELECT id, auth_key FROM user WHERE id=2")
    u = cur.fetchone()
    sid, spath = make_session(u["id"], u["auth_key"], "b")
    stu = requests.Session()
    stu.cookies.set("PHPSESSID", sid)
    guest = requests.Session()
    try:
        # warm-up
        for url, _ in PAGES_STUDENT + PAGES_GUEST:
            stu.get(BASE + url, timeout=60)
            guest.get(BASE + url, timeout=60)
        t1 = bench(stu, PAGES_STUDENT, f"STUDENT [{label}]")
        t2 = bench(guest, PAGES_GUEST, f"GUEST [{label}]")
        print(f"\nTỔNG CỘNG AVG: {t1 + t2:.1f} ms")

        # kiểm tra gzip cho tài nguyên tĩnh
        r = stu.get(BASE + "/js/jquery.js", timeout=30) if stu.get(
            BASE + "/", timeout=30).text.count("/js/") else None
        # tìm 1 file css/js thật từ trang chủ
        home = guest.get(BASE + "/", timeout=30)
        import re
        m = re.search(r'href="([^"]+\.css[^"]*)"', home.text)
        if m:
            css_url = m.group(1)
            if css_url.startswith("/"):
                rc = guest.get(BASE + css_url, timeout=30)
                enc = rc.headers.get("Content-Encoding", "(không nén)")
                print(f"Gzip CSS {css_url[:50]}: {enc}, {len(rc.content)} bytes")
            else:
                print("CSS URL ngoài:", css_url[:60])
        else:
            print("Không tìm thấy link CSS trong trang chủ")
    finally:
        conn.close()
        try:
            os.remove(spath)
        except OSError:
            pass


if __name__ == "__main__":
    main()

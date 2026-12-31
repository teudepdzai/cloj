#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chẩn đoán 500 trên POST: thử nhiều endpoint, in status + đoạn body."""
import re
import requests

BASE = "http://localhost"


def csrf_of(text):
    m = re.search(r'name="_csrf"[^>]*value="([^"]+)"', text)
    if not m:
        m = re.search(r'name="csrf-token"\s+content="([^"]+)"', text)
    return m.group(1) if m else ""


def probe(sess, url, data=None, method="post"):
    if method == "get":
        r = sess.get(BASE + url, timeout=30)
    else:
        r = sess.request(method, BASE + url, data=data, timeout=30,
                         allow_redirects=False)
    body = re.sub(r"\s+", " ", r.text)
    print(f"{method.upper():4} {url:45} -> {r.status_code} len={len(r.text)}")
    if r.status_code >= 400:
        print("     body:", body[:300])
    return r


def main():
    s = requests.Session()
    # 1) POST /site/login (endpoint cũ, không đụng tới) — sai mật khẩu, kỳ vọng 200 (render lại form)
    r = s.get(BASE + "/site/login", timeout=30)
    probe(s, "/site/login", {"LoginForm[username]": "admin",
                             "LoginForm[password]": "saimatkhau",
                             "_csrf": csrf_of(r.text)})
    # 2) POST /problem/index (code mình sửa)
    r = s.get(BASE + "/problem/index", timeout=30)
    probe(s, "/problem/index", {"q": "Phương trình", "_csrf": csrf_of(r.text)})
    # 3) GET lại lần nữa xem còn sống không
    probe(s, "/problem/index", method="get")
    # 4) POST /contest/problem?id=15&pid=0 với guest -> kỳ vọng redirect login hoặc 200
    r = s.get(BASE + "/contest/problem?id=15&pid=0", timeout=30)
    print("guest contest/problem GET ->", r.status_code)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Đo kích thước truyền thật (wire size) sau gzip cho HTML/CSS/JS."""
import re
import requests

BASE = "http://localhost"
s = requests.Session()
h = s.get(BASE + "/", timeout=30, headers={"Accept-Encoding": "gzip"})
print(f"HTML: wire={h.headers.get('Content-Length')} bytes, "
      f"giải nén={len(h.content)}, enc={h.headers.get('Content-Encoding')}")
m = re.search(r'href="([^"]+\.css[^"]*)"', h.text)
if m:
    u = m.group(1)
    url = BASE + u if u.startswith("/") else u
    r = s.get(url, timeout=30, headers={"Accept-Encoding": "gzip"})
    print(f"CSS : wire={r.headers.get('Content-Length')} bytes, "
          f"giải nén={len(r.content)}, enc={r.headers.get('Content-Encoding')}, "
          f"cache={r.headers.get('Cache-Control')}")
m = re.search(r'src="([^"]+\.js[^"]*)"', h.text)
if m:
    u = m.group(1)
    url = BASE + u if u.startswith("/") else u
    r = s.get(url, timeout=30, headers={"Accept-Encoding": "gzip"})
    print(f"JS  : wire={r.headers.get('Content-Length')} bytes, "
          f"giải nén={len(r.content)}, enc={r.headers.get('Content-Encoding')}, "
          f"cache={r.headers.get('Cache-Control')}")

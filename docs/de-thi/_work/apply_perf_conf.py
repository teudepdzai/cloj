#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Áp dụng cấu hình hiệu suất cho nginx + php-fpm + opcache (có backup .bak-clojperf).
Chạy bằng quyền root trong WSL: python3 docs/de-thi/_work/apply_perf_conf.py"""
import os
import shutil
import sys

BACKUP = ".bak-clojperf"


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def write_backup(path):
    if not os.path.exists(path + BACKUP):
        shutil.copy2(path, path + BACKUP)


def replace_once(path, old, new, label):
    text = read(path)
    if old not in text:
        print(f"  BỎ QUA {label}: không tìm thấy đoạn cần thay (có thể đã áp dụng)")
        return
    write_backup(path)
    text = text.replace(old, new, 1)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"  OK   {label}")


def write_file(path, content, label):
    if os.path.exists(path):
        write_backup(path)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"  OK   {label} -> {path}")


NGINX_GZIP_OLD = """	gzip on;

	# gzip_vary on;
	# gzip_proxied any;
	# gzip_comp_level 6;
	# gzip_buffers 16 8k;
	# gzip_http_version 1.1;
	# gzip_types text/plain text/css application/json application/javascript text/xml application/xml application/xml+rss text/javascript;
"""

NGINX_GZIP_NEW = """	gzip on;
	gzip_vary on;
	gzip_proxied any;
	gzip_comp_level 5;
	gzip_buffers 16 8k;
	gzip_http_version 1.1;
	gzip_min_length 256;
	gzip_types text/plain text/css application/json application/javascript text/xml application/xml application/xml+rss text/javascript image/svg+xml font/woff font/woff2;
"""

SITE_NEW = """server {
    listen 80 default_server;
    listen [::]:80 default_server;

    root /home/judge/onlinejudge/web;
    index index.php;

    server_name _;
    client_max_body_size 128M;

    # Bảo mật: không thực thi PHP trong thư mục uploads
    location ~ ^/uploads/.*\\.php$ {
        deny all;
    }

    # Nén sẵn + cache tài nguyên tĩnh 7 ngày (gzip bật ở nginx.conf)
    location ~* \\.(js|css|png|jpg|jpeg|gif|ico|svg|woff|woff2|ttf|eot|map)$ {
        expires 7d;
        add_header Cache-Control "public";
        access_log off;
        try_files $uri =404;
    }

    location / {
        try_files $uri $uri/ /index.php?$args;
    }

    location ~ \\.php$ {
        include snippets/fastcgi-php.conf;
        fastcgi_pass unix:/run/php/php8.3-fpm.sock;
        fastcgi_buffers 16 16k;
        fastcgi_buffer_size 32k;
    }

    location ~ /\\. {
        deny all;
    }
}
"""

OPCACHE_INI = """; CLOJ performance tuning (opcache + JIT) — áp dụng 2026-12-31
opcache.enable=1
opcache.memory_consumption=256
opcache.interned_strings_buffer=32
opcache.max_accelerated_files=20000
opcache.validate_timestamps=1
opcache.revalidate_freq=2
opcache.jit=tracing
opcache.jit_buffer_size=128M
"""


def main():
    print("1) nginx.conf — bật gzip_types + comp level + vary:")
    replace_once("/etc/nginx/nginx.conf", NGINX_GZIP_OLD, NGINX_GZIP_NEW, "gzip block")

    print("2) www.conf — tăng pool worker php-fpm (8 lõi / 7.6GB RAM):")
    www = "/etc/php/8.3/fpm/pool.d/www.conf"
    replace_once(www, "pm.max_children = 5", "pm.max_children = 24", "max_children 5->24")
    replace_once(www, "pm.start_servers = 2", "pm.start_servers = 8", "start_servers 2->8")
    replace_once(www, "pm.min_spare_servers = 1", "pm.min_spare_servers = 6", "min_spare 1->6")
    replace_once(www, "pm.max_spare_servers = 3", "pm.max_spare_servers = 16", "max_spare 3->16")
    replace_once(www, ";pm.max_requests = 500", "pm.max_requests = 1000", "max_requests=1000")

    print("3) sites-enabled/onlinejudge — cache tĩnh, chặn PHP uploads, fastcgi buffer:")
    write_file("/etc/nginx/sites-enabled/onlinejudge", SITE_NEW, "site config")

    print("4) 99-cloj-perf.ini — opcache 256MB + JIT tracing:")
    write_file("/etc/php/8.3/fpm/conf.d/99-cloj-perf.ini", OPCACHE_INI, "opcache ini")

    print("Xong. Chạy tiếp: nginx -t && systemctl reload nginx && php-fpm8.3 -t")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/bin/bash
ls /etc/nginx/sites-enabled
grep -R "server_name\|root " /etc/nginx/sites-enabled | head -20
curl -s -o /dev/null -w "localhost status=%{http_code} url=%{url_effective}\n" http://localhost/
curl -s -o /dev/null -w "127 status=%{http_code}\n" http://127.0.0.1/

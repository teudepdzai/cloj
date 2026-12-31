#!/bin/bash
# Đo kích thước truyền thật (sau gzip) cho HTML/CSS/JS qua curl
HTML=$(curl -s http://localhost/)
echo "$HTML" | grep -oE '<title>[^<]*</title>'
W1=$(curl -s -o /dev/null -w '%{size_download}' -H 'Accept-Encoding: gzip' http://localhost/)
echo "HTML: $W1 bytes (gzip) / $(echo -n "$HTML" | wc -c) bytes (raw, không gzip)"
CSS=$(echo "$HTML" | grep -oE '/assets/[^"]+\.css[^"]*' | head -1)
W2=$(curl -s -o /dev/null -w '%{size_download}' -H 'Accept-Encoding: gzip' "http://localhost$CSS")
R2=$(curl -s -o /dev/null -w '%{size_download}' "http://localhost$CSS")
echo "CSS ($CSS): $W2 bytes (gzip) / $R2 bytes (raw)"
JS=$(echo "$HTML" | grep -oE '/assets/[^"]+\.js[^"]*' | head -1)
W3=$(curl -s -o /dev/null -w '%{size_download}' -H 'Accept-Encoding: gzip' "http://localhost$JS")
R3=$(curl -s -o /dev/null -w '%{size_download}' "http://localhost$JS")
echo "JS  ($JS): $W3 bytes (gzip) / $R3 bytes (raw)"

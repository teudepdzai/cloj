#!/bin/bash
for url in \
  "http://127.0.0.1/problem/view?id=1193" \
  "http://127.0.0.1/problem/view?id=1194" \
  "http://127.0.0.1/problem/view?id=1195" \
  "http://127.0.0.1/problem/view?id=1196" \
  "http://127.0.0.1/contest/problem?id=10&pid=0"; do
  echo "=== $url"
  code=$(curl -s -o /tmp/page.html -w '%{http_code}' "$url")
  echo "HTTP $code size $(wc -c < /tmp/page.html)"
  echo "subtask mentions: $(grep -o 'Subtask' /tmp/page.html | wc -l)"
  echo "hint mentions: $(grep -o -E 'Gợi ý|Hint' /tmp/page.html | wc -l)"
  grep -o -E 'Ràng buộc và chấm điểm|Subtask 1[^<]{0,80}' /tmp/page.html | head -3
done

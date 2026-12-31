#!/bin/bash
set -e
UNIT=/etc/systemd/system/onlinejudge-judge.service
if ! grep -q '^ExecStart=/home/judge/onlinejudge/judge/dispatcher -o$' "$UNIT"; then
  sed -i 's|^ExecStart=/home/judge/onlinejudge/judge/dispatcher$|ExecStart=/home/judge/onlinejudge/judge/dispatcher -o|' "$UNIT"
fi
grep '^ExecStart' "$UNIT"
systemctl daemon-reload
systemctl restart onlinejudge-judge
sleep 1
systemctl is-active onlinejudge-judge
for p in /proc/[0-9]*; do
  if tr '\0' ' ' < "$p/cmdline" 2>/dev/null | grep -q 'dispatcher'; then
    echo "$p: $(tr '\0' ' ' < "$p/cmdline")"
  fi
done

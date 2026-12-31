#!/bin/bash
set -x
rm -rf /tmp/repro60 && mkdir -p /tmp/repro60
cd /tmp/repro60
printf '5 10\n3 1\n' > BUS.INP
cat > Main.py <<'PY'
import sys
sys.stdin = open('BUS.INP', 'r')
sys.stdin = open('BUS.OUT', 'w')
n, h = map(int, input().split())
s = h
x = h
for i in range(n - 2):
    a, b = map(int, input().split())
    s = s - a + b
    x = max(x, s)
print(x)
PY
strace -f -e trace=epoll_create1,epoll_ctl,epoll_wait,openat -o /tmp/repro60.strace python3 Main.py >stdout.txt 2>stderr.txt
echo "exit=$?"
cat stdout.txt
cat stderr.txt
grep -n "epoll" /tmp/repro60.strace || true
tail -40 /tmp/repro60.strace

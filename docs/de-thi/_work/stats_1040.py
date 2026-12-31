import os
from collections import Counter

d = "/home/judge/onlinejudge/judge/data/1040"

def solve(a):
    s = set(a)
    return sum(1 for x in s if x < 0 and -x in s)

for i in range(30):
    inp = open(f"{d}/{i}.in", encoding="utf-8", errors="replace").read().split()
    out = open(f"{d}/{i}.out", encoding="utf-8", errors="replace").read().strip()
    n = int(inp[0])
    a = list(map(int, inp[1:]))
    dup = len(a) != len(set(a))
    exp = int(out)
    got = solve(a)
    maxabs = max(map(abs, a)) if a else 0
    zeros = sum(1 for x in a if x == 0)
    print(f"test {i:2d}: n={n:6d} tokens={len(a):6d} lim_ok={1<=n<=100000 and maxabs<=10**9} size={os.path.getsize(f'{d}/{i}.in'):8d} dup={dup} zeros={zeros} exp={exp} got={got} ok={exp==got}")

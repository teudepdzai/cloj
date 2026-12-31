import os

d = "/home/judge/onlinejudge/judge/data/1036"

def solve(inp):
    lines = inp.strip().splitlines()
    n = int(lines[0])
    a = list(map(int, lines[1].split())) if len(lines) > 1 else []
    assert len(a) == n, (n, len(a))
    best = []
    cur = []
    for x in a:
        if x > 0:
            cur.append(x)
        else:
            if len(cur) > len(best):
                best = cur[:]
            cur = []
    if len(cur) > len(best):
        best = cur[:]
    if best:
        return str(len(best)) + "\n" + " ".join(map(str, best)) + "\n"
    return "0\n\n"

for i in range(15):
    inp = open(f"{d}/{i}.in", encoding="utf-8").read()
    exp = open(f"{d}/{i}.out", encoding="utf-8").read()
    got = solve(inp)
    ok = got == exp
    print(f"test {i}: {'OK' if ok else 'MISMATCH'} in_len={len(inp)} exp_len={len(exp)} got_len={len(got)}")
    if not ok:
        print("  exp:", repr(exp[:200]))
        print("  got:", repr(got[:200]))
        if i == 14:
            lines = inp.strip().splitlines()
            a = list(map(int, lines[1].split()))
            from collections import Counter
            print("  n:", lines[0], "value counts:", Counter(a))
            exp_lines = exp.strip().splitlines()
            print("  exp first line:", exp_lines[0] if exp_lines else None, "exp second line count:", len(exp_lines[1].split()) if len(exp_lines) > 1 else 0)

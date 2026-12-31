d = "/home/judge/onlinejudge/judge/data/1036"
for i in range(15):
    inp = open(f"{d}/{i}.in", encoding="utf-8").read().strip().splitlines()
    n = int(inp[0])
    a = list(map(int, inp[1].split()))
    out = open(f"{d}/{i}.out", encoding="utf-8").read().replace("\r\n", "\n").strip().splitlines()
    k = int(out[0]) if out else -1
    vals = list(map(int, out[1].split())) if len(out) > 1 else []
    ok_n = len(a) == n
    ok_lim = 1 <= n <= 10000 and all(abs(x) <= 10**9 for x in a)
    ok_out = k == len(vals)
    ok_vals = all(v > 0 for v in vals) if k else True
    # check output actually a contiguous subarray of a and maximal first
    pos = None
    if k:
        for s in range(len(a) - k + 1):
            if a[s:s+k] == vals:
                pos = s
                break
    print(f"test {i}: n={n} tokens={len(a)} ok_n={ok_n} ok_lim={ok_lim} k={k} vals={len(vals)} ok_out={ok_out} ok_vals={ok_vals} pos={pos} max_abs={max(map(abs,a))}")

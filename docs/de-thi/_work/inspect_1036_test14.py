from collections import Counter
d = "/home/judge/onlinejudge/judge/data/1036"
inp = open(f"{d}/14.in", encoding="utf-8").read()
out = open(f"{d}/14.out", encoding="utf-8").read()
lines = inp.strip().splitlines()
print("line count", len(lines), "first line", lines[0])
a = list(map(int, lines[1].split()))
print("n tokens", len(a), "counter", Counter(a).most_common(5))
print("first 30", a[:30])
print("last 30", a[-30:])
print("indices of positive", [i for i, x in enumerate(a) if x > 0][:20], "count", sum(x > 0 for x in a))
print("out lines", out.count("\n"))
o = out.strip().splitlines()
print("out first", o[0], "second token count", len(o[1].split()) if len(o) > 1 else 0, "values uniq", set(o[1].split()) if len(o) > 1 else None)

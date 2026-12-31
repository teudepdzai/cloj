import os, subprocess, tempfile, time, shutil, sys

DATA = "/home/judge/onlinejudge/judge/data/1040"
CODE = '''n = int(input())
a = list(map(int, input().split()))
dem = 0
for i in a:
    if i < 0:
        if -i in a:
            dem += 1
print(dem)
'''

tmp = tempfile.mkdtemp(prefix="pypy1040_", dir="/home/judge/onlinejudge/docs/de-thi/_work")
script = os.path.join(tmp, "Main.py")
open(script, "w").write(CODE)
try:
    # test metadata
    for i in range(15):
        toks = open(f"{DATA}/{i}.in").read().split()
        n = int(toks[0]); a = list(map(int, toks[1:]))
        neg = sum(1 for x in a if x < 0)
        pos = sum(1 for x in a if x > 0)
        print(f"test {i:2d}: n={n} neg={neg} pos={pos} exp={open(f'{DATA}/{i}.out').read().strip()}")
    print("=" * 60)
    for interp in ("python3", "pypy3"):
        print(f"### {interp}")
        for i in range(15):
            inp = open(f"{DATA}/{i}.in", "rb").read()
            exp = open(f"{DATA}/{i}.out", "rb").read().decode().strip()
            t0 = time.monotonic()
            try:
                p = subprocess.run([interp, script], input=inp, stdout=subprocess.PIPE,
                                   stderr=subprocess.PIPE, timeout=10, cwd=tmp)
                dt = time.monotonic() - t0
                out = p.stdout.decode(errors="replace").strip()
                err = p.stderr.decode(errors="replace").strip().replace("\n", " | ")[:200]
                print(f"  test {i:2d}: {dt:6.2f}s rc={p.returncode} out={out!r} exp={exp!r} match={out==exp} err={err!r}")
            except subprocess.TimeoutExpired:
                dt = time.monotonic() - t0
                print(f"  test {i:2d}: TIMEOUT >10s")
finally:
    shutil.rmtree(tmp, ignore_errors=True)

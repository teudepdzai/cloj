import os, subprocess, tempfile, shutil, resource, time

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
tmp = tempfile.mkdtemp(prefix="pypycpu1040_", dir="/home/judge/onlinejudge/docs/de-thi/_work")
script = os.path.join(tmp, "Main.py")
open(script, "w").write(CODE)
try:
    for interp in ("pypy3",):
        print("###", interp)
        for i in range(10, 15):
            inp = open(f"{DATA}/{i}.in", "rb").read()
            r0 = resource.getrusage(resource.RUSAGE_CHILDREN)
            t0 = time.monotonic()
            p = subprocess.run([interp, script], input=inp, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20, cwd=tmp)
            wall = time.monotonic() - t0
            r1 = resource.getrusage(resource.RUSAGE_CHILDREN)
            cpu = (r1.ru_utime - r0.ru_utime) + (r1.ru_stime - r0.ru_stime)
            print(f"  test {i}: out={p.stdout.decode().strip()} wall={wall:.2f}s cpu={cpu:.2f}s maxrss={r1.ru_maxrss}KB")
finally:
    shutil.rmtree(tmp, ignore_errors=True)

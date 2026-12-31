for pid in (1038, 1039, 1040):
    print("====", pid)
    for i in range(3):
        base = f"/home/judge/onlinejudge/judge/data/{pid}/{i}"
        print(f"--- {i}.in")
        print(open(base + ".in", encoding="utf-8").read())
        print(f"--- {i}.out")
        print(open(base + ".out", encoding="utf-8").read())

import pymysql, os
conn = pymysql.connect(host='localhost', user='oj_app', password='12345', database='onlinejudge', charset='utf8mb4', cursorclass=pymysql.cursors.DictCursor)
cur = conn.cursor()
cur.execute("SELECT id,title,description,input,output,hint,source,time_limit,memory_limit,spj,sample_input,sample_output,submit,accepted,solved FROM problem WHERE id=1040")
p = cur.fetchone()
for k, v in p.items():
    print(f"{k}: {v!r}")
    print("-"*30)
d = "/home/judge/onlinejudge/judge/data/1040"
if os.path.isdir(d):
    files = sorted(os.listdir(d), key=lambda x: (int(x.split('.')[0]) if x.split('.')[0].isdigit() else -1, x))
    print("files count", len(files), files[:20])
    for i in range(10):
        for ext in ("in", "out"):
            fp = f"{d}/{i}.{ext}"
            if os.path.exists(fp):
                c = open(fp, encoding="utf-8", errors="replace").read()
                print(f"--- {i}.{ext} len={len(c)}")
                print(c[:500])

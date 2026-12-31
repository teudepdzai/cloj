import pymysql, os, json
conn = pymysql.connect(host='localhost', user='oj_app', password='12345', database='onlinejudge', charset='utf8mb4', cursorclass=pymysql.cursors.DictCursor)
cur = conn.cursor()
cur.execute("SELECT id,title,description,input,output,hint,source,time_limit,memory_limit,spj,sample_input,sample_output,submit,accepted,solved FROM problem WHERE id=1036")
p = cur.fetchone()
for k, v in p.items():
    print(f"{k}: {v!r}")
    print("-"*40)
d = "/home/judge/onlinejudge/judge/data/1036"
files = sorted(os.listdir(d), key=lambda x: (int(x.split('.')[0]) if x.split('.')[0].isdigit() else -1, x))
print("data files:", files)
for i in range(30):
    try:
        inp = open(f"{d}/{i}.in", encoding="utf-8").read()
        out = open(f"{d}/{i}.out", encoding="utf-8").read()
    except FileNotFoundError:
        continue
    print(f"=== TEST {i} in_len={len(inp)} out_len={len(out)}")
    if len(inp) < 500 and len(out) < 500:
        print("IN:", repr(inp))
        print("OUT:", repr(out))
    else:
        print("IN head:", repr(inp[:160]))
        print("OUT head:", repr(out[:160]))

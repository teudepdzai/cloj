import json, time, pymysql, sys
DB = dict(host="localhost", user="oj_app", password="12345", database="onlinejudge", charset="utf8mb4", cursorclass=pymysql.cursors.DictCursor)
SRC = """import sys
data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
a = data[1:1+n]
best_s = best_len = 0
i = 0
while i < n:
    if a[i] > 0:
        j = i
        while j < n and a[j] > 0:
            j += 1
        if j - i > best_len:
            best_len = j - i
            best_s = i
        i = j
    else:
        i += 1
if best_len == 0:
    print(0)
else:
    print(best_len)
    print(*a[best_s:best_s+best_len])
"""
conn = pymysql.connect(**DB); conn.autocommit(True); cur = conn.cursor()
cur.execute("SELECT solved,submit,accepted FROM problem WHERE id=1036")
base = cur.fetchone()
cur.execute("INSERT INTO solution (problem_id,time,memory,created_at,source,result,language,contest_id,status,hidden,code_length,score,pass_info,created_by) VALUES (1036,0,0,NOW(),%s,0,3,NULL,1,0,%s,0,'0/15',1)", (SRC, len(SRC)))
sid = cur.lastrowid
try:
    deadline = time.monotonic() + 60
    row = None
    while time.monotonic() < deadline:
        cur.execute("SELECT id,result,time,memory,score,pass_info,judgetime FROM solution WHERE id=%s", (sid,))
        row = cur.fetchone()
        if row and row['result'] >= 4 and row['judgetime'] is not None:
            break
        time.sleep(0.5)
    print("row:", row)
    cur.execute("SELECT run_info FROM solution_info WHERE solution_id=%s", (sid,))
    info = cur.fetchone()
    data = json.loads(info['run_info'])
    print("cases:", [(c.get('verdict'), c.get('time')) for st in data.get('subtasks', []) for c in st.get('cases', [])])
finally:
    cur.execute("DELETE FROM solution_info WHERE solution_id=%s", (sid,))
    cur.execute("DELETE FROM solution WHERE id=%s", (sid,))
    cur.execute("UPDATE problem SET solved=%s, submit=%s, accepted=%s WHERE id=1036", (base['solved'], base['submit'], base['accepted']))
    cur.execute("SELECT solved,submit,accepted FROM problem WHERE id=1036")
    print("restored problem:", cur.fetchone(), "baseline", base)
    cur.execute("SELECT COUNT(*) AS n FROM solution_info si LEFT JOIN solution s ON s.id=si.solution_id WHERE s.id IS NULL")
    print("orphans:", cur.fetchone()['n'])
    conn.close()

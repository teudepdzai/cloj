import json, pymysql
conn = pymysql.connect(host='localhost', user='oj_app', password='12345', database='onlinejudge', charset='utf8mb4', cursorclass=pymysql.cursors.DictCursor)
cur = conn.cursor()
for sid in (219, 220, 221):
    cur.execute("SELECT id,problem_id,created_by,result,time,memory,language,contest_id,status,hidden,score,pass_info,judgetime,judge,code_length,created_at FROM solution WHERE id=%s", (sid,))
    s = cur.fetchone()
    print("="*80)
    print("SOLUTION", s)
    cur.execute("SELECT run_info FROM solution_info WHERE solution_id=%s", (sid,))
    info = cur.fetchone()
    if info and info['run_info']:
        try:
            data = json.loads(info['run_info'])
            print(json.dumps(data, ensure_ascii=False, indent=2)[:6000])
        except Exception as e:
            print("run_info raw:", info['run_info'][:4000], e)
    else:
        print("no solution_info")
    cur.execute("SELECT source FROM solution WHERE id=%s", (sid,))
    src = cur.fetchone()['source']
    print("--- SOURCE ---")
    print(src)
    print("--- END SOURCE ---")

import json, pymysql
conn = pymysql.connect(host='localhost', user='oj_app', password='12345', database='onlinejudge', charset='utf8mb4', cursorclass=pymysql.cursors.DictCursor)
cur = conn.cursor()
VERD = {0:'PD',1:'PR',2:'CE?',3:'RUN',4:'AC',5:'PE',6:'WA',7:'TLE',8:'MLE',9:'OLE',10:'RE',11:'CE',12:'SE',13:'NO'}
for sid in (219, 220, 221):
    cur.execute("SELECT id,problem_id,created_by,result,time,memory,language,contest_id,status,hidden,score,pass_info,judgetime,judge,code_length,created_at FROM solution WHERE id=%s", (sid,))
    s = cur.fetchone()
    print("="*70)
    print("SOLUTION", s)
    cur.execute("SELECT run_info FROM solution_info WHERE solution_id=%s", (sid,))
    info = cur.fetchone()
    if info and info['run_info']:
        data = json.loads(info['run_info'])
        for st_i, st in enumerate(data.get('subtasks', [])):
            for ci, c in enumerate(st.get('cases', [])):
                v = c.get('verdict')
                if v != 4:
                    print(f"  subtask {st_i} case {ci}: verdict={v}({VERD.get(v)}) time={c.get('time')} mem={c.get('memory')} exit={c.get('exit_code')} checker_exit={c.get('checker_exit_code')} log={c.get('checker_log')!r}")
        print("  total cases:", sum(len(st.get('cases', [])) for st in data.get('subtasks', [])))
        print("  max case time:", max((c.get('time',0) for st in data.get('subtasks', []) for c in st.get('cases', [])), default=0))
        # print all cases compact
        for st_i, st in enumerate(data.get('subtasks', [])):
            row = [(ci, VERD.get(c.get('verdict'), c.get('verdict')), c.get('time'), c.get('exit_code')) for ci, c in enumerate(st.get('cases', []))]
            print("  cases:", row)
    cur.execute("SELECT source FROM solution WHERE id=%s", (sid,))
    print("--- SOURCE ---")
    print(cur.fetchone()['source'])
    print("--- END SOURCE ---")

import json, pymysql, collections
conn = pymysql.connect(host='localhost', user='oj_app', password='12345', database='onlinejudge', charset='utf8mb4', cursorclass=pymysql.cursors.DictCursor)
cur = conn.cursor()
cur.execute("""SELECT s.id, s.problem_id, s.created_by, s.result, s.time, s.language, s.contest_id, si.run_info
               FROM solution s JOIN solution_info si ON si.solution_id=s.id
               ORDER BY s.id""")
rows = cur.fetchall()
hits = []
for r in rows:
    try:
        data = json.loads(r['run_info'])
    except Exception:
        continue
    for st in data.get('subtasks', []):
        for c in st.get('cases', []):
            log = c.get('checker_log') or ''
            if 'not allowed system call' in log:
                hits.append((r['id'], r['problem_id'], r['language'], r['result'], c.get('verdict'), c.get('time'), log.strip()))
                break
print("total solutions", len(rows), "hits with not allowed syscall", len(hits))
for h in hits:
    print(h)
# distribution of verdicts by language
cnt = collections.Counter((r['language'], r['result']) for r in rows)
print("lang/result counts:", sorted(cnt.items()))

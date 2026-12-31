import os, re, pymysql
conn = pymysql.connect(host='localhost', user='oj_app', password='12345', database='onlinejudge', charset='utf8mb4', cursorclass=pymysql.cursors.DictCursor)
cur = conn.cursor()
cur.execute("SELECT id, title FROM contest WHERE title LIKE '%Mảng 1 chiều%'")
contest = cur.fetchone()
print('contest', contest)
cur.execute("""SELECT cp.num, p.id, p.title, p.sample_input, p.sample_output
               FROM contest_problem cp JOIN problem p ON p.id=cp.problem_id
               WHERE cp.contest_id=%s ORDER BY cp.num""", (contest['id'],))
rows = cur.fetchall()
print('total problems', len(rows))
missing = []
for r in rows:
    si = r['sample_input'] or ''
    so = r['sample_output'] or ''
    # serialized PHP array: count non-empty s:N:"..." values
    has_in = bool(re.search(r's:\d+:"[^"]+"', si))
    has_out = bool(re.search(r's:\d+:"[^"]+"', so))
    data_dir = f"/home/judge/onlinejudge/judge/data/{r['id']}"
    nfiles = len(os.listdir(data_dir)) if os.path.isdir(data_dir) else 0
    print(f"{chr(65+r['num'])} {r['id']} {r['title']}: sample_in={has_in} sample_out={has_out} data_files={nfiles}")
    if not (has_in and has_out):
        missing.append((r['id'], r['title']))
print('missing sample count', len(missing), missing)

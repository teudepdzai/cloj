import pymysql
conn = pymysql.connect(host='localhost', user='oj_app', password='12345', database='onlinejudge', charset='utf8mb4')
cur = conn.cursor()
cur.execute("SHOW COLUMNS FROM solution")
for r in cur.fetchall():
    print(r)
cur.execute("SHOW COLUMNS FROM solution_info")
print('--- solution_info')
for r in cur.fetchall():
    print(r)
cur.execute("SELECT COUNT(*) FROM solution WHERE hidden<>0")
print('hidden count', cur.fetchone())
cur.execute("SELECT id, problem_id, result, hidden FROM solution ORDER BY id DESC LIMIT 6")
for r in cur.fetchall():
    print(r)

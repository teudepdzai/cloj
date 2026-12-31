import pymysql
conn = pymysql.connect(host='localhost', user='oj_app', password='12345', database='onlinejudge', charset='utf8mb4', cursorclass=pymysql.cursors.DictCursor)
cur = conn.cursor()
cur.execute("""SELECT s.id, s.problem_id, p.title, s.created_by, u.username, s.result, s.time, s.language, s.contest_id, s.score, s.pass_info, s.created_at, s.judgetime
               FROM solution s LEFT JOIN problem p ON p.id=s.problem_id LEFT JOIN user u ON u.id=s.created_by
               WHERE s.id IN (162,165,218,219,220,221) ORDER BY s.id""")
for r in cur.fetchall():
    print(r)
cur.execute("SELECT COUNT(*) AS n FROM solution_info si LEFT JOIN solution s ON s.id=si.solution_id WHERE s.id IS NULL")
print("orphans", cur.fetchone()['n'])
cur.execute("SELECT solved,submit,accepted FROM problem WHERE id IN (1061,1217,1036) ORDER BY id")
print(cur.fetchall())

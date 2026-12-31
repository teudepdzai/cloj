import pymysql
conn = pymysql.connect(host='localhost', user='oj_app', password='12345', database='onlinejudge', charset='utf8mb4', cursorclass=pymysql.cursors.DictCursor)
cur = conn.cursor()
cur.execute("SELECT id,problem_id,created_by,result,time,language,contest_id,status,hidden,score,pass_info,judgetime,created_at,LEFT(source,120) AS src FROM solution ORDER BY id DESC LIMIT 15")
for r in cur.fetchall():
    print(r)
cur.execute("SELECT COUNT(*) AS n FROM solution_info si LEFT JOIN solution s ON s.id=si.solution_id WHERE s.id IS NULL")
print("orphans", cur.fetchone()['n'])
cur.execute("SELECT id,title,solved,submit,accepted FROM problem WHERE id IN (1036,1217,1234)")
for r in cur.fetchall():
    print("problem", r)

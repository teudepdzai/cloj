import pymysql
conn = pymysql.connect(host='localhost', user='oj_app', password='12345', database='onlinejudge', charset='utf8mb4', cursorclass=pymysql.cursors.DictCursor)
cur = conn.cursor()
cur.execute("SELECT si.solution_id, LENGTH(si.run_info) AS len, LEFT(si.run_info, 200) AS head FROM solution_info si LEFT JOIN solution s ON s.id=si.solution_id WHERE s.id IS NULL")
for r in cur.fetchall():
    print(r)

import pymysql
conn = pymysql.connect(host='localhost', user='oj_app', password='12345', database='onlinejudge', charset='utf8mb4', cursorclass=pymysql.cursors.DictCursor)
cur = conn.cursor()
cur.execute('SELECT id,title,status,type,start_time,end_time FROM contest ORDER BY id')
for r in cur.fetchall():
    print('CONTEST', r)
print('--- SOURCES ---')
cur.execute('SELECT source, COUNT(*) n, MIN(id) mn, MAX(id) mx FROM problem GROUP BY source ORDER BY mn')
for r in cur.fetchall():
    print(r)
print('--- 2016-2020 refs ---')
cur.execute("SELECT id,title,source FROM problem WHERE title LIKE '%2016%' OR title LIKE '%2017%' OR title LIKE '%2018%' OR title LIKE '%2019%' OR title LIKE '%2020%' OR source LIKE '%2016%' OR source LIKE '%2017%' OR source LIKE '%2018%' OR source LIKE '%2019%' OR source LIKE '%2020%' OR title LIKE '%HSG%' OR source LIKE '%HSG%' ORDER BY id")
for r in cur.fetchall():
    print(r)
print('--- contest_problem ---')
cur.execute('SELECT contest_id, COUNT(*) n, MIN(problem_id) mn, MAX(problem_id) mx FROM contest_problem GROUP BY contest_id ORDER BY contest_id')
for r in cur.fetchall():
    print(r)
print('--- contest_user ---')
cur.execute('SELECT contest_id, COUNT(*) n FROM contest_user GROUP BY contest_id ORDER BY contest_id')
for r in cur.fetchall():
    print(r)
print('--- setting submission limits? ---')
cur.execute("SELECT * FROM setting WHERE name LIKE '%submi%' OR value LIKE '%submi%' OR name LIKE '%limit%'")
for r in cur.fetchall():
    print(r)

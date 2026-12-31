import re, requests, pymysql
conn = pymysql.connect(host='localhost', user='oj_app', password='12345', database='onlinejudge', charset='utf8mb4', cursorclass=pymysql.cursors.DictCursor)
cur = conn.cursor()
cur.execute("SELECT id,title,sample_input,sample_output FROM problem WHERE id IN (1038,1039,1040) ORDER BY id")
for r in cur.fetchall():
    print(r['id'], r['title'], r['sample_input'], '|', r['sample_output'])
for pid, needle_in, needle_out in [(1038, '2 3 5 4 6', 'Yes'), (1039, '6 5 6 7', '2 3'), (1040, '-2 0 1 2 3', '1')]:
    r = requests.get(f'http://localhost/problem/view?id={pid}', timeout=30)
    print(pid, 'status', r.status_code, 'in_page', needle_in in r.text, 'out_page', needle_out in r.text)
    # also contest problem page
    r2 = requests.get(f'http://localhost/contest/problem?id=3&pid={pid-1036}', timeout=30)
    print('  contest page', r2.status_code, 'in_page', needle_in in r2.text, 'out_page', needle_out in r2.text)

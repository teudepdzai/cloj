#!/usr/bin/env python3
import os
import pymysql

conn = pymysql.connect(host='localhost', user='oj_app', password='12345',
                       database='onlinejudge', charset='utf8mb4')
cur = conn.cursor()
cur.execute('SELECT id,title,type,status,group_id FROM contest WHERE id=14')
print('contest', cur.fetchone())
cur.execute('SELECT problem_id,num FROM contest_problem WHERE contest_id=14 ORDER BY num')
print('cp', cur.fetchall())
cur.execute('SELECT user_id FROM contest_user WHERE contest_id=14 ORDER BY user_id')
print('users', [r[0] for r in cur.fetchall()])
for pid in range(1234, 1238):
    d = '/home/judge/onlinejudge/judge/data/%d' % pid
    ins = [f for f in os.listdir(d) if f.endswith('.in')]
    outs = [f for f in os.listdir(d) if f.endswith('.out')]
    extras = sorted(f for f in os.listdir(d) if not f.endswith('.in') and not f.endswith('.out'))
    cur.execute('SELECT title,spj,status,memory_limit,time_limit,source,tags,hint FROM problem WHERE id=%s', (pid,))
    print(pid, cur.fetchone(), 'tests', len(ins), len(outs), 'extras', extras,
          open(d + '/fileio.conf').read().replace(chr(10), ' '))
cur.execute('SELECT MAX(id),COUNT(*) FROM solution')
print('solution max/count', cur.fetchone())
cur.execute('SELECT COUNT(*) FROM solution_info si LEFT JOIN solution s ON s.id=si.solution_id WHERE s.id IS NULL')
print('orphans', cur.fetchone()[0])
cur.execute('SELECT id,title,status FROM contest WHERE id IN (10,11,12,13) ORDER BY id')
print('old contests', cur.fetchall())
conn.close()

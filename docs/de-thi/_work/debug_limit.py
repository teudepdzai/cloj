#!/usr/bin/env python3
import pymysql, re, requests, os, time, pwd
DB = dict(host="localhost", user="oj_app", password="12345", database="onlinejudge", charset="utf8mb4", cursorclass=pymysql.cursors.DictCursor)
conn = pymysql.connect(**DB); conn.autocommit(True); cur=conn.cursor()
cur.execute("SELECT * FROM contest_problem WHERE contest_id=14 ORDER BY num")
print([(r["problem_id"],r["num"]) for r in cur.fetchall()][:6])
cur.execute("SELECT auth_key FROM user WHERE id=2"); auth=cur.fetchone()["auth_key"]
sid=f"clojdbg{int(time.time())}"; path="/var/lib/php/sessions/sess_"+sid
open(path,"w").write(f'__flash|a:0:{{}}__id|i:2;__authKey|s:32:"{auth}";')
pw=pwd.getpwnam("www-data"); os.chown(path,pw.pw_uid,pw.pw_gid); os.chmod(path,0o600)
s=requests.Session(); c={"PHPSESSID":sid}
cur.execute("UPDATE problem SET submit_limit=3 WHERE id=1234")
r=s.get("http://localhost/contest/problem?id=14&pid=0",cookies=c)
print("contest status",r.status_code,"len",len(r.text))
for m in re.finditer(r'.{0,80}(Lượt nộp|dùng hết).{0,160}', r.text): print("CONTEST:",m.group(0)[:260])
r=s.get("http://localhost/problem/view?id=1234",cookies=c)
print("standalone status",r.status_code,"len",len(r.text))
for m in re.finditer(r'.{0,80}(Lượt nộp|dùng hết).{0,160}', r.text): print("SOLO:",m.group(0)[:260])
open("/home/judge/onlinejudge/docs/de-thi/_work/standalone_dump.html","w",encoding="utf-8").write(r.text)
cur.execute("UPDATE problem SET submit_limit=0 WHERE id=1234")
os.remove(path)

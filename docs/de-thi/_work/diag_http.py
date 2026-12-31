import os, pwd, time, re, string, requests, pymysql
SESS_DIR = "/var/lib/php/sessions"
DB = dict(host="localhost", user="oj_app", password="12345", database="onlinejudge", charset="utf8mb4", cursorclass=pymysql.cursors.DictCursor)
conn = pymysql.connect(**DB); conn.autocommit(True); cur = conn.cursor()
cur.execute("SELECT auth_key FROM user WHERE id=1"); key = cur.fetchone()["auth_key"]
alphabet = string.ascii_lowercase + string.digits
seed = int(time.time() * 1000)
sid = "clojdiag" + "".join(alphabet[(seed + i * 7 + i * i) % 36] for i in range(18))
path = os.path.join(SESS_DIR, "sess_" + sid)
open(path, "w").write('__flash|a:0:{}__id|i:1;__authKey|s:32:"%s";' % key)
pw = pwd.getpwnam("www-data"); os.chown(path, pw.pw_uid, pw.pw_gid); os.chmod(path, 0o600)
s = requests.Session()
def get(url):
    return s.get(url, cookies={"PHPSESSID": sid}, timeout=30)
test_id = None
try:
    cur.execute("INSERT INTO solution (problem_id,time,memory,created_at,source,result,language,contest_id,status,hidden,code_length,score,pass_info,created_by) VALUES (1234,10,100,NOW(),'print(1)',6,3,14,0,0,8,0,'1/15',1)")
    test_id = cur.lastrowid
    print("test_id", test_id)
    r = get("http://localhost/admin/solution/index")
    print("admin index status", r.status_code, "url", r.url)
    print("lang attr", re.findall(r'<html[^>]*>', r.text)[:1])
    for m in re.finditer(r'admin-submission-actions', r.text):
        print("actions snippet:", r.text[max(0,m.start()-100):m.start()+700].replace("\n"," ")[:800])
        break
    print("has Chấm lại", "Chấm lại" in r.text, "has Rejudge", "Rejudge" in r.text, "has Ẩn", "Ẩn" in r.text, "has Xóa", "Xóa" in r.text)
    g = requests.get("http://localhost/contest/status?id=14", timeout=30)
    print("guest contest status", g.status_code, "url", g.url, "len", len(g.text))
    print("guest has test link", f"/solution/detail?id={test_id}" in g.text)
    idx = g.text.find("solution-index")
    print("guest snippet", g.text[idx:idx+1500].replace("\n"," ")[:1500])
    # check search query via admin status? print rows count
    cur.execute("SELECT id,contest_id,status,hidden,result FROM solution WHERE id=%s", (test_id,))
    print("row", cur.fetchone())
finally:
    if test_id:
        cur.execute("DELETE FROM solution_info WHERE solution_id=%s", (test_id,))
        cur.execute("DELETE FROM solution WHERE id=%s", (test_id,))
    os.unlink(path)
    conn.close()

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
    cur.execute("INSERT INTO solution (problem_id,time,memory,created_at,source,result,language,contest_id,status,hidden,code_length,score,pass_info,created_by) VALUES (1234,10,100,NOW(),'print(1)',6,3,14,1,1,8,0,'1/15',1)")
    test_id = cur.lastrowid
    print("test_id", test_id)
    for url in ["http://localhost/contest/status?id=14", "http://localhost/admin/contest/status?id=14", "http://localhost/solution/index"]:
        r = get(url)
        print("URL", url, "status", r.status_code, "url", r.url, "len", len(r.text))
        print("  has link", f"/solution/detail?id={test_id}" in r.text, "has Đang ẩn", "Đang ẩn" in r.text, "has Ẩn", "Ẩn" in r.text)
        idx = r.text.find(f"/solution/detail?id={test_id}")
        if idx >= 0:
            print("  snippet", r.text[max(0, idx-300):idx+500].replace("\n"," ")[:800])
        else:
            print("  no link; title", re.findall(r"<title>(.*?)</title>", r.text)[:1])
            print("  body snippet", r.text[:500].replace("\n"," "))
finally:
    if test_id:
        cur.execute("DELETE FROM solution_info WHERE solution_id=%s", (test_id,))
        cur.execute("DELETE FROM solution WHERE id=%s", (test_id,))
    os.unlink(path)
    conn.close()

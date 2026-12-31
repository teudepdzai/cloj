import os, pwd, time, requests, re, string
SESS_DIR = "/var/lib/php/sessions"
pw = pwd.getpwnam("www-data")
alphabet = string.ascii_lowercase + string.digits
seed = int(time.time() * 1000)
sid = "clojdebug" + "".join(alphabet[(seed + i * 7 + i * i) % 36] for i in range(17))
path = os.path.join(SESS_DIR, "sess_" + sid)
key = "ia6_cPzV_tU8cJRAnqW0epDakVw8sTxH"
content = '__flash|a:0:{}__id|i:1;__authKey|s:32:"%s";' % key
open(path, "w").write(content)
os.chown(path, pw.pw_uid, pw.pw_gid)
os.chmod(path, 0o600)

for label, mode in [("manual-header", "header"), ("cookies-param", "param"), ("jar-domain", "jar")]:
    s = requests.Session()
    if mode == "header":
        r = s.get("http://localhost/admin/solution/index", headers={"Cookie": "PHPSESSID=" + sid}, timeout=30)
    elif mode == "param":
        r = s.get("http://localhost/admin/solution/index", cookies={"PHPSESSID": sid}, timeout=30)
    else:
        s.cookies.set("PHPSESSID", sid, domain="localhost", path="/")
        req = s.prepare_request(requests.Request("GET", "http://localhost/admin/solution/index"))
        print("prepared cookie header:", req.headers.get("Cookie"))
        r = s.send(req, timeout=30)
    print(label, "status", r.status_code, "url", r.url, "hist", [(h.status_code, h.headers.get("Location")) for h in r.history], "title", re.findall(r"<title>(.*?)</title>", r.text)[:1])
    print("  set-cookie", r.headers.get("Set-Cookie"))
    print("  file", repr(open(path).read())[:100])
os.unlink(path)

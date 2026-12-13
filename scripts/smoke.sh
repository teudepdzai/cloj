#!/bin/bash
# Smoke test co dinh cho CLOJ sau moi sua doi view/controller.
# Chay: sudo bash /home/judge/onlinejudge/scripts/smoke.sh   (trong WSL root)
# Tu dong dung ma khac 0 neu co bat ky kiem tra nao hong.
# Phien admin tam chi dung de mo cac trang bai trong contest; file session bi xoa khi script ket thuc.
set -u
BASE="http://localhost"
ROOT="/home/judge/onlinejudge"
FAIL=0
PASSN=0
TMPD=$(mktemp -d)
SID=$(printf 'admintest%023d' 1)
SESS="/var/lib/php/sessions/sess_$SID"
cleanup() { rm -f "$SESS"; rm -rf "$TMPD"; }
trap cleanup EXIT

ok() { PASSN=$((PASSN+1)); echo "  OK  $1"; }
bad() { FAIL=$((FAIL+1)); echo "  FAIL $1"; }

check_code() {
  local expect="$1" url="$2" label="$3" outfile="$4"
  local code
  code=$(curl -s -o "$outfile" -w '%{http_code}' "$url")
  if [ "$code" = "$expect" ]; then ok "$label -> $code"; else bad "$label -> $code (mong doi $expect) $url"; fi
}

echo "== 1) php -l controllers/models/views/components =="
LINT_OUT=$(find "$ROOT/controllers" "$ROOT/models" "$ROOT/views" "$ROOT/components" -name '*.php' -print0 2>/dev/null | xargs -0 -n1 php -l 2>&1 | grep -v 'No syntax errors detected' || true)
if [ -z "$LINT_OUT" ]; then ok "php -l sach"; else echo "$LINT_OUT"; bad "php -l co loi (xem tren)"; fi

echo "== 2) Trang khach (guest) =="
for u in "/" "/contest/index" "/problem/index" "/site/index" "/solution/index"; do
  check_code 200 "$BASE$u" "guest $u" "$TMPD/page.html"
done
for id in 2 3 4 5 6 7 8 9; do
  check_code 200 "$BASE/contest/view?id=$id" "guest contest$id" "$TMPD/page.html"
  if grep -q "site-error" "$TMPD/page.html"; then bad "guest contest$id co site-error"; fi
done
# contest1 da bi xoa khoi DB (admin tu xoa) nen khong kiem tra
for id in 1063 1103 1171; do
  check_code 200 "$BASE/problem/view?id=$id" "guest problem$id" "$TMPD/page.html"
done

echo "== 3) Phien admin tam: bai trong contest + badge diem =="
printf '__flash|a:0:{}__id|i:1;' > "$SESS"
chown www-data:www-data "$SESS"; chmod 600 "$SESS"
admin_code() { curl -s -o "$2" -w '%{http_code}' -H "Cookie: PHPSESSID=$SID" "$1"; }

for spec in "6 40" "9 22" "8 34"; do
  set -- $spec; cid=$1; cnt=$2
  for pid in 0 $((cnt/2)) $((cnt-1)); do
    code=$(admin_code "$BASE/contest/problem?id=$cid&pid=$pid" "$TMPD/page.html")
    if [ "$code" = "200" ] && grep -q "content-wrapper" "$TMPD/page.html" && ! grep -q "site-error" "$TMPD/page.html"; then
      ok "admin contest$cid pid$pid"
    else bad "admin contest$cid pid$pid code=$code"; fi
  done
done
for ((pid=0; pid<34; pid++)); do
  code=$(admin_code "$BASE/contest/problem?id=7&pid=$pid" "$TMPD/page.html")
  if [ "$code" != "200" ]; then bad "admin contest7 pid$pid code=$code"; fi
done
ok "admin contest7 toan bo 34 bai (chi bao FAIL neu co dong tren)"

code=$(admin_code "$BASE/contest/problem?id=6&pid=0" "$TMPD/page.html")
if grep -q "Bài nộp của tôi" "$TMPD/page.html" && grep -q "score-badge" "$TMPD/page.html"; then
  ok "panel diem o contest6 pid0 (score-badge)"
else bad "panel diem o contest6 pid0 thieu (code=$code)"; fi

admin_code "$BASE/problem/view?id=1103" "$TMPD/page.html" >/dev/null
if grep -q "Hello World" "$TMPD/page.html"; then ok "problem 1103 co mau thu 2 (Hello World)"; else bad "problem 1103 thieu mau thu 2"; fi

echo "== 3b) Trang Status chung: admin thay bai trong contest, loc theo contest =="
hid=$(mysql -uoj_app -p12345 onlinejudge -N -e "SELECT id FROM solution WHERE contest_id IS NOT NULL AND status=0 ORDER BY id DESC LIMIT 1" 2>/dev/null)
code=$(admin_code "$BASE/solution/index" "$TMPD/page.html")
if [ "$code" = "200" ] && grep -q "solution/detail?id=$hid" "$TMPD/page.html"; then
  ok "admin Status chung thay bai contest id=$hid"
else bad "admin Status chung thieu bai contest id=$hid (code=$code)"; fi
code=$(admin_code "$BASE/solution/index?SolutionSearch%5Bcontest_id%5D=6" "$TMPD/page.html")
if [ "$code" = "200" ] && grep -q "contest/view?id=6" "$TMPD/page.html"; then
  ok "admin Status loc contest6: co cot Contest [BKLR]"
else bad "admin Status loc contest6 loi (code=$code)"; fi
code=$(curl -s -o "$TMPD/page.html" -w '%{http_code}' "$BASE/solution/index?SolutionSearch%5Bcontest_id%5D=6")
if [ "$code" = "200" ] && grep -q "contest/view?id=6" "$TMPD/page.html"; then
  bad "guest Status chung lo bai contest 6 (phai an voi khach)"
else ok "guest Status chung khong lo bai contest (code=$code)"; fi

echo "== 4) API verdict tra score/pass_info =="
row=$(mysql -uoj_app -p12345 onlinejudge -N -e "SELECT id,score,pass_info FROM solution WHERE result>3 AND score>=0 ORDER BY id DESC LIMIT 1" 2>/dev/null)
sid_sol=$(echo "$row" | awk '{print $1}')
exp_score=$(echo "$row" | awk '{print $2}')
exp_pass=$(echo "$row" | awk '{print $3}')
if [ -n "$sid_sol" ]; then
  curl -s -H "Cookie: PHPSESSID=$SID" "$BASE/solution/verdict?id=$sid_sol" -o "$TMPD/verdict.json"
  if python3 - "$TMPD/verdict.json" "$exp_score" "$exp_pass" <<'PY'
import json,sys
d=json.load(open(sys.argv[1],encoding="utf-8"))
assert d.get("score")==int(sys.argv[2]), d
assert d.get("pass_info")==sys.argv[3], d
assert d.get("waiting")=="false", d
PY
  then ok "verdict id=$sid_sol score=$exp_score pass=$exp_pass"; else bad "verdict id=$sid_sol sai: $(cat $TMPD/verdict.json)"; fi
else
  bad "khong co bai da cham nao de kiem verdict"
fi

echo "== 5) Audit DB: 130 bai BKLR, moi bai 2 mau + 10 test, tags BKLR, intro contest =="
python3 - <<'PY' || bad "audit DB (xem python o tren)"
import pymysql, re, sys
from pathlib import Path
conn = pymysql.connect(host="localhost", user="oj_app", password="12345", database="onlinejudge", charset="utf8mb4")
def parse(s):
    vals=[]
    for mm in re.finditer(r's:(\d+):"', s or ''):
        ln=int(mm.group(1)); vals.append(s[mm.end():mm.end()+ln])
    return vals
errors=[]
with conn.cursor() as cur:
    cur.execute("SELECT id,title,sample_input,sample_output,tags FROM problem WHERE source='Bí kíp luyện rồng'")
    rows=cur.fetchall()
    if len(rows)!=130: errors.append("so bai BKLR=%d (mong doi 130)" % len(rows))
    for pid,title,si,so,tags in rows:
        ins,outs=parse(si),parse(so)
        if len(ins)!=2 or len(outs)!=2 or not all(x.strip() for x in ins+outs):
            errors.append("pid %d mau in/out=%d/%d" % (pid,len(ins),len(outs)))
        if tags!="BKLR": errors.append("pid %d tags=%r" % (pid,tags))
        d=Path("/home/judge/onlinejudge/judge/data/%d" % pid)
        for i in range(10):
            for ext in ("in","out"):
                f=d/("%d.%s" % (i,ext))
                if not f.exists() or f.stat().st_size==0:
                    errors.append("pid %d thieu test %d.%s" % (pid,i,ext))
    cur.execute("SELECT id,description FROM contest WHERE id IN (6,7,8,9)")
    intro="Tuyển chọn từ sách \u201cBí kíp luyện rồng\u201d. Bài tập dành cho người mới tập code, muốn luyện code để code chắc tay hơn."
    for cid,desc in cur.fetchall():
        if desc!=intro: errors.append("contest %d intro sai" % cid)
if errors:
    for e in errors[:30]: print("  AUDIT-FAIL",e)
    sys.exit(1)
print("  audit OK: %d bai x 2 mau x 10 test, tags BKLR, intro 4 contest dung" % len(rows))
PY
if [ $? -eq 0 ]; then PASSN=$((PASSN+1)); fi

echo "== Ket qua: PASS=$PASSN FAIL=$FAIL =="
if [ "$FAIL" -ne 0 ]; then echo "SMOKE: FAIL"; exit 1; fi
echo "SMOKE: PASS"

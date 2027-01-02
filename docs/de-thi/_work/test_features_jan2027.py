#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""E2E đợt tính năng 01/2027:
   1. Tags = contest + liên kết "Thuộc contest" trang bài
   2. Tỉ lệ accept (danh sách + trang bài)
   3. Trang trạng thái judge + link footer (khách bị chặn, học sinh xem được)
   4. BXH theo số bài giải (sửa lỗi không tính bài nộp contest)
   5. calRating: sửa abort/undefined-index (contest tạm, khôi phục rating)
   6. Virtual contest: tạo shadow, idempotent, chặn người khác, nộp bài thật,
      không tốn lượt nộp, không lộ ở danh sách công khai
   7. So sánh 2 bài nộp (admin)
   8. Danh hiệu + màu tên kiểu CodeFun, lịch nộp bài GitHub trên /user/view
   9. Chặn khách mọi trang trừ trang chủ + đăng nhập/xác thực
   Mọi dữ liệu tạm đều được dọn sạch (solution/contest/rating/AUTO_INCREMENT/cache)."""
import datetime
import json
import os
import pwd
import re
import sys
import time
import pymysql
import requests

BASE = "http://localhost"
DB = dict(host="localhost", user="oj_app", password="12345",
          database="onlinejudge", charset="utf8mb4",
          cursorclass=pymysql.cursors.DictCursor)
SESS_DIR = "/var/lib/php/sessions"

ok = True


def check(cond, msg):
    global ok
    print(("  OK   " if cond else "  FAIL ") + msg)
    if not cond:
        ok = False


def make_session(uid, auth_key, tag):
    sid = f"clojf{tag}{uid}{int(time.time())}{os.getpid()}"
    path = os.path.join(SESS_DIR, "sess_" + sid)
    with open(path, "w", encoding="utf-8") as f:
        f.write(f'__flash|a:0:{{}}__id|i:{uid};__authKey|s:32:"{auth_key}";')
    pw = pwd.getpwnam("www-data")
    os.chown(path, pw.pw_uid, pw.pw_gid)
    os.chmod(path, 0o600)
    return sid, path


def csrf_of(text):
    m = re.search(r'name="_csrf"[^>]*value="([^"]+)"', text)
    if not m:
        m = re.search(r'name="csrf-token"\s+content="([^"]+)"', text)
    return m.group(1) if m else ""


def auto_increment(cur, table):
    cur.execute(f"SHOW TABLE STATUS LIKE '{table}'")
    row = cur.fetchone()
    return int(row["Auto_increment"]) if row and row.get("Auto_increment") else None


def php_percent(ratio):
    return ("%.2f" % (ratio * 100)).rstrip("0").rstrip(".")


def rank_by_ratio(ratio):
    tiers = [
        (0.90, "grandmaster", "Grandmaster"),
        (0.55, "hacker", "Hacker"),
        (0.375, "master", "Master"),
        (0.25, "expert", "Expert"),
        (0.10, "coder", "Coder"),
        (0.05, "novice", "Novice"),
        (0.02, "beginner", "Beginner"),
        (0.0, "newbie", "Newbie"),
    ]
    for min_ratio, typ, title in tiers:
        if ratio >= min_ratio:
            return typ, title
    return "newbie", "Newbie"


def main():
    global ok
    conn = pymysql.connect(**DB)
    conn.autocommit(True)
    cur = conn.cursor()
    sessions_files = []
    tmp = {"contest": None, "shadow": None, "sols": [], "ratings": {}, "ai": None}
    try:
        cur.execute("SELECT COUNT(*) n, COALESCE(MAX(id),0) m FROM solution")
        sol0 = cur.fetchone()
        tmp["base_count"] = int(sol0["n"])
        tmp["base_max"] = int(sol0["m"])
        tmp["ai"] = tmp["base_max"]
        tmp["solution_ai"] = auto_increment(cur, "solution")
        tmp["contest_ai"] = auto_increment(cur, "contest")
        cur.execute("SELECT id, auth_key, rating FROM user WHERE id IN (1,2,3,4)")
        users = {r["id"]: r for r in cur.fetchall()}
        tmp["ratings"] = {i: users[i]["rating"] for i in (1, 2, 3, 4)}
        cur.execute("SELECT id, submit, accepted, solved FROM problem WHERE id IN (1234, 1273)")
        tmp["problem_counters"] = {r["id"]: r for r in cur.fetchall()}

        sid2, p2 = make_session(2, users[2]["auth_key"], "s2"); sessions_files.append(p2)
        sid3, p3 = make_session(3, users[3]["auth_key"], "s3"); sessions_files.append(p3)
        sid1, p1 = make_session(1, users[1]["auth_key"], "s1"); sessions_files.append(p1)
        stu2 = requests.Session(); stu2.cookies.set("PHPSESSID", sid2)
        stu3 = requests.Session(); stu3.cookies.set("PHPSESSID", sid3)
        adm = requests.Session(); adm.cookies.set("PHPSESSID", sid1)
        guest = requests.Session()

        # ============ 1. TAGS = CONTEST ============
        cur.execute("SELECT tags FROM problem WHERE id=1246")
        check(cur.fetchone()["tags"] == "[BDDTCL] HSG Hà Nội 2018–2022",
              "tags bài 1246 = tên contest 16")
        cur.execute("SELECT tags FROM problem WHERE id=1234")
        t1234 = cur.fetchone()["tags"]
        check("Đề THCS 2017" in t1234 and "HSG Hà Nội 2015–2017" in t1234,
              "bài 1234 (thuộc 2 contest) có cả 2 tag contest")
        r = stu2.get(BASE + "/p/1246", timeout=30)
        check(r.status_code == 200 and "Thuộc contest" in r.text
              and "/contest/view?id=16" in r.text,
              "trang bài 1246 hiện 'Thuộc contest' + link contest 16")

        # ============ 2. TỈ LỆ ACCEPT ============
        cur.execute("SELECT submit, accepted FROM problem WHERE id=1234")
        p = cur.fetchone()
        pct = round(p["accepted"] * 100 / p["submit"]) if p["submit"] else 0
        r = stu2.get(BASE + "/p/1234", timeout=30)
        check(r.status_code == 200 and f"<b>{pct}%</b>" in r.text
              and f"{p['accepted']}/{p['submit']} lượt nộp" in r.text,
              f"trang bài 1234 hiện tỉ lệ accept {pct}% ({p['accepted']}/{p['submit']})")
        r = stu2.get(BASE + "/problem/index", timeout=30)
        check(r.status_code == 200 and "Tỉ lệ accept" in r.text,
              "danh sách bài có cột 'Tỉ lệ accept'")

        # ============ 3. TRẠNG THÁI JUDGE ============
        cur.execute("SELECT COUNT(*) n FROM solution WHERE result<2")
        waiting = cur.fetchone()["n"]
        need = "Hàng đợi chấm trống" if waiting == 0 else "đang chờ chấm"
        r = guest.get(BASE + "/site/judge-status", timeout=30, allow_redirects=False)
        check(r.status_code in (302, 303) and "/site/login" in r.headers.get("Location", ""),
              f"khách xem /site/judge-status bị chuyển hướng đăng nhập ({r.status_code})")
        r = stu2.get(BASE + "/site/judge-status", timeout=30)
        check(r.status_code == 200 and need in r.text,
              f"học sinh xem /site/judge-status 200 + thông báo đúng (waiting={waiting})")
        r = guest.get(BASE + "/", timeout=30)
        check("Trạng thái hệ thống chấm bài" in r.text, "footer có link trạng thái judge")

        # ============ 4. BXH THEO SỐ BÀI (sửa bug status) ============
        cur.execute("""SELECT COUNT(DISTINCT problem_id) n FROM solution
                       WHERE result=4 AND hidden=0 AND created_by=2""")
        solved2 = cur.fetchone()["n"]
        r = stu2.get(BASE + "/rating/problem", timeout=30)
        check(r.status_code == 200 and solved2 > 0 and "khoi" in r.text,
              f"BXH số bài giải: khoi có {solved2} bài (tính cả bài nộp contest) và xuất hiện trên bảng")

        # ============ 5. calRating (contest tạm) ============
        cur.execute("""INSERT INTO contest (title,start_time,end_time,status,description,type,
                        group_id,scenario,created_by,virtual_of)
                       VALUES ('ZZ Test Rating', DATE_SUB(NOW(), INTERVAL 3 DAY),
                        DATE_SUB(NOW(), INTERVAL 1 DAY), 1, 'test', 5, 0, 0, 1, 0)""")
        tmp["contest"] = cur.lastrowid
        cid = tmp["contest"]
        cur.execute("INSERT INTO contest_problem (problem_id,contest_id,num) VALUES (1234,%s,0)", (cid,))
        for uid in (2, 3, 4):
            cur.execute("INSERT INTO contest_user (user_id,contest_id) VALUES (%s,%s)", (uid, cid))
        for src, res, sc, pi, uid in (("a", 4, 100, "15/15", 2), ("b", 6, 0, "0/15", 3)):
            cur.execute("""INSERT INTO solution (problem_id,time,memory,created_at,source,result,language,
                            contest_id,status,hidden,code_length,score,pass_info,created_by,judgetime)
                           VALUES (1234,10,100,DATE_SUB(NOW(), INTERVAL 2 DAY),%s,%s,3,%s,0,0,1,%s,%s,%s,NOW())""",
                        (src, res, cid, sc, pi, uid))
            tmp["sols"].append(int(cur.lastrowid))
        r = adm.get(BASE + f"/admin/contest/rated?id={cid}&cal=1", timeout=60,
                    allow_redirects=True)
        check(r.status_code == 200, f"admin chạy calRating contest tạm -> {r.status_code} (user4 không bài nộp: không crash)")
        cur.execute("SELECT rating_change, `rank` FROM contest_user WHERE user_id=2 AND contest_id=%s", (cid,))
        cu2 = cur.fetchone()

        def elo_k(old_rating):
            o = old_rating if old_rating is not None else 1149
            for lim, k in ((1150, 5), (1400, 6), (1650, 7), (1900, 8), (2150, 9)):
                if o < lim:
                    return k
            return 10

        old_r2 = tmp["ratings"][2]
        base = old_r2 if old_r2 is not None else 1149
        # user2 là người duy nhất có bài giải => userCount=1, rank=0, exp=0
        expect_change = elo_k(old_r2) * (1 - 0)
        check(cu2 and cu2["rating_change"] == expect_change and cu2["rank"] == 1,
              f"user2 (AC, hạng 1/1) được cộng +{expect_change} rating "
              f"(rating_change={cu2 and cu2['rating_change']}, rank={cu2 and cu2['rank']})")
        cur.execute("SELECT rating FROM user WHERE id=2")
        new_r2 = cur.fetchone()["rating"]
        check(new_r2 == base + expect_change,
              f"rating user2: {old_r2} -> {new_r2} (= gốc + {expect_change})")
        cur.execute("SELECT rating_change FROM contest_user WHERE user_id=3 AND contest_id=%s", (cid,))
        check(cur.fetchone()["rating_change"] is None, "user3 (0 bài giải) không bị tính rating")
        # chạy lần 2: idempotent (bản cũ sẽ abort; bản mới skip người đã tính)
        adm.get(BASE + f"/admin/contest/rated?id={cid}&cal=1", timeout=60)
        cur.execute("SELECT rating FROM user WHERE id=2")
        check(cur.fetchone()["rating"] == new_r2, "calRating lần 2 không tính trùng (idempotent)")

        # ============ 6. VIRTUAL CONTEST ============
        r = stu3.get(BASE + "/contest/virtual?id=18", timeout=30, allow_redirects=False)
        check(r.status_code == 302, f"user3 bấm 'Luyện tập ảo' contest 18 -> 302 ({r.status_code})")
        r = stu3.get(BASE + "/contest/virtual?id=18", timeout=30)
        m = re.search(r"/contest/view\?id=(\d+)", r.request.url) or re.search(r'"(/contest/view\?id=\d+)"', r.text)
        # lấy shadow id từ DB (chính xác nhất)
        cur.execute("SELECT id FROM contest WHERE virtual_of=18 AND created_by=3")
        shadow = cur.fetchone()
        check(shadow is not None, "contest shadow được tạo (virtual_of=18, chủ=user3)")
        tmp["shadow"] = shadow["id"] if shadow else None
        sid_shadow = tmp["shadow"]
        if sid_shadow:
            cur.execute("SELECT COUNT(*) n FROM contest_problem WHERE contest_id=%s", (sid_shadow,))
            cp_n = cur.fetchone()["n"]
            cur.execute("SELECT COUNT(*) n FROM contest_problem WHERE contest_id=18")
            cp18 = cur.fetchone()["n"]
            check(cp_n == cp18, f"shadow copy đủ {cp_n} bài của contest 18")
            check("[Ảo]" in r.text or stu3.get(BASE + f"/contest/view?id={sid_shadow}", timeout=30).status_code == 200,
                  "user3 xem được shadow contest")
            # idempotent: không tạo shadow thứ 2
            stu3.get(BASE + "/contest/virtual?id=18", timeout=30)
            cur.execute("SELECT COUNT(*) n FROM contest WHERE virtual_of=18 AND created_by=3")
            check(cur.fetchone()["n"] == 1, "bấm 2 lần chỉ tạo 1 shadow")
            # danh sách công khai KHÔNG hiện shadow
            r_guest_contests = guest.get(BASE + "/contest/index", timeout=30, allow_redirects=False)
            check(r_guest_contests.status_code in (302, 303)
                  and "/site/login" in r_guest_contests.headers.get("Location", ""),
                  "khách: /contest/index bị chặn -> chuyển hướng đăng nhập")
            check("[Ảo]" not in stu2.get(BASE + "/contest/index", timeout=30).text,
                  "user2: /contest/index không hiện contest ảo của user3")
            check("[Ảo]" not in guest.get(BASE + "/", timeout=30).text,
                  "khách: trang chủ không hiện contest ảo")
            check("[Ảo]" not in adm.get(BASE + "/admin/problem/update?id=1238", timeout=30).text,
                  "dropdown contest trong form admin không hiện contest ảo")
            check("[Ảo]" in stu3.get(BASE + "/contest/index", timeout=30).text,
                  "user3: /contest/index có mục 'Contest luyện tập ảo của bạn'")
            # người khác không xem được
            r2 = stu2.get(BASE + f"/contest/view?id={sid_shadow}", timeout=30)
            check("not registered" in r2.text or "chưa đăng ký" in r2.text.lower()
                  or "Cắt hình" not in r2.text,
                  "user2 (không phải chủ) không xem được contest ảo của user3")
            # không thể tự đăng ký vào contest ảo của người khác
            r2 = stu2.get(BASE + f"/contest/register?id={sid_shadow}&register=1", timeout=30)
            cur.execute("SELECT COUNT(*) n FROM contest_user WHERE contest_id=%s AND user_id=2", (sid_shadow,))
            check(cur.fetchone()["n"] == 0 and r2.status_code in (403, 400),
                  f"user2 không đăng ký được vào contest ảo (status={r2.status_code})")
            r2 = stu2.get(BASE + f"/contest/standing2?id={sid_shadow}", timeout=30)
            check(r2.status_code == 403 or "đăng ký cuộc thi này" in r2.text
                  or "not registered" in r2.text or "không được phép" in r2.text.lower(),
                  f"user2 không xem được BXH2 contest ảo (status={r2.status_code})")
            check("[Ảo]" not in stu2.get(BASE + "/contest/index", timeout=30).text,
                  "user2: /contest/index không hiện contest ảo của user3")
            # nộp bài thật vào shadow + judge chấm
            r = stu3.get(BASE + f"/contest/problem?id={sid_shadow}&pid=0", timeout=30)
            token = csrf_of(r.text)
            r = stu3.post(BASE + f"/contest/problem?id={sid_shadow}&pid=0",
                          data={"_csrf": token, "Solution[language]": "3",
                                "Solution[source]": "print(1)"}, timeout=30)
            cur.execute("""SELECT id FROM solution WHERE contest_id=%s AND created_by=3
                           AND problem_id=1273""", (sid_shadow,))
            row = cur.fetchone()
            check(row is not None, "POST nộp bài vào shadow contest tạo solution (contest_id=shadow)")
            if row:
                tmp["sols"].append(row["id"])
                # đợi judge chấm (tối đa 30s)
                verdict = None
                for _ in range(30):
                    cur.execute("SELECT result, score FROM solution WHERE id=%s", (row["id"],))
                    s = cur.fetchone()
                    if s and s["result"] >= 2:
                        verdict = s
                        break
                    time.sleep(1)
                check(verdict is not None, f"judge chấm xong bài nộp virtual (result={verdict and verdict['result']})")
                # KHÔNG tốn lượt nộp chính thức
                cur.execute("""SELECT COUNT(*) n FROM solution WHERE problem_id=1273 AND created_by=3
                               AND hidden=0 AND (contest_id IS NULL OR contest_id NOT IN
                               (SELECT id FROM contest WHERE virtual_of<>0))""")
                real_n = cur.fetchone()["n"]
                cur.execute("""SELECT COUNT(*) n FROM solution WHERE problem_id=1273 AND created_by=3 AND hidden=0""")
                all_n = cur.fetchone()["n"]
                check(real_n == 1 and all_n == 2,
                      f"lượt nộp: tính chính thức={real_n} (chỉ bài thật), gồm virtual={all_n}")
                r = stu3.get(BASE + "/p/1273", timeout=30)
                check("đã dùng <strong>1/5</strong>" in r.text,
                      "trang bài 1273 của user3 vẫn hiện 1/5 (virtual không tốn lượt)")
            # BXH contest thật 18 không bị ảnh hưởng
            r = stu2.get(BASE + "/contest/standing?id=18", timeout=30)
            check(r.status_code == 200, "BXH contest thật 18 vẫn xem bình thường sau khi có virtual")

        # ============ 6b. DANH HIỆU CODEFUN + MÀU TÊN + LỊCH NỘP BÀI ============
        cur.execute("SELECT COUNT(*) n FROM problem WHERE status=1")
        total_problems = cur.fetchone()["n"]
        cur.execute("""SELECT COUNT(DISTINCT problem_id) n FROM solution
                       WHERE created_by=2 AND hidden=0 AND result=4""")
        s2 = cur.fetchone()["n"]
        cur.execute("""SELECT COUNT(DISTINCT s.contest_id) n FROM solution s
                       JOIN contest c ON c.id=s.contest_id AND c.virtual_of=0
                       WHERE s.created_by=2 AND s.hidden=0 AND s.contest_id IS NOT NULL""")
        c2 = cur.fetchone()["n"]
        ratio2 = (s2 / total_problems) if total_problems else 0.0
        typ2, title2 = rank_by_ratio(ratio2)
        pct2 = php_percent(ratio2)
        print(f"    (baseline user2: {s2}/{total_problems} = {pct2}% -> {title2})")

        r = stu2.get(BASE + "/rating/index", timeout=30)
        check(r.status_code == 200 and "Hệ thống xếp hạng kiểu CodeFun" in r.text
              and "Danh hiệu" in r.text and "Tỉ lệ" in r.text,
              "trang /rating có giải thích CodeFun + cột Danh hiệu/Tỉ lệ")
        check(f'class="user-{typ2} rated-user"' in r.text
              and f'rank-badge user-{typ2}' in r.text
              and f"<td>{s2}/{total_problems}</td>" in r.text
              and f"<td>{pct2}%</td>" in r.text,
              f"/rating hiện user2 là {title2} đúng màu + {s2}/{total_problems} ({pct2}%)")
        check(all(old not in r.text for old in ("Tân binh", "Huyền thoại", "Kim cương", "Bạch kim")),
              "/rating không còn các bậc danh hiệu cũ")
        check('class="user-admin rated-user"' in r.text, "/rating tô màu admin (user-admin)")

        r = stu2.get(BASE + "/rating/problem", timeout=30)
        check(r.status_code == 200 and "Danh hiệu" in r.text
              and "Hệ thống xếp hạng kiểu CodeFun" in r.text
              and f'class="user-{typ2} rated-user"' in r.text,
              "trang BXH số bài có cột Danh hiệu + tên màu CodeFun")
        check(all(old not in r.text for old in ("Tân binh", "Huyền thoại", "Kim cương", "Bạch kim")),
              "/rating/problem không còn các bậc danh hiệu cũ")

        r = stu2.get(BASE + "/user/view?id=2", timeout=30)
        check(r.status_code == 200 and f'class="user-{typ2} rated-user"' in r.text
              and f'rank-badge user-{typ2}' in r.text
              and f"<b>{s2}</b>/<b>{total_problems}</b>" in r.text
              and f"({pct2}%)" in r.text
              and f"<b>{c2}</b> contest" in r.text,
              f"trang user2 hiện danh hiệu {title2} + {s2}/{total_problems} ({pct2}%) + {c2} contest")
        check(all(old not in r.text for old in ("Tân binh", "Huyền thoại", "Kim cương", "Bạch kim")),
              "/user/view không còn các bậc danh hiệu cũ")

        r = stu2.get(BASE + "/user/view?id=1", timeout=30)
        check(r.status_code == 200 and 'class="user-admin rated-user"' in r.text
              and 'rank-badge user-admin' in r.text,
              "trang admin user1 hiện màu admin (maroon) + badge Admin")
        r = stu2.get(BASE + "/contest/standing?id=15", timeout=30)
        check(r.status_code == 200 and f'class="user-{typ2} rated-user"' in r.text,
              "BXH contest IOI 15 tô màu tên theo danh hiệu CodeFun")

        # Lịch nộp bài kiểu GitHub
        cur.execute("SELECT CURDATE() AS d")
        today = cur.fetchone()["d"]
        if isinstance(today, str):
            today = datetime.date.fromisoformat(today)
        week_start = today - datetime.timedelta(days=(today.weekday() + 1) % 7)
        cal_start = week_start - datetime.timedelta(weeks=52)
        cur.execute("""SELECT DATE(created_at) d, COUNT(*) c FROM solution
                       WHERE created_by=2 AND hidden=0
                         AND created_at >= %s AND created_at < %s
                       GROUP BY DATE(created_at)""",
                    (cal_start.isoformat() + " 00:00:00",
                     (today + datetime.timedelta(days=1)).isoformat() + " 00:00:00"))
        cal_rows = cur.fetchall()
        cal_total = sum(int(x["c"]) for x in cal_rows)
        r = stu2.get(BASE + "/user/view?id=2", timeout=30)
        check(r.status_code == 200, "GET /user/view?id=2 cho kiểm tra lịch -> 200")
        check("submission-calendar" in r.text and "calendar-grid" in r.text
              and "calendar-month" in r.text,
              "trang user2 có lịch nộp bài kiểu GitHub (lưới + nhãn tháng)")
        check(f"Tổng cộng <b>{cal_total}</b> bài nộp trong 12 tháng qua" in r.text,
              f"lịch hiện tổng cộng {cal_total} bài nộp")
        expected_days = (today - cal_start).days + 1
        check(len(re.findall(r'data-date="', r.text)) == expected_days,
              f"lịch có đủ {expected_days} ô ngày từ {cal_start} đến {today}")
        check("width: 739px" in r.text, "lưới lịch đúng 53 tuần")
        all_cells_ok = True
        for row in cal_rows:
            d = row["d"]
            if not isinstance(d, str):
                d = d.isoformat()
            c = int(row["c"])
            if c <= 0:
                lvl = 0
            elif c <= 2:
                lvl = 1
            elif c <= 5:
                lvl = 2
            elif c <= 9:
                lvl = 3
            else:
                lvl = 4
            pat = (rf'class="calendar-cell level-{lvl}"\s+data-date="{re.escape(d)}"\s+'
                   rf'data-count="{c}"\s+title="{c} bài nộp ngày ')
            if not re.search(pat, r.text):
                all_cells_ok = False
                print("    missing calendar cell:", d, c, lvl)
        check(all_cells_ok and bool(cal_rows),
              f"từng ô ngày khớp số bài nộp thật ({len(cal_rows)} ngày có bài nộp)")
        check(re.search(r'class="calendar-cell level-0"\s+data-date="[^"]+"\s+data-count="0"\s+'
                        r'title="0 bài nộp ngày ', r.text) is not None,
              "ngày không nộp bài có ô level-0 + tooltip 0 bài nộp")
        check("Ít" in r.text and "Nhiều" in r.text, "lịch có chú giải Ít → Nhiều")

        # ============ 7. SO SÁNH BÀI NỘP (ADMIN) ============
        r = adm.get(BASE + "/admin/solution/compare?a=251&b=253", timeout=30)
        check(r.status_code == 200 and "#251" in r.text and "#253" in r.text
              and "15/15" in r.text and "1/15" in r.text and "Subtask" in r.text,
              "admin so sánh 251 vs 253: hiện cả hai + pass_info + bảng subtask")
        r = stu2.get(BASE + "/admin/solution/compare?a=251&b=253", timeout=30)
        check(r.status_code == 403, f"học sinh vào trang so sánh -> 403 (thực tế {r.status_code})")
        r = adm.get(BASE + "/admin/solution/compare", timeout=30)
        check(r.status_code == 200 and "Nhập mã hai bài nộp" in r.text,
              "trang so sánh không tham số: hiện form hướng dẫn")

        # ============ 8. CHẶN KHÁCH ============
        for path in ("/", "/site/login", "/site/request-password-reset",
                     "/site/resend-verification-email"):
            r = guest.get(BASE + path, timeout=30, allow_redirects=False)
            check(r.status_code == 200, f"khách xem được {path} -> {r.status_code}")

        gated = [
            "/problem/index", "/p/1238", "/contest/index", "/contest/view?id=15",
            "/contest/standing?id=15", "/contest/standing2?id=15",
            "/solution/index", "/solution/result?id=1",
            "/rating/index", "/rating/problem", "/user/view?id=2", "/user/setting",
            "/discuss/update", "/discuss/view?id=1", "/wiki/index",
            "/homework/update", "/group/index", "/site/judge-status", "/site/about",
            "/site/contact", "/site/news?id=1", "/site/print", "/site/construction",
            "/admin", "/polygon", "/polygon/default/index", "/polygon/problem/index",
        ]
        for path in gated:
            r = guest.get(BASE + path, timeout=30, allow_redirects=False)
            loc = r.headers.get("Location", "")
            check(r.status_code in (302, 303) and "/site/login" in loc,
                  f"khách bị chặn {path} -> {r.status_code} {loc or '-'}")
        r = guest.get(BASE + "/page-khong-ton-tai-xyz", timeout=30, allow_redirects=False)
        check(r.status_code == 404, f"khách vào trang không tồn tại -> 404 (thực tế {r.status_code})")
        r = guest.get(BASE + "/robots.txt", timeout=30)
        check(r.status_code == 200 and "Disallow: /admin" in r.text,
              "robots.txt tĩnh vẫn truy cập được bởi khách")
        r = guest.post(BASE + "/discuss/view?id=1",
                       data={"Discuss[content]": "zz guest probe"}, timeout=30,
                       allow_redirects=False)
        check(r.status_code in (302, 303)
              and "/site/login" in r.headers.get("Location", ""),
              "khách POST thảo luận bị chặn bằng redirect login")

        # ============ dọn dẹp ============
        if not cleanup(cur, tmp, conn):
            ok = False
    finally:
        if not tmp.get("cleaned"):
            try:
                if not cleanup(cur, tmp, conn):
                    ok = False
            except Exception as e:
                print("  LỖI cleanup:", e)
                ok = False
        conn.close()
        for pth in sessions_files:
            try:
                os.remove(pth)
            except OSError:
                pass
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


def cleanup(cur, tmp, conn):
    if tmp.get("sols"):
        base = int(tmp.get("base_max") or 0)
        safe = [int(i) for i in tmp["sols"] if i and int(i) > base]
        if safe:
            ids = ",".join(str(i) for i in safe)
            cur.execute(f"DELETE FROM solution_info WHERE solution_id IN ({ids})")
            cur.execute(f"DELETE FROM solution WHERE id IN ({ids})")
    if tmp.get("shadow"):
        sid = int(tmp["shadow"])
        cur.execute("DELETE FROM contest_user WHERE contest_id=%s", (sid,))
        cur.execute("DELETE FROM contest_problem WHERE contest_id=%s", (sid,))
        cur.execute("DELETE FROM contest WHERE id=%s", (sid,))
        tmp["shadow"] = None
    if tmp.get("contest"):
        cid = int(tmp["contest"])
        cur.execute("DELETE FROM contest_user WHERE contest_id=%s", (cid,))
        cur.execute("DELETE FROM contest_problem WHERE contest_id=%s", (cid,))
        cur.execute("DELETE FROM contest WHERE id=%s", (cid,))
        tmp["contest"] = None
    for uid, rating in (tmp.get("ratings") or {}).items():
        cur.execute("UPDATE user SET rating=%s WHERE id=%s", (rating, uid))
    for pid, c in (tmp.get("problem_counters") or {}).items():
        cur.execute("UPDATE problem SET submit=%s, accepted=%s, solved=%s WHERE id=%s",
                    (c["submit"], c["accepted"], c["solved"], int(pid)))
    if tmp.get("solution_ai"):
        cur.execute("ALTER TABLE solution AUTO_INCREMENT = %s", (int(tmp["solution_ai"]),))
    else:
        cur.execute("SELECT COALESCE(MAX(id),0) mx FROM solution")
        cur.execute("ALTER TABLE solution AUTO_INCREMENT = %s", (int(cur.fetchone()["mx"]) + 1,))
    if tmp.get("contest_ai"):
        cur.execute("ALTER TABLE contest AUTO_INCREMENT = %s", (int(tmp["contest_ai"]),))
    cur.execute("SELECT COUNT(*) n, COALESCE(MAX(id),0) mx FROM solution")
    row = cur.fetchone()
    clean_ok = (int(row["n"]) == int(tmp.get("base_count", -1))
                and int(row["mx"]) == int(tmp.get("base_max", -1)))
    if clean_ok:
        print(f"  cleanup OK: solution về {row['n']}/{row['mx']}")
        tmp["cleaned"] = True
    else:
        print(f"  FAIL cleanup: solution {row['n']}/{row['mx']} khác baseline "
              f"{tmp.get('base_count')}/{tmp.get('base_max')}")
    return clean_ok


if __name__ == "__main__":
    sys.exit(main())

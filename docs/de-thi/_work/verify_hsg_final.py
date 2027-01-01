#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kiểm tra cuối: DB, dữ liệu test/config, trang contest và trang bài qua HTTP."""
import os
import re
import sys
import time
import pwd
import pymysql
import requests

BASE = "http://localhost"
DATA = "/home/judge/onlinejudge/judge/data"
SESS_DIR = "/var/lib/php/sessions"

CONTEST_EXPECT = {
    15: {
        "title": "[BDDTCL] HSG Hà Nội 2015–2017",
        "problems": [1238, 1239, 1240, 1241, 1242, 1243, 1244, 1245, 1234, 1235, 1236, 1237],
    },
    16: {
        "title": "[BDDTCL] HSG Hà Nội 2018–2022",
        "problems": list(range(1246, 1254)) + [1254, 1255, 1272, 1256] + list(range(1257, 1262)),
    },
    17: {
        "title": "[BDDTCL] HSG Hà Nội 2023–2024",
        "problems": list(range(1262, 1267)),
    },
    18: {
        "title": "[BDDTCL] HSG Hà Nội 2024–2026",
        "problems": [1273, 1274, 1275, 1276, 1277, 1267, 1268, 1269, 1270, 1271],
    },
}

YEAR_RANGES = [
    (1234, 1237, "2017"),
    (1238, 1241, "2015"),
    (1242, 1245, "2016"),
    (1246, 1249, "2018"),
    (1250, 1253, "2020"),
    (1254, 1256, "2021"),
    (1257, 1261, "2022"),
    (1262, 1266, "2023–2024"),
    (1267, 1271, "2025–2026"),
    (1272, 1272, "2021"),
    (1273, 1277, "2024–2025"),
]


def make_session(uid, auth_key):
    sid = f"clojver{uid}{int(time.time())}{os.getpid()}"
    path = os.path.join(SESS_DIR, "sess_" + sid)
    with open(path, "w", encoding="utf-8") as f:
        f.write(f'__flash|a:0:{{}}__id|i:{uid};__authKey|s:32:"{auth_key}";')
    pw = pwd.getpwnam("www-data")
    os.chown(path, pw.pw_uid, pw.pw_gid)
    os.chmod(path, 0o600)
    return sid, path


def main():
    ok = True

    def check(cond, msg):
        nonlocal ok
        print(("  OK   " if cond else "  FAIL ") + msg)
        if not cond:
            ok = False

    conn = pymysql.connect(host="localhost", user="oj_app", password="12345",
                           database="onlinejudge", charset="utf8mb4",
                           cursorclass=pymysql.cursors.DictCursor,
                           autocommit=True)
    cur = conn.cursor()
    cur.execute("SELECT * FROM problem WHERE id BETWEEN 1234 AND 1277 ORDER BY id")
    probs = cur.fetchall()
    check(len(probs) == 44, "đủ 44 bài HSG (1234..1277)")
    check(all(p["submit_limit"] == 5 for p in probs), "tất cả 44 bài có submit_limit=5")
    check(all(p["spj"] == 0 and p["status"] == 1 for p in probs), "spj=0, status=1")
    check(all(p["time_limit"] == 1 and p["memory_limit"] == 256 for p in probs), "time_limit=1s, memory=256MB")
    check(len({p["title"] for p in probs}) == 44, "tiêu đề 44 bài không trùng")
    for lo, hi, year in YEAR_RANGES:
        sub = [p for p in probs if lo <= p["id"] <= hi]
        check(len(sub) == hi - lo + 1 and all(year in p["title"] for p in sub),
              f"các bài {lo}..{hi} đều có năm {year} trong tiêu đề")
    check(all(p["sample_input"] and p["sample_output"] and p["description"] for p in probs),
          "bài nào cũng có đề, mẫu vào/ra")
    check(all("**Điều kiện**" in p["description"] for p in probs if p["id"] >= 1238),
          "40 bài mới có mục Điều kiện")
    cur.execute("SELECT id, source, tags FROM problem WHERE id BETWEEN 1272 AND 1277 ORDER BY id")
    added_meta = cur.fetchall()
    check([r["id"] for r in added_meta] == list(range(1272, 1278)), "có đủ 6 bài bổ sung 1272..1277")
    check(added_meta[0]["source"] == "HSG Hà Nội 2021"
          and added_meta[0]["tags"] == "[BDDTCL] HSG Hà Nội 2018–2022"
          and all(r["source"] == "HSG Hà Nội 2024–2025"
                  and r["tags"] == "[BDDTCL] HSG Hà Nội 2024–2026" for r in added_meta[1:]),
          "đúng nguồn/tag-contest cho 6 bài bổ sung")

    cur.execute("SELECT * FROM contest WHERE id BETWEEN 15 AND 18 ORDER BY id")
    contests = {c["id"]: c for c in cur.fetchall()}
    check(set(contests) == {15, 16, 17, 18}, "có đủ contest 15..18")
    all_pids = []
    contest_map = {}
    for cid, exp in CONTEST_EXPECT.items():
        c = contests.get(cid)
        check(c is not None and c["title"] == exp["title"], f"contest {cid}: tiêu đề đúng")
        check(c is not None and c["type"] == 5 and c["status"] == 1, f"contest {cid}: type=5 (IOI), status=1")
        cur.execute(
            "SELECT cp.num, cp.problem_id, p.title FROM contest_problem cp "
            "JOIN problem p ON p.id=cp.problem_id WHERE cp.contest_id=%s ORDER BY cp.num",
            (cid,),
        )
        rows = cur.fetchall()
        got_pids = [r["problem_id"] for r in rows]
        check(got_pids == exp["problems"], f"contest {cid}: đúng danh sách {len(exp['problems'])} bài")
        check([r["num"] for r in rows] == list(range(len(rows))), f"contest {cid}: num liên tiếp từ 0")
        contest_map[cid] = rows
        cur.execute("SELECT user_id FROM contest_user WHERE contest_id=%s ORDER BY user_id", (cid,))
        uids = [r["user_id"] for r in cur.fetchall()]
        check(uids == [1, 2, 3, 4], f"contest {cid}: gán user 1..4")
        all_pids.extend(got_pids)
    check(len(all_pids) == 44 and len(set(all_pids)) == 44, "44 bài không trùng giữa 4 contest")
    check(set(all_pids) == set(range(1234, 1278)), "dùng đủ 1234..1277, không thiếu/thừa")

    # File dữ liệu/config
    data_ok = True
    total_score_ok = True
    for p in probs:
        d = os.path.join(DATA, str(p["id"]))
        for i in range(15):
            if not (os.path.isfile(os.path.join(d, f"{i}.in")) and os.path.isfile(os.path.join(d, f"{i}.out"))):
                data_ok = False
        for fn in ("config", "fileio.conf"):
            if not os.path.isfile(os.path.join(d, fn)):
                data_ok = False
        score = 0
        try:
            with open(os.path.join(d, "config"), encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line:
                        m = re.match(r"^\[\d+(?:-\d+)?\]\s+(\d+)$", line)
                        if not m:
                            total_score_ok = False
                        else:
                            score += int(m.group(1))
        except OSError:
            total_score_ok = False
        if score != 100:
            total_score_ok = False
    check(data_ok, "mỗi bài có đủ 15 cặp .in/.out + config + fileio.conf")
    check(total_score_ok, "mọi config hợp lệ và tổng điểm = 100")

    # Trạng thái judge: giữ nguyên toàn bộ bài nộp (93 bài gốc + các bài nộp thật của học sinh),
    # bộ đếm problem phải khớp với số bài nộp thực tế
    cur.execute("SELECT COUNT(*) AS n FROM solution WHERE id <= 254")
    check(cur.fetchone()["n"] == 93, "93 bài nộp gốc (id<=254) được giữ nguyên")
    cur.execute("SELECT COUNT(*) AS n FROM solution_info si LEFT JOIN solution s ON s.id=si.solution_id WHERE s.id IS NULL")
    check(cur.fetchone()["n"] == 0, "không có solution_info mồ côi")
    cur.execute(
        "SELECT p.id, p.submit, p.accepted, "
        "(SELECT COUNT(*) FROM solution s WHERE s.problem_id=p.id AND s.hidden=0) AS cnt, "
        "(SELECT COUNT(*) FROM solution s WHERE s.problem_id=p.id AND s.hidden=0 AND s.result=4) AS acc "
        "FROM problem p WHERE p.id BETWEEN 1234 AND 1277"
    )
    bad = [r for r in cur.fetchall() if r["submit"] != r["cnt"] or r["accepted"] != r["acc"]]
    check(not bad, f"bộ đếm 44 bài khớp số bài nộp thực tế (lệch: {bad})")
    cur.execute("SELECT COUNT(*) AS n, MAX(id) AS mx FROM solution")
    s = cur.fetchone()
    print(f"    (tham khảo: tổng {s['n']} bài nộp, max id {s['mx']} — gồm các bài nộp thật của học sinh)")

    # HTTP
    cur.execute("SELECT auth_key FROM user WHERE id=2")
    auth = cur.fetchone()["auth_key"]
    sid, spath = make_session(2, auth)
    cookies = {"PHPSESSID": sid}
    try:
        for cid in (15, 16, 17, 18):
            r = requests.get(BASE + f"/contest/view?id={cid}", cookies=cookies, timeout=30)
            check(r.status_code == 200 and CONTEST_EXPECT[cid]["title"] in r.text,
                  f"HTTP contest/view?id={cid} 200 + tiêu đề")
        # Kiểm tra tất cả trang bài trong contest
        pages_ok = 0
        for cid, rows in contest_map.items():
            for row in rows:
                r = requests.get(BASE + f"/contest/problem?id={cid}&pid={row['num']}", cookies=cookies, timeout=30)
                if r.status_code == 200 and row["title"] in r.text:
                    pages_ok += 1
                else:
                    print(f"    BAD page cid={cid} num={row['num']} pid={row['problem_id']} status={r.status_code}")
        check(pages_ok == 44, "cả 44 trang bài trong contest đều 200 và đúng tiêu đề")
        r = requests.get(BASE + "/contest/problem?id=15&pid=0", cookies=cookies, timeout=30)
        check(r.status_code == 200 and "Bài 1. Phương trình (2015)" in r.text, "trang bài mới 1238 đúng tiêu đề")
        check("Lượt nộp bài: đã dùng <strong>0/5</strong>" in r.text, "trang contest 15 hiển thị 0/5 lượt")
        check("CAU1.INP" in r.text and "CAU1.OUT" in r.text, "đề hiển thị đúng tên tệp CAU1.INP/OUT")
        # Bài 1234 (contest 15, num 8): các lần nộp cũ của user2 vẫn được tính vào giới hạn 5
        cur.execute("SELECT COUNT(*) AS n FROM solution WHERE problem_id=1234 AND created_by=2 AND hidden=0")
        used1234 = cur.fetchone()["n"]
        r_old = requests.get(BASE + "/contest/problem?id=15&pid=8", cookies=cookies, timeout=30)
        check(r_old.status_code == 200 and "Bài 1. Đếm số (2017)" in r_old.text
              and f"Lượt nộp bài: đã dùng <strong>{used1234}/5</strong>" in r_old.text,
              f"bài 1234: user2 thấy {used1234}/5 lượt (tính cả các lần nộp cũ)")
        # Bài 1275 (contest 18, num 2): bài nộp mới của học sinh cũng được tính
        cur.execute("SELECT COUNT(*) AS n FROM solution WHERE problem_id=1275 AND created_by=2 AND hidden=0")
        used1275 = cur.fetchone()["n"]
        r_new = requests.get(BASE + "/contest/problem?id=18&pid=2", cookies=cookies, timeout=30)
        check(r_new.status_code == 200
              and f"Lượt nộp bài: đã dùng <strong>{used1275}/5</strong>" in r_new.text,
              f"bài 1275: user2 thấy {used1275}/5 lượt (tính cả bài nộp của học sinh)")
        r2 = requests.get(BASE + "/problem/view?id=1238", cookies=cookies, timeout=30)
        check(r2.status_code == 200 and "Bài 1. Phương trình (2015)" in r2.text,
              "trang problem/view?id=1238 200 + tiêu đề")
        check("Lượt nộp bài: đã dùng <strong>0/5</strong>" in r2.text,
              "trang problem riêng hiển thị 0/5 lượt")
        # Kiểm tra các bài bổ sung mới
        r = requests.get(BASE + "/contest/problem?id=16&pid=10", cookies=cookies, timeout=30)
        check(r.status_code == 200 and "Bài 3. Xóa dòng – DELROW (2021)" in r.text
              and "DELROW.INP" in r.text and "DELROW.OUT" in r.text
              and "Lượt nộp bài: đã dùng <strong>0/5</strong>" in r.text,
              "trang DELROW (2021) đúng tiêu đề, tệp và hiển thị 0/5 lượt")
        r = requests.get(BASE + "/contest/problem?id=18&pid=4", cookies=cookies, timeout=30)
        check(r.status_code == 200 and "Bài 5. Mua hàng (2024–2025)" in r.text
              and "MUAHANG.INP" in r.text and "MUAHANG.OUT" in r.text
              and "Lượt nộp bài: đã dùng <strong>0/5</strong>" in r.text,
              "trang Mua hàng (2024–2025) đúng tiêu đề, tệp và hiển thị 0/5 lượt")
        r = requests.get(BASE + "/contest/problem?id=18&pid=0", cookies=cookies, timeout=30)
        check(r.status_code == 200 and "Bài 1. Cắt hình (2024–2025)" in r.text
              and "CATHINH.INP" in r.text and "CATHINH.OUT" in r.text,
              "trang Cắt hình (2024–2025) đúng tiêu đề và tệp")
    finally:
        try:
            os.remove(spath)
        except OSError:
            pass
    conn.close()
    print("VERIFY RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

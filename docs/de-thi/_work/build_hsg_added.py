#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bổ sung 6 bài mới (DELROW 2021 + 5 bài 2024–2025), cập nhật contest 16 và 18."""
import os
import subprocess
import sys
import pymysql

WORK = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, WORK)
from hsg_meta import PROBLEMS
from hsg_solvers import SOLVERS

BASE = "/home/judge/onlinejudge/judge/data"
FIRST_ADD = 1272  # PROBLEMS[34] -> 1272 ... PROBLEMS[39] -> 1277
START = "2026-12-11 00:00:00"
END = "2027-05-31 23:59:59"

ADDED = PROBLEMS[34:]
assert len(ADDED) == 6 and len(PROBLEMS) == 40

CONTEST16_DESC = (
    "**Kỳ thi học sinh giỏi Tin học cấp Thành phố Hà Nội – tuyển tập 2018–2022**\n\n"
    "Bộ đề tổng hợp gồm các bài của năm 2018, 2020, 2021 và 2022. Tài liệu nguồn không có đề năm 2019; "
    "phần năm 2021 gồm đủ 4 bài: MAXPRO, VOTE, DELROW và ITABLE.\n\n"
    "Mỗi bài được nộp tối đa **3 lần** và có nhóm test theo đúng ràng buộc từng phần của đề. "
    "Các em đăng ký tham gia rồi bấm vào từng bài để làm. Chúc các em học tốt!"
)
CONTEST18_TITLE = "[BDDTCL] HSG Hà Nội 2024–2026"
CONTEST18_DESC = (
    "**Kỳ thi học sinh giỏi Tin học cấp Thành phố Hà Nội – tuyển tập 2024–2026**\n\n"
    "Bộ đề gồm 10 bài của hai năm học: 2024–2025 (Cắt hình, Mạch DNA, Dây đèn, Trò chơi, Mua hàng) "
    "và 2025–2026 (Chợ xuân, Cân bằng, Khoảng cách, Xóa đoạn, Bắn súng). Các bài đều nhập xuất tệp theo đúng đề "
    "và được chia nhóm test bám sát ràng buộc, trọng số điểm của đề.\n\n"
    "Mỗi bài được nộp tối đa **3 lần**. Các em đăng ký tham gia rồi bấm vào từng bài để làm. Chúc các em học tốt!"
)
C16_PROBLEMS = list(range(1246, 1254)) + [1254, 1255, 1272, 1256] + list(range(1257, 1262))
C18_PROBLEMS = [1273, 1274, 1275, 1276, 1277, 1267, 1268, 1269, 1270, 1271]


def php_serialize_list(items):
    parts = []
    for i, s in enumerate(items):
        if not s.endswith("\n"):
            s += "\n"
        b = s.encode("utf-8")
        parts.append(f'i:{i};s:{len(b)}:"{s}";')
    return f"a:{len(items)}:{{" + "".join(parts) + "}"


def check_data():
    missing = []
    for idx, m in enumerate(ADDED):
        pid = FIRST_ADD + idx
        d = os.path.join(BASE, str(pid))
        for name in ["0.in", "0.out", "14.in", "14.out", "config", "fileio.conf"]:
            if not os.path.isfile(os.path.join(d, name)):
                missing.append((pid, name))
    if missing:
        raise SystemExit(f"Thiếu dữ liệu, hãy chạy gen_hsg_data.py trước: {missing[:5]}")


def main():
    check_data()
    conn = pymysql.connect(host="localhost", user="oj_app", password="12345",
                           database="onlinejudge", charset="utf8mb4",
                           autocommit=False)
    try:
        with conn.cursor() as cur:
            for idx, m in enumerate(ADDED):
                pid = FIRST_ADD + idx
                slug = m["slug"]
                for sin, sout in m["samples"]:
                    got = SOLVERS[slug](sin if sin.endswith("\n") else sin + "\n")
                    exp = sout if sout.endswith("\n") else sout + "\n"
                    if got != exp:
                        raise SystemExit(f"sample mismatch {slug}: {got!r} != {exp!r}")
                sample_in = php_serialize_list([x[0] for x in m["samples"]])
                sample_out = php_serialize_list([x[1] for x in m["samples"]])
                desc_full = m["desc"] + "\n\n**Điều kiện**\n\n" + m["constraints"]
                tag = "hsg" + m["year"].replace("–", "_")
                source = f"HSG Hà Nội {m['year']}"
                sql = (
                    "INSERT INTO problem (id,title,description,input,output,sample_input,sample_output,"
                    "spj,hint,source,time_limit,memory_limit,submit_limit,status,accepted,submit,solved,tags,"
                    "created_at,created_by,updated_at) VALUES "
                    "(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,0,0,0,%s,NOW(),%s,NOW()) "
                    "ON DUPLICATE KEY UPDATE title=VALUES(title),description=VALUES(description),"
                    "input=VALUES(input),output=VALUES(output),sample_input=VALUES(sample_input),"
                    "sample_output=VALUES(sample_output),spj=VALUES(spj),hint=VALUES(hint),source=VALUES(source),"
                    "time_limit=VALUES(time_limit),memory_limit=VALUES(memory_limit),submit_limit=VALUES(submit_limit),"
                    "status=VALUES(status),tags=VALUES(tags),updated_at=NOW()"
                )
                cur.execute(sql, (
                    pid, m["title"], desc_full, m["inp"], m["out"], sample_in, sample_out,
                    0, "", source, 1, 256, 5, 1, tag, 1,
                ))

            # Contest 16: thêm DELROW đúng thứ tự 2021
            cur.execute("UPDATE contest SET description=%s WHERE id=16", (CONTEST16_DESC,))
            cur.execute("DELETE FROM contest_problem WHERE contest_id=16")
            for num, pid in enumerate(C16_PROBLEMS):
                cur.execute("INSERT INTO contest_problem (problem_id,contest_id,num) VALUES (%s,16,%s)", (pid, num))

            # Contest 18: gộp 2024–2025 + 2025–2026
            cur.execute(
                "UPDATE contest SET title=%s, description=%s, start_time=%s, end_time=%s, status=1, "
                "type=5, group_id=0, scenario=0 WHERE id=18",
                (CONTEST18_TITLE, CONTEST18_DESC, START, END),
            )
            cur.execute("DELETE FROM contest_problem WHERE contest_id=18")
            for num, pid in enumerate(C18_PROBLEMS):
                cur.execute("INSERT INTO contest_problem (problem_id,contest_id,num) VALUES (%s,18,%s)", (pid, num))

            for cid in (16, 18):
                cur.execute("SELECT user_id FROM contest_user WHERE contest_id=%s", (cid,))
                existing = {r[0] for r in cur.fetchall()}
                for uid in (1, 2, 3, 4):
                    if uid not in existing:
                        cur.execute("INSERT INTO contest_user (user_id,contest_id) VALUES (%s,%s)", (uid, cid))
        conn.commit()
        print("DB committed")

        with conn.cursor() as cur:
            cur.execute("SELECT COUNT(*) FROM problem WHERE id BETWEEN 1234 AND 1277 AND submit_limit=5")
            print("problems 1234..1277 with limit 5:", cur.fetchone()[0])
            cur.execute("SELECT id,title,source,tags,submit_limit FROM problem WHERE id BETWEEN 1272 AND 1277 ORDER BY id")
            for r in cur.fetchall():
                print(" ", r)
            for cid in (15, 16, 17, 18):
                cur.execute("SELECT c.title,c.type,c.status,COUNT(cp.id) FROM contest c "
                            "LEFT JOIN contest_problem cp ON cp.contest_id=c.id WHERE c.id=%s GROUP BY c.id", (cid,))
                print("contest:", cur.fetchone())
            cur.execute("SELECT p.id,p.title FROM contest_problem cp JOIN problem p ON p.id=cp.problem_id "
                        "WHERE cp.contest_id=16 ORDER BY cp.num")
            print("c16:", [r[0] for r in cur.fetchall()])
            cur.execute("SELECT p.id,p.title FROM contest_problem cp JOIN problem p ON p.id=cp.problem_id "
                        "WHERE cp.contest_id=18 ORDER BY cp.num")
            print("c18:", [r[0] for r in cur.fetchall()])
    finally:
        conn.close()

    r = subprocess.run(["php", "/home/judge/onlinejudge/yii", "cache/flush-all"],
                       cwd="/home/judge/onlinejudge", capture_output=True, text=True, timeout=60)
    print("cache flush:", r.returncode, r.stdout.strip()[-120:])
    print("DONE")


if __name__ == "__main__":
    main()

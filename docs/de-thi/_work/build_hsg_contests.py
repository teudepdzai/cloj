#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dung 4 contest HSG Ha Noi (15..18), them 34 bai moi 1238..1271, tai su dung 2017."""
import os
import subprocess
import sys
import pymysql

WORK = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, WORK)

from hsg_meta import PROBLEMS, C_30_30_40
from hsg_solvers import SOLVERS

BASE = "/home/judge/onlinejudge/judge/data"
FIRST_ID = 1238
START = "2026-12-11 00:00:00"
END = "2027-05-31 23:59:59"

CONTEST_2017 = [
    (1234, "Bài 1. Đếm số (2017)"),
    (1235, "Bài 2. Siêu thị (2017)"),
    (1236, "Bài 3. Biến đổi xâu (2017)"),
    (1237, "Bài 4. Xây dựng đường băng (2017)"),
]

CONTESTS = [
    {
        "id": 15,
        "title": "[BDDTCL] HSG Hà Nội 2015–2017",
        "description": (
            "**Kỳ thi học sinh giỏi Tin học cấp Thành phố Hà Nội – tuyển tập 2015–2017**\n\n"
            "Bộ đề gồm 12 bài của ba năm 2015, 2016 và 2017 (mỗi năm 4 bài), nhập xuất tệp theo đúng đề. "
            "Các bài đều được chia nhóm test nhỏ – vừa – lớn để các em có thể giành điểm từng phần.\n\n"
            "Mỗi bài được nộp tối đa **3 lần**. Các em đăng ký tham gia rồi bấm vào từng bài để làm. Chúc các em học tốt!"
        ),
        "problems": [1238, 1239, 1240, 1241, 1242, 1243, 1244, 1245, 1234, 1235, 1236, 1237],
    },
    {
        "id": 16,
        "title": "[BDDTCL] HSG Hà Nội 2018–2022",
        "description": (
            "**Kỳ thi học sinh giỏi Tin học cấp Thành phố Hà Nội – tuyển tập 2018–2022**\n\n"
            "Bộ đề tổng hợp gồm các bài của năm 2018, 2020, 2021 và 2022. Tài liệu nguồn không có đề năm 2019; "
            "phần năm 2021 trong nguồn gồm 3 bài: MAXPRO, VOTE và ITABLE.\n\n"
            "Mỗi bài được nộp tối đa **3 lần** và có nhóm test theo đúng ràng buộc từng phần của đề. "
            "Các em đăng ký tham gia rồi bấm vào từng bài để làm. Chúc các em học tốt!"
        ),
        "problems": list(range(1246, 1262)),
    },
    {
        "id": 17,
        "title": "[BDDTCL] HSG Hà Nội 2023–2024",
        "description": (
            "**Kỳ thi học sinh giỏi Tin học cấp Thành phố Hà Nội – năm học 2023–2024**\n\n"
            "Bộ đề gồm 5 bài: Hóa học, Ước chung, Trò chơi, Robot và Đoạn tốt, nhập xuất tệp theo đúng đề. "
            "Các bài được chia nhóm test bám sát ràng buộc và trọng số điểm của đề.\n\n"
            "Mỗi bài được nộp tối đa **3 lần**. Các em đăng ký tham gia rồi bấm vào từng bài để làm. Chúc các em học tốt!"
        ),
        "problems": list(range(1262, 1267)),
    },
    {
        "id": 18,
        "title": "[BDDTCL] HSG Hà Nội 2025–2026",
        "description": (
            "**Kỳ thi học sinh giỏi Tin học cấp Thành phố Hà Nội – năm học 2025–2026**\n\n"
            "Bộ đề gồm 5 bài: Chợ xuân, Cân bằng, Khoảng cách, Xóa đoạn và Bắn súng, nhập xuất tệp theo đúng đề. "
            "Các bài được chia nhóm test bám sát ràng buộc và trọng số điểm của đề.\n\n"
            "Mỗi bài được nộp tối đa **3 lần**. Các em đăng ký tham gia rồi bấm vào từng bài để làm. Chúc các em học tốt!"
        ),
        "problems": list(range(1267, 1272)),
    },
]


def php_serialize_list(items):
    parts = []
    for i, s in enumerate(items):
        if not s.endswith("\n"):
            s += "\n"
        b = s.encode("utf-8")
        parts.append(f'i:{i};s:{len(b)}:"{s}";')
    return f"a:{len(items)}:{{" + "".join(parts) + "}"


def ensure_2017_configs():
    for pid, _ in CONTEST_2017:
        d = os.path.join(BASE, str(pid))
        if not os.path.isdir(d):
            raise SystemExit(f"missing data dir for 2017 problem {pid}")
        with open(os.path.join(d, "config"), "w", encoding="utf-8", newline="\n") as f:
            f.write(C_30_30_40)
        os.chmod(os.path.join(d, "config"), 0o644)
    print("updated config for 2017 problems 1234..1237")


def check_new_data():
    missing = []
    for idx, meta in enumerate(PROBLEMS):
        pid = FIRST_ID + idx
        d = os.path.join(BASE, str(pid))
        files = ["0.in", "0.out", "14.in", "14.out", "fileio.conf", "config"]
        for name in files:
            if not os.path.isfile(os.path.join(d, name)):
                missing.append((pid, name))
        if missing:
            break
    if missing:
        print("missing data, running gen_hsg_data.py ...", missing[:2])
        subprocess.run(["pypy3", os.path.join(WORK, "gen_hsg_data.py")], check=True)


def insert_db():
    conn = pymysql.connect(host="localhost", user="oj_app", password="12345",
                           database="onlinejudge", charset="utf8mb4",
                           autocommit=False)
    try:
        with conn.cursor() as cur:
            # 1) 2017 problems: add year suffix + set submit_limit=5
            for pid, title in CONTEST_2017:
                cur.execute(
                    "UPDATE problem SET title=%s, submit_limit=5, "
                    "tags=IF(tags IS NULL OR tags='', 'hsg2017', IF(FIND_IN_SET('hsg2017', REPLACE(tags,';',','))>0, tags, CONCAT(tags,';hsg2017'))) "
                    "WHERE id=%s",
                    (title, pid),
                )

            # 2) insert/update 34 new problems
            for idx, m in enumerate(PROBLEMS):
                pid = FIRST_ID + idx
                slug = m["slug"]
                for sin, sout in m["samples"]:
                    got = SOLVERS[slug](sin if sin.endswith("\n") else sin + "\n")
                    exp = sout if sout.endswith("\n") else sout + "\n"
                    if got != exp:
                        raise SystemExit(f"sample mismatch {slug}: {got!r} != {exp!r}")
                sample_in = php_serialize_list([x[0] for x in m["samples"]])
                sample_out = php_serialize_list([x[1] for x in m["samples"]])
                desc_full = m["desc"] + "\n\n**Điều kiện**\n\n" + m["constraints"]
                year = m["year"]
                tag = "hsg" + year.replace("–", "_")
                source = f"HSG Hà Nội {year}"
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

            # 3) contests 15..18
            for c in CONTESTS:
                cid = c["id"]
                cur.execute("SELECT id FROM contest WHERE id=%s", (cid,))
                if cur.fetchone() is None:
                    cur.execute(
                        "INSERT INTO contest (id,title,start_time,end_time,lock_board_time,status,editorial,"
                        "description,type,group_id,scenario,created_by) VALUES (%s,%s,%s,%s,NULL,%s,%s,%s,%s,%s,%s,%s)",
                        (cid, c["title"], START, END, 1, "", c["description"], 5, 0, 0, 1),
                    )
                else:
                    cur.execute(
                        "UPDATE contest SET title=%s,start_time=%s,end_time=%s,status=%s,editorial=%s,"
                        "description=%s,type=%s,group_id=%s,scenario=%s WHERE id=%s",
                        (c["title"], START, END, 1, "", c["description"], 5, 0, 0, cid),
                    )
                cur.execute("DELETE FROM contest_problem WHERE contest_id=%s", (cid,))
                for num, pid in enumerate(c["problems"]):
                    cur.execute(
                        "INSERT INTO contest_problem (problem_id,contest_id,num) VALUES (%s,%s,%s)",
                        (pid, cid, num),
                    )
                cur.execute("DELETE FROM contest_user WHERE contest_id=%s", (cid,))
                for uid in (1, 2, 3, 4):
                    cur.execute(
                        "INSERT INTO contest_user (user_id,contest_id) VALUES (%s,%s)",
                        (uid, cid),
                    )
        conn.commit()
        print("DB committed")

        with conn.cursor() as cur:
            cur.execute("SELECT COUNT(*) FROM problem WHERE id BETWEEN 1234 AND 1271 AND submit_limit=5")
            print("problems with limit 5 (1234..1271):", cur.fetchone()[0])
            cur.execute("SELECT id,title,source,tags,submit_limit FROM problem WHERE id BETWEEN 1234 AND 1271 ORDER BY id")
            for r in cur.fetchall():
                print(r[0], r[1], "|", r[2], "|", r[3], "|", r[4])
            for c in CONTESTS:
                cid = c["id"]
                cur.execute("SELECT c.id,c.title,c.type,c.status,COUNT(cp.id) FROM contest c "
                            "LEFT JOIN contest_problem cp ON cp.contest_id=c.id WHERE c.id=%s GROUP BY c.id", (cid,))
                print("contest:", cur.fetchone())
                cur.execute("SELECT cp.num,p.id,p.title FROM contest_problem cp JOIN problem p ON p.id=cp.problem_id "
                            "WHERE cp.contest_id=%s ORDER BY cp.num", (cid,))
                rows = cur.fetchall()
                print("   ", [(r[0], r[1]) for r in rows])
    finally:
        conn.close()


def clear_cache():
    try:
        r = subprocess.run(["php", "/home/judge/onlinejudge/yii", "cache/flush-all"],
                           cwd="/home/judge/onlinejudge", capture_output=True, text=True, timeout=60)
        print("cache:", r.returncode, r.stdout.strip()[-200:], r.stderr.strip()[-200:])
    except Exception as e:
        print("cache clear warning:", e)


def main():
    ensure_2017_configs()
    check_new_data()
    insert_db()
    clear_cache()
    print("DONE")


if __name__ == "__main__":
    main()

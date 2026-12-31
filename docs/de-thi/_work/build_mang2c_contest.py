#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tao contest [BDDTCL] Mang 2 chieu (11 bai, moi bai 15 test) cho OJ CLOJ."""
import os
import pymysql
import subprocess
import sys

WORK = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, WORK)

from mang2c_meta import PROBLEMS
from mang2c_gen import GENERATORS
from mang2c_solvers import SOLVERS

BASE = "/home/judge/onlinejudge/judge/data"
FIRST_ID = 1223
CONTEST_ID = 13
CONTEST_TITLE = "[BDDTCL] Mảng 2 chiều"
SOURCE = "Chuyên đề mảng 2 chiều"
TAGS = "mang2c"


def php_serialize_list(items):
    parts = []
    for i, s in enumerate(items):
        if not s.endswith("\n"):
            s += "\n"
        b = s.encode("utf-8")
        parts.append(f'i:{i};s:{len(b)}:"{s}";')
    return f"a:{len(items)}:{{" + "".join(parts) + "}"


def build_data():
    for idx, meta in enumerate(PROBLEMS):
        pid = FIRST_ID + idx
        solver = SOLVERS[meta["slug"]]
        for sin, sout in meta["samples"]:
            got = solver(sin if sin.endswith("\n") else sin + "\n")
            exp = sout if sout.endswith("\n") else sout + "\n"
            if got != exp:
                raise SystemExit(f"sample mismatch {meta['slug']}: {got!r} != {exp!r}")
        tests = GENERATORS[meta["slug"]]()
        if len(tests) != 15:
            raise SystemExit(f"{meta['slug']}: {len(tests)} tests, need 15")
        d = os.path.join(BASE, str(pid))
        if os.path.isdir(d):
            for name in os.listdir(d):
                p = os.path.join(d, name)
                if os.path.isfile(p):
                    os.remove(p)
        os.makedirs(d, exist_ok=True)
        os.chmod(d, 0o755)
        for i, tin in enumerate(tests):
            if not tin.endswith("\n"):
                tin += "\n"
            tout = solver(tin)
            with open(os.path.join(d, f"{i}.in"), "w", encoding="utf-8", newline="\n") as f:
                f.write(tin)
            with open(os.path.join(d, f"{i}.out"), "w", encoding="utf-8", newline="\n") as f:
                f.write(tout)
            os.chmod(os.path.join(d, f"{i}.in"), 0o644)
            os.chmod(os.path.join(d, f"{i}.out"), 0o644)
        if meta.get("infile"):
            with open(os.path.join(d, "fileio.conf"), "w", encoding="utf-8", newline="\n") as f:
                f.write(f"input={meta['infile']}\noutput={meta['outfile']}\n")
            os.chmod(os.path.join(d, "fileio.conf"), 0o644)
        meta["_pid"] = pid
        print(f"built data {pid} {meta['slug']}: 15 tests, max_in={max(len(t) for t in tests)}, "
              f"tl={meta['time_limit']}, fileio={meta.get('infile', '-')}")


def insert_db():
    conn = pymysql.connect(host="localhost", user="oj_app", password="12345",
                           database="onlinejudge", charset="utf8mb4",
                           autocommit=True)
    try:
        with conn.cursor() as cur:
            desc = (
                "Tuyển tập **11 bài luyện mảng hai chiều** dành cho học sinh THCS Cát Linh.\n\n"
                "Nội dung gồm đổi chỗ dòng, xử lý bảng kết quả bóng đá, tam giác Pascal, tìm max/min "
                "theo cột, tổng và max theo dòng, ma trận con lớn nhất, điểm yên ngựa, lát gạch, "
                "ma trận đối xứng, bàn cờ Carô và hình chữ nhật có tổng lớn nhất.\n\n"
                "Các em đăng ký tham gia rồi bấm vào từng bài để làm. Chúc các em học tốt!"
            )
            cur.execute("SELECT id FROM contest WHERE id=%s", (CONTEST_ID,))
            if cur.fetchone() is None:
                cur.execute(
                    "INSERT INTO contest (id,title,start_time,end_time,lock_board_time,status,editorial,"
                    "description,type,group_id,scenario,created_by) VALUES (%s,%s,%s,%s,NULL,%s,%s,%s,%s,%s,%s,%s)",
                    (CONTEST_ID, CONTEST_TITLE, "2026-12-11 00:00:00", "2027-05-31 23:59:59",
                     1, "", desc, 3, 0, 0, 1),
                )
            else:
                cur.execute(
                    "UPDATE contest SET title=%s,start_time=%s,end_time=%s,status=%s,editorial=%s,"
                    "description=%s,type=%s,group_id=%s,scenario=%s WHERE id=%s",
                    (CONTEST_TITLE, "2026-12-11 00:00:00", "2027-05-31 23:59:59",
                     1, "", desc, 3, 0, 0, CONTEST_ID),
                )

            for idx, m in enumerate(PROBLEMS):
                pid = m["_pid"]
                sample_in = php_serialize_list([x[0] for x in m["samples"]])
                sample_out = php_serialize_list([x[1] for x in m["samples"]])
                desc_full = m["desc"] + "\n\n**Điều kiện**\n\n" + m["constraints"]
                sql = (
                    "INSERT INTO problem (id,title,description,input,output,sample_input,sample_output,"
                    "spj,hint,source,time_limit,memory_limit,status,accepted,submit,solved,tags,"
                    "created_at,created_by,updated_at) VALUES "
                    "(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,0,0,0,%s,NOW(),%s,NOW()) "
                    "ON DUPLICATE KEY UPDATE title=VALUES(title),description=VALUES(description),"
                    "input=VALUES(input),output=VALUES(output),sample_input=VALUES(sample_input),"
                    "sample_output=VALUES(sample_output),spj=VALUES(spj),hint=VALUES(hint),"
                    "source=VALUES(source),time_limit=VALUES(time_limit),memory_limit=VALUES(memory_limit),"
                    "status=VALUES(status),tags=VALUES(tags),updated_at=NOW()"
                )
                cur.execute(sql, (
                    pid, m["title"], desc_full, m["inp"], m["out"], sample_in, sample_out,
                    0, "", SOURCE, m["time_limit"], 256, 1, TAGS, 1,
                ))

            cur.execute("DELETE FROM contest_problem WHERE contest_id=%s", (CONTEST_ID,))
            for num, m in enumerate(PROBLEMS):
                cur.execute(
                    "INSERT INTO contest_problem (problem_id,contest_id,num) VALUES (%s,%s,%s)",
                    (m["_pid"], CONTEST_ID, num),
                )

            cur.execute("DELETE FROM contest_user WHERE contest_id=%s", (CONTEST_ID,))
            for uid in (1, 2, 3, 4):
                cur.execute(
                    "INSERT INTO contest_user (user_id,contest_id) VALUES (%s,%s)",
                    (uid, CONTEST_ID),
                )

            cur.execute("SELECT id,title,spj,status,time_limit FROM problem WHERE id BETWEEN %s AND %s ORDER BY id",
                        (FIRST_ID, FIRST_ID + len(PROBLEMS) - 1))
            print("DB problems:")
            for r in cur.fetchall():
                print(" ", r)
            cur.execute("SELECT c.id,c.title,c.type,c.status,COUNT(cp.id) FROM contest c "
                        "LEFT JOIN contest_problem cp ON cp.contest_id=c.id WHERE c.id=%s GROUP BY c.id",
                        (CONTEST_ID,))
            print("contest:", cur.fetchone())
            cur.execute("SELECT user_id FROM contest_user WHERE contest_id=%s ORDER BY user_id",
                        (CONTEST_ID,))
            print("contest users:", [r[0] for r in cur.fetchall()])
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
    build_data()
    insert_db()
    clear_cache()
    print("DONE")


if __name__ == "__main__":
    main()

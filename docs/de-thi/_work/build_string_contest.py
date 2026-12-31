#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build 20 bai contest xau: sinh data, insert DB, tao contest."""
import json
import os
import pymysql
import shutil
import subprocess
import sys

WORK = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, WORK)

import string_meta_1, string_meta_2, string_meta_3, string_meta_4
import string_gen_a, string_gen_b
from string_solvers import SOLVERS

BASE = "/home/judge/onlinejudge/judge/data"
FIRST_ID = 1197
CONTEST_ID = 11
CONTEST_TITLE = "[BKLR] Contest xâu"
SOURCE = "Bí kíp luyện rồng – Contest xâu"
TAGS = "BKLR;xau"

SPJ_CODE = r'''#!/usr/bin/python3
# -*- coding: utf-8 -*-
import sys
from collections import Counter

def main():
    infile, userfile = sys.argv[1], sys.argv[2]
    lines = open(infile, encoding="utf-8").read().strip().splitlines()
    k = int(lines[0].strip())
    s = lines[1].strip()
    cnt = Counter(s)
    solvable = all(v % k == 0 for v in cnt.values())
    try:
        out = open(userfile, encoding="utf-8").read().split()
    except Exception:
        out = []
    if len(out) != 1:
        print("Output must contain exactly one token")
        return 1
    ans = out[0]
    if not solvable:
        if ans == "-1":
            return 0
        print("Expected -1")
        return 1
    if ans == "-1":
        print("Answer exists but got -1")
        return 1
    if len(ans) != len(s) or Counter(ans) != cnt:
        print("Not a rearrangement of S")
        return 1
    if len(ans) % k != 0:
        print("Length not divisible by k")
        return 1
    block = ans[:len(ans) // k]
    if block * k != ans:
        print("Not a k-string")
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(main())
'''


def php_serialize_list(items):
    parts = []
    for i, s in enumerate(items):
        if not s.endswith("\n"):
            s += "\n"
        b = s.encode("utf-8")
        parts.append(f'i:{i};s:{len(b)}:"{s}";')
    return f"a:{len(items)}:{{" + "".join(parts) + "}"


def load_meta():
    metas = (string_meta_1.PROBLEMS + string_meta_2.PROBLEMS +
             string_meta_3.PROBLEMS + string_meta_4.PROBLEMS)
    assert len(metas) == 20, len(metas)
    gens = dict(string_gen_a.GENERATORS_A)
    gens.update(string_gen_b.GENERATORS_B)
    return metas, gens


def build_data(metas, gens):
    for idx, meta in enumerate(metas):
        pid = FIRST_ID + idx
        slug = meta["slug"]
        solver = SOLVERS[slug]
        # validate samples
        for sin, sout in meta["samples"]:
            got = solver(sin if sin.endswith("\n") else sin + "\n")
            exp = sout if sout.endswith("\n") else sout + "\n"
            if got != exp:
                raise SystemExit(f"sample mismatch {slug}: {sin!r} -> {got!r} != {exp!r}")
        tests = gens[idx]()
        if len(tests) != 15:
            raise SystemExit(f"{slug}: {len(tests)} tests, need 15")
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
        with open(os.path.join(d, "fileio.conf"), "w", encoding="utf-8") as f:
            f.write(f'input={meta["infile"]}\noutput={meta["outfile"]}\n')
        os.chmod(os.path.join(d, "fileio.conf"), 0o644)
        spj = 1 if slug == "kstring" else 0
        if spj:
            sp = os.path.join(d, "spj")
            with open(sp, "w", encoding="utf-8", newline="\n") as f:
                f.write(SPJ_CODE)
            os.chmod(sp, 0o755)
        meta["_pid"] = pid
        meta["_tests"] = tests
        meta["_spj"] = spj
        print(f"built data {pid} {slug}: 15 tests, spj={spj}, max_in={max(len(t) for t in tests)}")


def insert_db(metas):
    conn = pymysql.connect(host="localhost", user="oj_app", password="12345",
                           database="onlinejudge", charset="utf8mb4",
                           autocommit=True)
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT id, title FROM contest WHERE id=%s", (CONTEST_ID,))
            row = cur.fetchone()
            desc = ("Tuyển tập **20 bài luyện xử lý xâu** từ sách “Bí kíp luyện rồng”. "
                    "Mỗi bài gồm 15 test, dùng nhập xuất tệp theo đề bài.")
            if row is None:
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
            for idx, m in enumerate(metas):
                pid = m["_pid"]
                sample_in = php_serialize_list([x[0] for x in m["samples"]])
                sample_out = php_serialize_list([x[1] for x in m["samples"]])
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
                    pid, m["title"], m["desc"], m["inp"], m["out"], sample_in, sample_out,
                    m["_spj"], "", SOURCE, 1, 256, 1, TAGS, 1,
                ))
            cur.execute("DELETE FROM contest_problem WHERE contest_id=%s", (CONTEST_ID,))
            for num, m in enumerate(metas):
                cur.execute(
                    "INSERT INTO contest_problem (problem_id,contest_id,num) VALUES (%s,%s,%s)",
                    (m["_pid"], CONTEST_ID, num),
                )
            cur.execute("SELECT id FROM user ORDER BY id")
            users = sorted(set(r[0] for r in cur.fetchall()))
            cur.execute("DELETE FROM contest_user WHERE contest_id=%s", (CONTEST_ID,))
            for uid in users:
                cur.execute(
                    "INSERT INTO contest_user (user_id,contest_id) VALUES (%s,%s)",
                    (uid, CONTEST_ID),
                )
            conn.commit()
            cur.execute("SELECT id,title,spj,status FROM problem WHERE id BETWEEN %s AND %s ORDER BY id",
                        (FIRST_ID, FIRST_ID + 19))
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
    for cmd in (["php", "/home/judge/onlinejudge/yii", "cache/flush-all"],):
        try:
            r = subprocess.run(cmd, cwd="/home/judge/onlinejudge", capture_output=True, text=True, timeout=60)
            print("cache:", r.returncode, r.stdout.strip()[-200:], r.stderr.strip()[-200:])
        except Exception as e:
            print("cache clear warning:", e)


def main():
    metas, gens = load_meta()
    build_data(metas, gens)
    insert_db(metas)
    clear_cache()
    print("DONE")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chuyển tags của các bài tập thành "thuộc contest nào":
   - bài thuộc contest nào  => tags = tên contest đó (nhiều contest => nối bằng dấu phẩy)
   - bài không thuộc contest nào => giữ nguyên tags cũ
   Sau đó in mẫu kết quả để kiểm tra. KHÔNG đụng cột khác."""
import pymysql

DB = dict(host="localhost", user="oj_app", password="12345",
          database="onlinejudge", charset="utf8mb4",
          cursorclass=pymysql.cursors.DictCursor)


def main():
    conn = pymysql.connect(**DB)
    conn.autocommit(False)
    cur = conn.cursor()
    cur.execute("""
        SELECT cp.problem_id,
               GROUP_CONCAT(c.title ORDER BY c.id SEPARATOR ',') AS titles
        FROM contest_problem cp
        JOIN contest c ON c.id = cp.contest_id AND c.virtual_of = 0
        GROUP BY cp.problem_id
    """)
    rows = cur.fetchall()
    updates = []
    for r in rows:
        # khử trùng lặp tiêu đề (phòng khi contest_problem lặp)
        titles = list(dict.fromkeys(t.strip() for t in r["titles"].split(",") if t.strip()))
        updates.append(((",".join(titles)), r["problem_id"]))
    cur.executemany("UPDATE problem SET tags=%s WHERE id=%s", updates)
    conn.commit()
    print(f"Đã cập nhật tags cho {len(updates)} bài thuộc contest.")

    cur.execute("""SELECT id, title, tags FROM problem
                   WHERE id IN (1003, 1234, 1238, 1246, 1272, 1273, 1277) ORDER BY id""")
    print("\nMẫu sau khi đổi:")
    for r in cur.fetchall():
        print(f"  {r['id']}: {r['title'][:40]:42} tags={r['tags']}")

    cur.execute("SELECT COUNT(*) AS n FROM problem WHERE status<>0 AND (tags IS NULL OR tags='')")
    print("\nBài đang hiển thị mà chưa có tag:", cur.fetchone()["n"])
    conn.close()


if __name__ == "__main__":
    main()

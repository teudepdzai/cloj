#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cập nhật mục 10 (Git) trong AGENTS.md: hướng dẫn push dưới user judge."""
import io

PATH = "/home/judge/onlinejudge/AGENTS.md"
OLD = ("- Branch `main`. Remote `cloj` = github.com/teudepdzai/cloj "
       "(**chưa push được từ máy này — thiếu SSH key**; remote `origin` = upstream gốc).")
NEW = """- Branch `main`. Remote `cloj` = github.com/teudepdzai/cloj — **push được, nhưng phải chạy dưới user `judge`**
  (SSH key ở `/home/judge/.ssh/id_ed25519`, user root KHÔNG có key):
  `runuser -u judge -- git -C /home/judge/onlinejudge push cloj main`
- **Quy tắc ownership**: command git nên chạy bằng user `judge` (hoặc `chown -R judge:judge` sau khi chạy bằng root),
  nếu không object mới thuộc root và `judge` sẽ không push được lần sau. Riêng `judge/data`, `runtime`,
  `web/uploads`, `web/assets` phải thuộc `www-data` (web ghi test-data).
- Remote có thể bị **force-update bởi chủ repo** (GitHub Desktop trên Windows) → luôn `git fetch cloj` trước;
  nếu phân nhánh thì ưu tiên `git merge cloj/main` (rebase dễ kẹt với file untracked trong `docs/`).
- Branch `cloj/master` trên GitHub = bản deploy Render (`cloj.onrender.com`) — đừng đụng khi push `main`.
- Remote `origin` = upstream gốc (VietThienTran/onlinejudge) — chỉ để tham khảo."""

def main():
    with io.open(PATH, encoding="utf-8") as f:
        s = f.read()
    if OLD not in s:
        if "runuser -u judge" in s:
            print("AGENTS.md đã cập nhật rồi, bỏ qua")
            return
        raise SystemExit("KHÔNG tìm thấy đoạn cũ trong AGENTS.md!")
    s = s.replace(OLD, NEW, 1)
    with io.open(PATH, "w", encoding="utf-8") as f:
        f.write(s)
    print("AGENTS.md mục 10 đã cập nhật")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Thêm dòng ghi chú backup DB vào mục 2 của AGENTS.md."""
import io

P = "/home/judge/onlinejudge/AGENTS.md"
ANCHOR = "- Backup cấu hình hệ thống (perf tuning): `/root/cloj-backups/*.bak-clojperf`."
ADD = ("- **Backup DB**: `scripts/backup_db.sh` chạy hằng ngày qua `/etc/cron.daily/cloj-backup-db`\n"
       "  → `/var/backups/cloj-db/*.sql.gz` (giữ 14 ngày; log `/var/log/cloj-backup.log`).\n")

def main():
    s = io.open(P, encoding="utf-8").read()
    if "backup_db.sh" in s:
        print("AGENTS.md đã có dòng backup, bỏ qua")
        return
    if ANCHOR not in s:
        raise SystemExit("không tìm thấy anchor trong AGENTS.md")
    s = s.replace(ANCHOR, ADD + ANCHOR, 1)
    io.open(P, "w", encoding="utf-8").write(s)
    print("AGENTS.md: đã thêm dòng backup DB")

if __name__ == "__main__":
    main()

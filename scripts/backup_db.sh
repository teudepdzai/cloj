#!/bin/bash
# CLOJ — backup database hằng ngày (cron.daily)
# Dump nhất quán (InnoDB, không khóa bảng) ra /var/backups/cloj-db/, giữ 14 ngày.
set -euo pipefail

BACKUP_DIR=/var/backups/cloj-db
mkdir -p "$BACKUP_DIR"
STAMP=$(date +%F_%H-%M)
OUT="$BACKUP_DIR/onlinejudge_$STAMP.sql.gz"

mysqldump --single-transaction --quick --routines --triggers onlinejudge | gzip -9 > "$OUT.tmp"

# Chỉ giữ file nếu dump thành công và không rỗng
if [ ! -s "$OUT.tmp" ]; then
    rm -f "$OUT.tmp"
    echo "$(date '+%F %T') BACKUP THẤT BẠI: dump rỗng" >&2
    exit 1
fi
mv "$OUT.tmp" "$OUT"

# Giữ 14 ngày gần nhất
find "$BACKUP_DIR" -name 'onlinejudge_*.sql.gz' -mtime +14 -delete

echo "$(date '+%F %T') backup OK: $OUT ($(du -h "$OUT" | cut -f1))"

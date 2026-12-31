#!/bin/bash
# Kiểm tra cú pháp các file PHP đã thay đổi (đợt sửa lỗi đợt 1 + bảo mật)
cd /home/judge/onlinejudge || exit 1
FILES="
components/SystemInfo.php
controllers/SiteController.php
controllers/ContestController.php
controllers/SolutionController.php
models/Contest.php
models/Solution.php
models/ContestPrint.php
models/LoginForm.php
models/PasswordResetRequestForm.php
models/ResendVerificationEmailForm.php
modules/admin/controllers/ContestController.php
modules/admin/controllers/UpdateController.php
modules/admin/controllers/ProblemController.php
modules/admin/models/UploadForm.php
modules/admin/models/GenerateUserForm.php
modules/admin/views/update/index.php
modules/admin/views/problem/_form.php
modules/polygon/controllers/ProblemController.php
views/solution/result.php
views/problem/view.php
views/problem/classic.php
views/solution/index.php
views/contest/status.php
views/contest/problem.php
modules/admin/views/contest/status.php
"
FAIL=0
for f in $FILES; do
  OUT=$(php -l "$f" 2>&1)
  if ! echo "$OUT" | grep -q "No syntax errors"; then
    echo "LỖI $f: $OUT"
    FAIL=1
  fi
done
if [ "$FAIL" = "0" ]; then echo "LINT OK: tất cả 25 file hợp lệ"; fi
exit $FAIL

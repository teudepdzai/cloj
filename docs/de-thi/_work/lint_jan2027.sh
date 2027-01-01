#!/bin/bash
cd /home/judge/onlinejudge || exit 1
FILES="
models/Contest.php
models/Problem.php
models/User.php
controllers/RatingController.php
controllers/ContestController.php
controllers/SiteController.php
controllers/ProblemController.php
views/problem/index.php
views/problem/view.php
views/contest/view.php
views/contest/index.php
views/layouts/main.php
views/site/judge_status.php
views/rating/index.php
views/rating/problem.php
views/user/view.php
modules/admin/controllers/SolutionController.php
modules/admin/views/solution/index.php
modules/admin/views/solution/compare.php
migrations/m270101_000001_contest_virtual_of.php
"
FAIL=0
for f in $FILES; do
  OUT=$(php -l "$f" 2>&1)
  if ! echo "$OUT" | grep -q "No syntax errors"; then
    echo "LỖI $f: $OUT"
    FAIL=1
  fi
done
if [ "$FAIL" = "0" ]; then echo "LINT OK: tất cả $(echo $FILES | wc -w) file hợp lệ"; fi
exit $FAIL

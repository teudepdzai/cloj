#!/bin/bash
cd /home/judge/onlinejudge/docs/de-thi/_work || exit 1
FAIL=0
for t in verify_hsg_final.py audit_smoke.py test_features_jan2027.py test_admin_solution_http.py test_fixes_e2e.py test_logic_fixes.py test_ioi_visibility.py test_admin_form_limit.py test_added_limit_http.py; do
  echo "==================== $t"
  python3 "$t"
  RC=$?
  if [ $RC -ne 0 ]; then echo ">>> FAIL $t (rc=$RC)"; FAIL=1; else echo ">>> PASS $t"; fi
done
echo "==================== test_submit_limit_model.php"
runuser -u www-data -- php test_submit_limit_model.php
RC=$?
if [ $RC -ne 0 ]; then echo ">>> FAIL php test (rc=$RC)"; FAIL=1; else echo ">>> PASS php test"; fi
echo "==================== FINAL: $([ $FAIL = 0 ] && echo ALL_PASS || echo SOME_FAIL)"
exit $FAIL

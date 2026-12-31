#!/bin/bash
cd /home/judge/onlinejudge
files=(
models/Solution.php
models/SolutionSearch.php
controllers/SolutionController.php
controllers/ContestController.php
controllers/ProblemController.php
controllers/RatingController.php
models/Problem.php
models/User.php
models/Contest.php
modules/admin/controllers/SolutionController.php
modules/admin/models/Rejudge.php
modules/admin/controllers/ContestController.php
modules/admin/views/solution/index.php
modules/admin/views/contest/status.php
views/solution/index.php
views/solution/detail.php
views/solution/_search.php
views/contest/status.php
modules/admin/views/layouts/main.php
modules/admin/views/layouts/problem.php
messages/vi-VN/app.php
messages/en-US/app.php
migrations/m261223_000001_solution_hidden.php
)
for f in "${files[@]}"; do
    php -l "$f" || exit 1
done
echo LINT_OK

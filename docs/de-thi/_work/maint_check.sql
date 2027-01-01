-- Bảo trì: kiểm tra sức khỏe DB
SELECT COUNT(*) AS stuck_waiting FROM solution WHERE result < 2;
SELECT COUNT(*) AS stuck_old FROM solution WHERE result < 2 AND created_at < NOW() - INTERVAL 1 HOUR;
SELECT COUNT(*) AS orphan_info FROM solution_info si LEFT JOIN solution s ON s.id = si.solution_id WHERE s.id IS NULL;
SELECT COUNT(*) AS orphan_sol_user FROM solution s LEFT JOIN user u ON u.id = s.created_by WHERE u.id IS NULL;
SELECT COUNT(*) AS orphan_sol_problem FROM solution s LEFT JOIN problem p ON p.id = s.problem_id WHERE p.id IS NULL;
SELECT COUNT(*) AS orphan_contest_user FROM contest_user cu LEFT JOIN user u ON u.id = cu.user_id WHERE u.id IS NULL;
SELECT COUNT(*) AS orphan_contest_problem FROM contest_problem cp LEFT JOIN problem p ON p.id = cp.problem_id WHERE p.id IS NULL;
SELECT COUNT(*) AS total_solutions, MAX(id) AS max_id FROM solution;
SELECT COUNT(*) AS users FROM user;
SHOW STATUS LIKE 'Threads_connected';
SHOW STATUS LIKE 'Uptime';

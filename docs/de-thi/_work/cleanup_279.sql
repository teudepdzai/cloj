-- Dọn bài nộp id=279 sinh ra do test cũ (cache submit_limit cũ) + khôi phục bộ đếm bài 1277
DELETE FROM solution_info WHERE solution_id = 279;
DELETE FROM solution WHERE id = 279;
UPDATE problem SET submit = 0, accepted = 0, solved = 0 WHERE id = 1277;
ALTER TABLE solution AUTO_INCREMENT = 276;
SELECT COUNT(*) AS n, MAX(id) AS mx FROM solution;
SELECT id, submit, accepted, solved FROM problem WHERE id = 1277;
SELECT id, submit, accepted, solved FROM problem WHERE id BETWEEN 1234 AND 1277 AND (submit<>0 OR accepted<>0 OR solved<>0);

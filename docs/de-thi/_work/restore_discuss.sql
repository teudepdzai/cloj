-- Khôi phục discuss id=1 (root clarify contest 18) bị test xóa nhầm
INSERT INTO discuss (id, parent_id, entity, entity_id, created_by, status, content, created_at, updated_at)
VALUES (1, 0, 'contest', 18, 2, 1, '', NOW(), NOW())
ON DUPLICATE KEY UPDATE parent_id=VALUES(parent_id), entity=VALUES(entity), entity_id=VALUES(entity_id);
SELECT id, parent_id, entity, entity_id, created_by, status FROM discuss;

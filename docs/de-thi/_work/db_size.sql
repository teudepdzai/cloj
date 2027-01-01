SELECT ROUND(SUM(data_length + index_length) / 1024 / 1024, 1) AS db_mb
FROM information_schema.tables WHERE table_schema = 'onlinejudge';
SELECT table_name, ROUND((data_length + index_length) / 1024 / 1024, 2) AS mb
FROM information_schema.tables
WHERE table_schema = 'onlinejudge'
ORDER BY (data_length + index_length) DESC LIMIT 6;

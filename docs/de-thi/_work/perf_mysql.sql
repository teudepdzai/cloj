-- CLOJ performance: buffer pool 128M -> 1G (dynamic, không cần restart), tmp table 64M
SET PERSIST innodb_buffer_pool_size = 1073741824;
SET PERSIST tmp_table_size = 67108864;
SET PERSIST max_heap_table_size = 67108864;
SHOW VARIABLES LIKE 'innodb_buffer_pool_size';
SHOW VARIABLES LIKE 'tmp_table_size';

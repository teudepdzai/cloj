#!/usr/bin/env php
<?php
/**
 * Xuất các trường của form sửa bài (đã giải nén sample vào/ra) ra JSON,
 * dùng cho test HTTP mô phỏng gửi form admin.
 * Chạy: php docs/de-thi/_work/dump_problem_form.php <pid>
 */
defined('YII_DEBUG') or define('YII_DEBUG', false);
defined('YII_ENV') or define('YII_ENV', 'prod');

require __DIR__ . '/../../../vendor/autoload.php';
require __DIR__ . '/../../../vendor/yiisoft/yii2/Yii.php';

$config = require __DIR__ . '/../../../config/console.php';
new yii\console\Application($config);

use app\models\Problem;

$pid = (int) ($argv[1] ?? 1277);
$p = Problem::findOne($pid);
if (!$p) {
    fwrite(STDERR, "problem $pid not found\n");
    exit(1);
}
$sin = $p->sample_input ? (array) unserialize($p->sample_input) : [];
$sout = $p->sample_output ? (array) unserialize($p->sample_output) : [];
echo json_encode([
    'id' => (string) $p->id,
    'title' => (string) $p->title,
    'time_limit' => (string) $p->time_limit,
    'memory_limit' => (string) $p->memory_limit,
    'submit_limit' => (string) $p->submit_limit,
    'status' => (string) $p->status,
    'spj' => (string) $p->spj,
    'description' => (string) $p->description,
    'input' => (string) $p->input,
    'output' => (string) $p->output,
    'hint' => (string) $p->hint,
    'source' => (string) $p->source,
    'tags' => (string) $p->tags,
    'sample_input' => (string) ($sin[0] ?? ''),
    'sample_output' => (string) ($sout[0] ?? ''),
    'sample_input_2' => (string) ($sin[1] ?? ''),
    'sample_output_2' => (string) ($sout[1] ?? ''),
    'sample_input_3' => (string) ($sin[2] ?? ''),
    'sample_output_3' => (string) ($sout[2] ?? ''),
], JSON_UNESCAPED_UNICODE);

#!/usr/bin/env php
<?php
/**
 * Kiểm tra chuẩn hoá submit_limit trong model Problem:
 *  - bỏ trống / null => 0 (không giới hạn số lần nộp)
 *  - số hợp lệ => lưu đúng (kẹp trong [0, 255])
 *  - giá trị > 255 => từ chối, không ghi xuống DB
 * Chạy: php docs/de-thi/_work/test_submit_limit_model.php
 */
defined('YII_DEBUG') or define('YII_DEBUG', false);
defined('YII_ENV') or define('YII_ENV', 'prod');

require __DIR__ . '/../../../vendor/autoload.php';
require __DIR__ . '/../../../vendor/yiisoft/yii2/Yii.php';

$config = require __DIR__ . '/../../../config/console.php';
new yii\console\Application($config);

use app\models\Problem;

$fail = 0;
function check($cond, $msg)
{
    global $fail;
    echo ($cond ? "  OK   " : "  FAIL ") . $msg . "\n";
    if (!$cond) {
        $fail = 1;
    }
}
function dbLimit($pid)
{
    return (int) Yii::$app->db->createCommand(
        'SELECT submit_limit FROM problem WHERE id=:id',
        [':id' => $pid]
    )->queryScalar();
}

$pid = 1277; // bài tạm để thử, khôi phục lại ngay cuối script
$orig = dbLimit($pid);
check($orig === 5, "problem $pid bắt đầu với submit_limit=5");

// 1) bỏ trống => 0 (không giới hạn)
$p = Problem::findOne($pid);
$p->submit_limit = '';
check($p->validate(), 'giá trị rỗng vượt qua validate (không bắt buộc)');
$p->save();
check(dbLimit($pid) === 0, 'lưu giá trị rỗng => submit_limit=0 (không giới hạn)');

// 2) số hợp lệ => lưu đúng
$p = Problem::findOne($pid);
$p->submit_limit = '7';
$p->save();
check(dbLimit($pid) === 7, 'lưu 7 => submit_limit=7');

// 3) null => 0
$p = Problem::findOne($pid);
$p->submit_limit = null;
$p->save();
check(dbLimit($pid) === 0, 'lưu null => submit_limit=0 (không giới hạn)');

// 4) quá lớn => từ chối
$p = Problem::findOne($pid);
$p->submit_limit = '300';
check(!$p->validate(), 'submit_limit=300 bị từ chối (max 255)');
check(dbLimit($pid) === 0, 'giá trị 300 không được ghi xuống DB');

// 5) khôi phục giá trị cũ
$p = Problem::findOne($pid);
$p->submit_limit = (string) $orig;
$p->save();
check(dbLimit($pid) === $orig, "khôi phục submit_limit=$orig");

echo 'RESULT: ', $fail ? 'FAIL' : 'PASS', "\n";
exit($fail);

<?php

use yii\helpers\Html;

/* @var $this yii\web\View */
/* @var $stats array */

$this->title = 'Trạng thái hệ thống chấm bài';

$waiting = (int) ($stats['waiting'] ?? 0);
$judged1h = (int) ($stats['judged_1h'] ?? 0);
$judgedToday = (int) ($stats['judged_today'] ?? 0);
$lastJudged = $stats['last_judged'] ?? null;
$oldest = $stats['oldest_waiting'] ?? null;
$stale = $waiting > 0 && (empty($lastJudged) || strtotime($lastJudged) < time() - 300);

$panel = function ($title, $value, $cls) {
    return '<div class="col-xs-6 col-md-3"><div class="well text-center" style="margin-bottom:10px">'
        . '<h1 style="margin:6px 0" class="' . $cls . '">' . $value . '</h1>'
        . '<div class="text-muted">' . Html::encode($title) . '</div></div></div>';
};
?>
<div class="site-judge-status" style="max-width: 900px; margin: 20px auto; text-align: center">
    <h1><?= Html::encode($this->title) ?></h1>
    <p class="text-muted">Số liệu đọc trực tiếp từ hàng đợi chấm — tự làm mới khi bạn tải lại trang.</p>

    <div class="row">
        <?= $panel('Đang chờ chấm', $waiting, $waiting > 0 ? 'text-warning' : 'text-success') ?>
        <?= $panel('Đã chấm 1 giờ qua', $judged1h, 'text-info') ?>
        <?= $panel('Đã chấm hôm nay', $judgedToday, 'text-primary') ?>
        <?= $panel('Chấm gần nhất', $lastJudged ? date('H:i:s', strtotime($lastJudged)) : '—', 'text-muted') ?>
    </div>

    <?php if ($stale): ?>
        <div class="alert alert-warning text-left">
            <b>Hàng đợi có vẻ bị kẹt:</b> <?= $waiting ?> bài đang chờ nhưng chưa có bài nào được chấm trong hơn 5 phút.
            Báo cho giáo viên để kiểm tra máy chấm nhé.
        </div>
    <?php elseif ($waiting > 0): ?>
        <div class="alert alert-info text-left">
            Hiện có <b><?= $waiting ?></b> bài đang chờ chấm<?= $oldest ? ' (cũ nhất từ <b>' . Html::encode($oldest) . '</b>)' : '' ?>.
            Bài của bạn sẽ có điểm ngay sau khi chấm xong — thường chỉ vài giây.
        </div>
    <?php else: ?>
        <div class="alert alert-success text-left">
            Hàng đợi chấm trống — bài nộp mới sẽ được xử lý ngay.
        </div>
    <?php endif; ?>

    <p class="text-muted" style="font-size: 12px">
        Mẹo: trong lúc chờ, bạn vẫn xem lại đề, mẫu và các bài đã nộp của mình.
    </p>
</div>

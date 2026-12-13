<?php

use yii\helpers\Html;
use app\models\Solution;

/* @var $this yii\web\View */
/* @var $submissions array */
?>
<?php foreach ($submissions as $submission): ?>
    <p>
        <span class="glyphicon glyphicon-time"></span> <?= $submission['created_at'] ?>
        <?php
        $label = Solution::getResultList($submission['result']);
        $scoreVal = intval($submission['score'] ?? 0);
        $passInfo = trim($submission['pass_info'] ?? '');
        if ($submission['result'] == Solution::OJ_AC) {
            echo "<span class=\"label label-success\">{$label}</span>";
            echo " <span class=\"label label-success\" style=\"font-size:12px;padding:3px 8px\">{$scoreVal} điểm</span>";
        } elseif ($submission['result'] <= Solution::OJ_WAITING_STATUS) {
            echo "<span class=\"label label-default\">{$label}</span>";
            echo " <span class=\"label label-default\" style=\"font-size:12px;padding:3px 8px\">Đang chấm…</span>";
        } elseif ($scoreVal > 0) {
            echo "<span class=\"label label-danger\">{$label}</span>";
            echo " <span class=\"label label-warning\" style=\"font-size:12px;padding:3px 8px\">{$scoreVal} điểm</span>";
        } else {
            echo "<span class=\"label label-danger\">{$label}</span>";
            echo " <span class=\"label label-danger\" style=\"font-size:12px;padding:3px 8px\">0 điểm</span>";
        }
        if ($passInfo !== '' && $submission['result'] > Solution::OJ_WAITING_STATUS) {
            echo " <small>(" . Html::encode($passInfo) . " test đúng)</small>";
        }
        ?>
        →
        <?= Html::a($submission['id'], ['/solution/detail', 'id' => $submission['id']], ['target' => '_blank', 'data-pjax' => 0]) ?>
    </p>
<?php endforeach; ?>

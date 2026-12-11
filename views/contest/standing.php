<?php

use app\models\Contest;
use yii\helpers\Html;

/* @var $this yii\web\View */
/* @var $model app\models\Contest */
/* @var $form yii\widgets\ActiveForm */
/* @var $showStandingBeforeEnd bool */
/* @var $rankResult array */

$this->title = $model->title;
$this->params['model'] = $model;

$js =<<<EOT
$(".toggle-show-contest-standing input[name='showStandingBeforeEnd']").change(function () {
    $(".toggle-show-contest-standing").submit();
});
EOT;
$this->registerJs($js);
?>
<div class="contest-overview text-center center-block">
    <?php if ($model->type != Contest::TYPE_OI || $model->isContestEnd()): ?>
    <div class="legend-strip">
        <?php if ($model->isContestEnd()): ?>
            <?= Html::beginForm(
                ['/contest/standing', 'id' => $model->id],
                'get',
                ['class' => 'toggle-show-contest-standing pull-left', 'style' => 'margin-top: 6px;']
            ); ?>
            <div class="checkbox">
                <label>
                    <?php if ($showStandingBeforeEnd): ?>
                        <?= Html::hiddenInput('showStandingBeforeEnd', 0) ?>
                    <?php endif; ?>
                    <?= Html::checkbox('showStandingBeforeEnd', $showStandingBeforeEnd) ?>
                    Hiển thị bảng xếp hạng trong thời gian thi
                </label>
            </div>
            <?= Html::endForm(); ?>
        <?php endif; ?>
        <div class="pull-right table-legend">
            <?php if ($model->type != Contest::TYPE_OI && $model->type != Contest::TYPE_IOI): ?>
                <div>
                    <span class="solved-first legend-status"></span>
                    <p class="legend-label"> <?= Yii::t('app', 'First to solve problem') ?></p>
                </div>
                <div>
                    <span class="solved legend-status"></span>
                    <p class="legend-label"> <?= Yii::t('app', 'Solved problem') ?></p>
                </div>
            <?php else: ?>
                <div>
                    <span class="solved-first legend-status"></span>
                    <p class="legend-label"> <?= Yii::t('app', 'All correct') ?></p>
                </div>
                <div>
                    <span class="solved legend-status"></span>
                    <p class="legend-label"> <?= Yii::t('app', 'Partially correct') ?></p>
                </div>
            <?php endif; ?>
            <div>
                <span class="attempted legend-status"></span>
                <p class="legend-label"> <?= Yii::t('app', 'Attempted problem') ?></p>
            </div>
            <div>
                <span class="pending legend-status"></span>
                <p class="legend-label"> <?= Yii::t('app', 'Pending judgement') ?></p>
            </div>
        </div>
    </div>
    <?php endif; ?>
    <div class="clearfix"></div>
    <div class="table-responsive">
        <?php
            if ($model->type == $model::TYPE_RANK_SINGLE) {
                echo $this->render('_standing_single', [
                    'model' => $model,
                    'showStandingBeforeEnd' => $showStandingBeforeEnd,
                    'rankResult' => $rankResult
                ]);
            } else if ($model->type == $model::TYPE_OI || $model->type == $model::TYPE_IOI) {
                echo $this->render('_standing_oi', [
                    'model' => $model,
                    'showStandingBeforeEnd' => $showStandingBeforeEnd,
                    'rankResult' => $rankResult
                ]);
            } else {
                echo $this->render('_standing_group', [
                    'model' => $model,
                    'showStandingBeforeEnd' => $showStandingBeforeEnd,
                    'rankResult' => $rankResult
                ]);
            }
        ?>
    </div>
    <?php if ($model->type == Contest::TYPE_IOI): ?>
    <p class="float-left">Ghi chú: số thứ nhất là điểm của các test đã qua. Số thứ hai là thời điểm nộp (tính từ lúc bắt đầu) của lần giải tốt nhất. Nếu không có số thứ hai, bài nộp được thực hiện sau khi kỳ thi kết thúc.</p>
    <?php elseif ($model->type == Contest::TYPE_OI): ?>
    <p>Ghi chú: số thứ nhất là điểm các test đã qua ở lần nộp cuối cùng. Số thứ hai là điểm cao nhất trong tất cả các lần nộp.</p>
    <?php else: ?>
    <p>Ghi chú: số thứ nhất là thời điểm nộp bài đầu tiên được chấp nhận tính từ lúc bắt đầu kỳ thi (đơn vị: phút); nếu là 0 nghĩa là bài nộp sau khi kỳ thi kết thúc.</p>
    <?php endif; ?>
</div>

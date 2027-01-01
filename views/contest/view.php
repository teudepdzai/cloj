<?php

use yii\helpers\Html;
use yii\grid\GridView;
use app\models\Contest;

/* @var $this yii\web\View */
/* @var $model app\models\Contest */
/* @var $solution app\models\Solution */
/* @var $dataProvider yii\data\ActiveDataProvider */
/* @var $data array */

$this->title = $model->title;
$this->params['model'] = $model;

$problems = $model->problems;
$loginUserProblemSolvingStatus = $model->getLoginUserProblemSolvingStatus();
$submissionStatistics = $model->getSubmissionStatistics();
?>
<div class="contest-overview text-center center-block">
    <div class="table-responsive well">
        <table class="table table-overview">
            <tbody>
            <tr>
                <th><?= Yii::t('app', 'Start time') ?></th>
                <td><?= $model->start_time ?></td>
                <th><?= Yii::t('app', 'Type') ?></th>
                <td><?= $model->getType() ?></td>
            </tr>
            <tr>
                <th><?= Yii::t('app', 'End time') ?></th>
                <td><?= $model->end_time ?></td>
                <th><?= Yii::t('app', 'Status') ?></th>
                <td><?= $model->getRunStatus(true) ?></td>
            </tr>
            </tbody>
        </table>
    </div>
    <div class="contest-desc">
        <?= Yii::$app->formatter->asMarkdown($model->description) ?>
    </div>
    <?php if (!Yii::$app->user->isGuest && !$model->virtual_of && !empty($problems)): ?>
        <p style="margin-bottom: 10px">
            <?= Html::a('<span class="glyphicon glyphicon-repeat"></span> Luyện tập ảo (thi lại contest này)',
                ['/contest/virtual', 'id' => $model->id],
                ['class' => 'btn btn-default',
                 'title' => 'Tạo bản sao contest riêng để luyện lại — điểm không ảnh hưởng bảng chính thức, bài nộp không tốn lượt nộp chính thức']) ?>
            <span class="text-muted" style="font-size: 12px">Chế độ ảo: bảng xếp hạng riêng của bạn.</span>
        </p>
    <?php endif; ?>
    <hr>
    <div class="table-responsive">
        <table class="table table-bordered table-problem-list">
            <thead>
            <tr>
                <th width="70px">#</th>
                <?php
                if ($model->isContestEnd()) {
                    echo "<th width='100px'>Mã bài</th>";
                }
                ?>
                <th><?= Yii::t('app', 'Problem Name') ?></th>
                <th width="100px">Đúng / Nộp</th>
                <th width="80px">Trạng thái</th>
            </tr>
            </thead>
            <tbody>
            <?php foreach ($problems as $key => $p): ?>
                <tr>
                    <th><?= Html::a(chr(65 + $key), ['/contest/problem', 'id' => $model->id, 'pid' => $key, '#' => 'problem-anchor']) ?></th>
                    <?php
                    if ($model->isContestEnd()) {
                        echo "<th>" . Html::a($p['problem_id'], ['/problem/view', 'id' => $p['problem_id']]) . "</th>";
                    }
                    ?>
                    <td><?= Html::a(Html::encode($p['title']), ['/contest/problem', 'id' => $model->id, 'pid' => $key, '#' => 'problem-anchor']) ?></td>
                    <th>
                        <?php
                            if ($model->type == Contest::TYPE_OI && $model->getRunStatus() == Contest::STATUS_RUNNING) {
                                echo '? / ' . $submissionStatistics[$p['problem_id']]['submit'];
                            } else {
                                echo $submissionStatistics[$p['problem_id']]['solved'] . ' / ' . $submissionStatistics[$p['problem_id']]['submit'];
                            }
                        ?>
                    </th>
                    <th>
                        <?php if (!isset($loginUserProblemSolvingStatus[$p['problem_id']])): ?>

                        <?php elseif ($model->type == Contest::TYPE_OI && $model->getRunStatus() == Contest::STATUS_RUNNING): ?>
                            <span class="glyphicon glyphicon-question-sign"></span>
                        <?php elseif ($loginUserProblemSolvingStatus[$p['problem_id']] == \app\models\Solution::OJ_AC): ?>
                            <span class="glyphicon glyphicon-ok text-success" title="Đã giải đúng"></span>
                        <?php elseif ($loginUserProblemSolvingStatus[$p['problem_id']] < 4): ?>
                            <span class="glyphicon glyphicon-question-sign text-muted" title="Đang chờ chấm"></span>
                        <?php else: ?>
                            <span class="glyphicon glyphicon-remove text-danger" title="Chưa giải đúng"></span>
                        <?php endif; ?>
                    </th>
                </tr>
            <?php endforeach; ?>
            </tbody>
        </table>
    </div>
    <?php
    if ($dataProvider->count > 0) {
        echo '<hr>';
        echo GridView::widget([
            'layout' => '{items}{pager}',
            'dataProvider' => $dataProvider,
            'options' => ['class' => 'table-responsive', 'style' => 'margin:0 auto;width:50%;min-width:600px;text-align: left;'],
            'columns' => [
                [
                    'attribute' => 'created_at',
                    'options' => ['width' => '150px'],
                    'format' => 'datetime'
                ],
                [
                    'attribute' => Yii::t('app', 'Announcement'),
                    'value' => function ($model, $key, $index, $column) {
                        return Yii::$app->formatter->asMarkdown($model->content);
                    },
                    'format' => 'html',
                ],
            ],
        ]);
    }
    ?>
</div>

<?php

use yii\helpers\Html;
use yii\grid\GridView;
use yii\widgets\ActiveForm;
use app\models\Solution;
use app\models\Contest;

$this->title = 'Quản lý bài nộp';
$resultList = [
    '' => 'Tất cả kết quả',
    0 => 'Đang chờ',
    1 => 'Chờ chấm lại',
    2 => 'Đang biên dịch',
    3 => 'Đang chạy',
    4 => 'Đúng (AC)',
    5 => 'Sai định dạng (PE)',
    6 => 'Sai kết quả (WA)',
    7 => 'Quá thời gian (TLE)',
    8 => 'Quá bộ nhớ (MLE)',
    9 => 'Quá dung lượng (OLE)',
    10 => 'Lỗi khi chạy (RE)',
    11 => 'Lỗi biên dịch (CE)',
    12 => 'Lỗi hệ thống (SE)',
    13 => 'Không có test',
];
?>
<div class="solution-index">
    <h1><?= Html::encode($this->title) ?></h1>
    <p><a href="<?= \yii\helpers\Url::to(['/admin/solution/compare']) ?>" class="btn btn-default btn-sm">
        <span class="glyphicon glyphicon-sort"></span> So sánh 2 bài nộp</a></p>

    <?php $form = ActiveForm::begin([
        'action' => ['index'],
        'method' => 'get',
        'options' => ['class' => 'form-inline', 'style' => 'margin-bottom: 15px'],
    ]); ?>
    <div class="form-group">
        <?= Html::activeTextInput($searchModel, 'problem_id', [
            'class' => 'form-control',
            'placeholder' => 'Mã bài',
            'style' => 'width: 110px',
        ]) ?>
    </div>
    <div class="form-group">
        <?= Html::activeTextInput($searchModel, 'username', [
            'class' => 'form-control',
            'placeholder' => 'Người dùng',
            'style' => 'width: 130px',
        ]) ?>
    </div>
    <div class="form-group">
        <?= Html::activeDropDownList($searchModel, 'contest_id', $contestList, ['class' => 'form-control']) ?>
    </div>
    <div class="form-group">
        <?= Html::activeDropDownList($searchModel, 'result', $resultList, ['class' => 'form-control']) ?>
    </div>
    <div class="form-group">
        <?= Html::activeDropDownList($searchModel, 'hidden', [
            '' => 'Tất cả trạng thái',
            '0' => 'Đang hiện',
            '1' => 'Đang ẩn',
        ], ['class' => 'form-control']) ?>
    </div>
    <div class="form-group">
        <?= Html::submitButton('Tìm kiếm', ['class' => 'btn btn-primary']) ?>
        <?= Html::resetButton('Đặt lại', ['class' => 'btn btn-default']) ?>
    </div>
    <?php ActiveForm::end(); ?>

    <?= GridView::widget([
        'layout' => '{items}{pager}',
        'dataProvider' => $dataProvider,
        'options' => ['class' => 'table-responsive'],
        'tableOptions' => ['class' => 'table table-striped table-bordered'],
        'columns' => [
            [
                'attribute' => 'id',
                'label' => 'Mã',
                'value' => function ($model, $key, $index, $column) {
                    return Html::a($model->id, ['/solution/detail', 'id' => $model->id], ['target' => '_blank']);
                },
                'format' => 'raw'
            ],
            [
                'attribute' => 'user',
                'label' => 'Người nộp',
                'value' => function ($model, $key, $index, $column) {
                    if (isset($model->user)) {
                        return Html::a(Html::encode($model->user->nickname) . ' (' . Html::encode($model->user->username) . ')',
                            ['/user/view', 'id' => $model->created_by]);
                    }
                    return $model->created_by;
                },
                'format' => 'raw'
            ],
            [
                'attribute' => 'problem_id',
                'label' => 'Bài',
                'value' => function ($model, $key, $index, $column) {
                    if (isset($model->problem)) {
                        return Html::a($model->problem_id . ' - ' . Html::encode($model->problem->title),
                            ['/problem/view', 'id' => $model->problem_id]);
                    }
                    return $model->problem_id;
                },
                'format' => 'raw'
            ],
            [
                'attribute' => 'contest_id',
                'label' => 'Cuộc thi',
                'value' => function ($model, $key, $index, $column) {
                    if (empty($model->contest_id)) {
                        return '<span class="text-muted">— (bài lẻ)</span>';
                    }
                    $contest = Contest::findOne($model->contest_id);
                    if (!$contest) {
                        return $model->contest_id;
                    }
                    return Html::a($model->contest_id . ' - ' . Html::encode($contest->title),
                        ['/admin/contest/status', 'id' => $model->contest_id]);
                },
                'format' => 'raw'
            ],
            [
                'attribute' => 'result',
                'label' => 'Kết quả',
                'value' => function ($model, $key, $index, $column) {
                    return $model->getResult();
                },
                'format' => 'raw'
            ],
            [
                'attribute' => 'score',
                'label' => 'Điểm',
                'visible' => Yii::$app->setting->get('oiMode')
            ],
            [
                'attribute' => 'time',
                'label' => 'Thời gian',
                'value' => function ($model, $key, $index, $column) {
                    return $model->time . ' MS';
                },
                'format' => 'raw'
            ],
            [
                'attribute' => 'memory',
                'label' => 'Bộ nhớ',
                'value' => function ($model, $key, $index, $column) {
                    return $model->memory . ' KB';
                },
                'format' => 'raw'
            ],
            [
                'attribute' => 'language',
                'label' => 'Ngôn ngữ',
                'value' => function ($model, $key, $index, $column) {
                    return $model->getLang();
                },
                'format' => 'raw'
            ],
            [
                'attribute' => 'hidden',
                'label' => 'Ẩn/hiện',
                'value' => function ($model, $key, $index, $column) {
                    if ($model->hidden) {
                        return '<span class="label label-default">Đang ẩn</span>';
                    }
                    return '<span class="label label-success">Đang hiện</span>';
                },
                'format' => 'raw'
            ],
            [
                'attribute' => 'created_at',
                'label' => 'Thời điểm nộp',
                'format' => 'datetime',
            ],
            [
                'header' => 'Hành động',
                'value' => function ($model, $key, $index, $column) {
                    return $model->getAdminActionButtons(Yii::$app->request->url);
                },
                'format' => 'raw',
                'options' => ['style' => 'min-width: 190px'],
            ],
        ],
    ]); ?>
</div>

<?php

use yii\helpers\Html;
use yii\widgets\ActiveForm;
use yii\bootstrap\Modal;
use app\models\Solution;

$this->title = $model->id . ' - ' . $model->title;
$this->params['breadcrumbs'][] = ['label' => Yii::t('app', 'Problems'), 'url' => ['index']];
$this->params['breadcrumbs'][] = $this->title;

if (!Yii::$app->user->isGuest) {
    $solution->language = Yii::$app->user->identity->language;
}

$model->setSamples();

$loadingImgUrl = Yii::getAlias('@web/images/loading.gif');
$previousProblemID = $model->getPreviousProblemID();
$nextProblemID = $model->getNextProblemID();
$submitLimit = isset($submitLimit) ? intval($submitLimit) : 0;
$usedAttempts = isset($usedAttempts) ? intval($usedAttempts) : 0;
$remainingAttempts = $submitLimit > 0 ? max(0, $submitLimit - $usedAttempts) : 0;
?>

<div class="row">

    <?php if ($this->beginCache('problem-' . $model->id, ['duration' => 300])): ?>

    <div class="col-md-8 problem-view">

        <h3><?= Yii::t('app','Description') ?></h3>
        <div class="content-wrapper">
            <?= Yii::$app->formatter->asMarkdown($model->description) ?>
        </div>

        <h3><?= Yii::t('app', 'Input') ?></h3>
        <div class="content-wrapper">
            <?= Yii::$app->formatter->asMarkdown($model->input) ?>
        </div>

        <h3><?= Yii::t('app', 'Output') ?></h3>
        <div class="content-wrapper">
            <?= Yii::$app->formatter->asMarkdown($model->output) ?>
        </div>

        <h3><?= Yii::t('app', 'Examples') ?></h3>
        <div class="content-wrapper">
            <div class="sample-test">
                <div class="input">
                    <h4><?= Yii::t('app', 'Input') ?></h4>
                    <pre><?= Html::encode($model->sample_input) ?></pre>
                </div>
                <div class="output">
                    <h4><?= Yii::t('app', 'Output') ?></h4>
                    <pre><?= Html::encode($model->sample_output) ?></pre>
                </div>

                <?php if ($model->sample_input_2 != '' || $model->sample_output_2 != ''):?>
                    <div class="input">
                        <h4><?= Yii::t('app', 'Input') ?></h4>
                        <pre><?= Html::encode($model->sample_input_2) ?></pre>
                    </div>
                    <div class="output">
                        <h4><?= Yii::t('app', 'Output') ?></h4>
                        <pre><?= Html::encode($model->sample_output_2) ?></pre>
                    </div>
                <?php endif; ?>

                <?php if ($model->sample_input_3 != '' || $model->sample_output_3 != ''):?>
                    <div class="input">
                        <h4><?= Yii::t('app', 'Input') ?></h4>
                        <pre><?= Html::encode($model->sample_input_3) ?></pre>
                    </div>
                    <div class="output">
                        <h4><?= Yii::t('app', 'Output') ?></h4>
                        <pre><?= Html::encode($model->sample_output_3) ?></pre>
                    </div>
                <?php endif; ?>
            </div>
        </div>

        <?php if (!empty($model->hint)): ?>
            <h3><?= Yii::t('app', 'Hint') ?></h3>
            <div class="content-wrapper">
                <?= Yii::$app->formatter->asMarkdown($model->hint) ?>
            </div>
        <?php endif; ?>

        <?php if (!empty($model->source)): ?>
            <h3><?= Yii::t('app', 'Source') ?></h3>
            <div class="content-wrapper">
                <?= Yii::$app->formatter->asMarkdown($model->source) ?>
            </div>
        <?php endif; ?>
    </div>
    <?php $this->endCache(); ?>
    <?php endif; ?>
    <div class="col-md-4 problem-info">
        <div class="panel panel-default">
            <!-- Table -->
            <table class="table">
                <tbody>
                <tr>
                    <td><?= Yii::t('app', 'Time Limit') ?></td>
                    <td>
                        <?= Yii::t('app', '{t, plural, =1{# second} other{# seconds}}', ['t' => intval($model->time_limit)]); ?>
                    </td>
                </tr>
                <tr>
                    <td><?= Yii::t('app', 'Memory Limit') ?></td>
                    <td><?= $model->memory_limit ?> MB</td>
                </tr>
                <tr>
                    <td>Tỉ lệ accept</td>
                    <td>
                        <?php if ($model->submit > 0): ?>
                            <b><?= (int) round($model->accepted * 100 / $model->submit) ?>%</b>
                            <span class="text-muted">(<?= $model->accepted ?>/<?= $model->submit ?> lượt nộp)</span>
                        <?php else: ?>
                            <span class="text-muted">Chưa có dữ liệu</span>
                        <?php endif; ?>
                    </td>
                </tr>
                </tbody>
            </table>
        </div>

        <?php if (!empty($contestsOf)): ?>
            <div class="alert alert-info">
                <span class="glyphicon glyphicon-tasks"></span>
                Thuộc contest:
                <?php foreach ($contestsOf as $i => $c): ?>
                    <?= $i > 0 ? ' &middot; ' : '' ?><?= Html::a(Html::encode($c['title']), ['/contest/view', 'id' => $c['id']]) ?>
                <?php endforeach; ?>
            </div>
        <?php endif; ?>
        <?php if ($submitLimit > 0): ?>
            <div class="alert <?= $remainingAttempts > 0 ? 'alert-info' : 'alert-warning' ?>">
                Lượt nộp bài: đã dùng <strong><?= $usedAttempts ?>/<?= $submitLimit ?></strong> — còn lại <strong><?= $remainingAttempts ?></strong> lượt.
            </div>
        <?php endif; ?>
        <?php Modal::begin([
            'header' => '<h3>'.Yii::t('app','Submit') . '：' . Html::encode($model->id . '. ' . $model->title) . '</h3>',
            'size' => Modal::SIZE_LARGE,
            'toggleButton' => [
                'label' => '<span class="glyphicon glyphicon-plus"></span> ' . Yii::t('app', 'Submit'),
                'class' => 'btn btn-success'
            ]
        ]); ?>
            <?php if (Yii::$app->user->isGuest): ?>
                <?= app\widgets\login\Login::widget(); ?>
            <?php elseif ($submitLimit > 0 && $remainingAttempts <= 0): ?>
                <div class="alert alert-warning">Bạn đã dùng hết <?= $submitLimit ?>/<?= $submitLimit ?> lượt nộp bài cho bài này. Không thể nộp thêm.</div>
            <?php else: ?>
                <?php $form = ActiveForm::begin(); ?>

                <?= $form->field($solution, 'language')->dropDownList($solution::getLanguageList()) ?>

                <?= $form->field($solution, 'source')->widget('app\widgets\codemirror\CodeMirror'); ?>

                <div class="form-group">
                    <?= Html::submitButton(Yii::t('app', 'Submit'), ['class' => 'btn btn-primary']) ?>
                </div>
                <?php ActiveForm::end(); ?>
            <?php endif; ?>
        <?php Modal::end(); ?>

        <?= Html::a('<span class="glyphicon glyphicon-comment"></span> ' . Yii::t('app', 'Discuss'),
            ['/problem/discuss', 'id' => $model->id],
            ['class' => 'btn btn-info'])
        ?>
        <?php if (!empty($model->solution)): ?>
        <?= Html::a('<span class="glyphicon glyphicon-info-sign"></span> ' . Yii::t('app', 'Editorial'),
            ['/problem/solution', 'id' => $model->id],
            ['class' => 'btn btn-secondary'])
        ?>
        <?php endif; ?>
        <?= Html::a('<span class="glyphicon glyphicon-signal"></span> ' . Yii::t('app', 'Stats'),
            ['/problem/statistics', 'id' => $model->id],
            ['class' => 'btn btn-primary']
        )?>
       
        <hr />

        <?= Html::a('<span class="glyphicon glyphicon-arrow-left"></span> '.Yii::t('app','Prev'),
            $previousProblemID ? ['/problem/view', 'id' => $previousProblemID, 'view' => 'classic'] : 'javascript:void(0);',
            ['class' => 'btn btn-default', 'style' => 'width: 30%', 'disabled' => !$previousProblemID]
        )?>

        <?= Html::a(Yii::t('app','Next').' <span class="glyphicon glyphicon-arrow-right"></span>',
            $nextProblemID ? ['/problem/view', 'id' => $nextProblemID, 'view' => 'classic'] : 'javascript:void(0);',
            ['class' => 'btn btn-default', 'style' => 'width: 30%', 'disabled' => !$nextProblemID]
        )?>

        <?php if (!Yii::$app->user->isGuest && !empty($submissions)): ?>
            <div class="panel panel-default" style="margin-top: 40px">
            <div class="panel-heading"><strong>Bài nộp của tôi — Kết quả &amp; điểm</strong><div><small>Điểm (0–100) hiện ngay tại đây khi hệ thống chấm xong, không cần tải lại trang.</small></div></div>
            <!-- Table -->
            <table class="table">
                <tbody>
                <?php foreach ($submissions as $sub): ?>
                    <tr>
                        <td title="<?= $sub['created_at'] ?>">
                            <?= Yii::$app->formatter->asRelativeTime($sub['created_at']) ?>
                        </td>
                        <td>
                            <?php
                            if ($sub['result'] <= Solution::OJ_WAITING_STATUS) {
                                $waitingHtmlDom = 'waiting="true"';
                                $loadingImg = "<img src=\"{$loadingImgUrl}\">";
                            } else {
                                $waitingHtmlDom = 'waiting="false"';
                                $loadingImg = "";
                            }
                            $innerHtml =  'data-verdict="' . $sub['result'] . '" data-submissionid="' . $sub['id'] . '" ' . $waitingHtmlDom;
                            if ($sub['result'] == Solution::OJ_AC) {
                                $span = '<strong class="text-success"' . $innerHtml . '>' . Solution::getResultList($sub['result']) . '</strong>';
                                echo Html::a($span,
                                    ['/solution/source', 'id' => $sub['id']],
                                    ['onclick' => 'return false', 'data-click' => "solution_info", 'data-pjax' => 0]
                                );
                            } else {
                                $span = '<strong class="text-danger" ' . $innerHtml . '>' . Solution::getResultList($sub['result']) . $loadingImg . '</strong>';
                                echo Html::a($span,
                                    ['/solution/result', 'id' => $sub['id']],
                                    ['onclick' => 'return false', 'data-click' => "solution_info", 'data-pjax' => 0]
                                );
                            }
                            ?>
                        </td>
                        <td>
                            <?php
                            $isWaiting = $sub['result'] <= Solution::OJ_WAITING_STATUS;
                            $scoreVal = intval($sub['score'] ?? 0);
                            $passInfo = trim($sub['pass_info'] ?? '');
                            if ($isWaiting) {
                                $badgeClass = 'label-default';
                                $badgeText = 'Đang chấm…';
                            } elseif ($sub['result'] == Solution::OJ_AC) {
                                $badgeClass = 'label-success';
                                $badgeText = $scoreVal . ' điểm';
                            } elseif ($scoreVal > 0) {
                                $badgeClass = 'label-warning';
                                $badgeText = $scoreVal . ' điểm';
                            } else {
                                $badgeClass = 'label-danger';
                                $badgeText = '0 điểm';
                            }
                            ?>
                            <span class="label <?= $badgeClass ?> score-badge" data-submissionid="<?= $sub['id'] ?>" style="font-size:14px;padding:5px 10px"><?= $badgeText ?></span>
                            <div><small class="pass-info" data-submissionid="<?= $sub['id'] ?>"><?= (!$isWaiting && $passInfo !== '' && $passInfo !== '0/0') ? '(' . Html::encode($passInfo) . ' test đúng)' : '' ?></small></div>
                        </td>
                        <td>
                            <?= Html::a('<span class="glyphicon glyphicon-edit"></span>',
                                ['/solution/source', 'id' => $sub['id']],
                                ['title' => Yii::t('app','View Source Code'), 'onclick' => 'return false', 'data-click' => "solution_info", 'data-pjax' => 0]) ?>
                        </td>
                    </tr>
                <?php endforeach; ?>
                </tbody>
            </table>
        </div>
        <?php endif; ?>
    </div>
</div>

<?php Modal::begin([
    'options' => ['id' => 'solution-info']
]); ?>
    <div id="solution-content">
    </div>
<?php Modal::end(); ?>

<?php
$url = \yii\helpers\Url::toRoute(['/solution/verdict']);
$js = <<<EOF
$('[data-click=solution_info]').click(function() {
    $.ajax({
        url: $(this).attr('href'),
        type:'post',
        error: function(){alert('error');},
        success:function(html){
            $('#solution-content').html(html);
            $('#solution-info').modal('show');
        }   
    });
});

function updateVerdictByKey(submission) {
    $.get({
        url: "{$url}?id=" + submission.attr('data-submissionid'),
        success: function(data) {
            var obj = JSON.parse(data);
            submission.attr("waiting", obj.waiting);
            submission.text(obj.result);
            if (obj.verdict === "4") {
                submission.attr("class", "text-success")
            }
            if (obj.waiting === "true") {
                submission.append('<img src="{$loadingImgUrl}" alt="loading">');
            }
            var scoreBadge = $('.score-badge[data-submissionid="' + submission.attr('data-submissionid') + '"]');
            if (scoreBadge.length && obj.score !== null && typeof obj.score !== 'undefined') {
                if (obj.waiting === "true") {
                    scoreBadge.removeClass().addClass('label label-default score-badge').text('Đang chấm…');
                } else if (String(obj.verdict) === "4") {
                    scoreBadge.removeClass().addClass('label label-success score-badge').text(obj.score + ' điểm');
                } else if (obj.score > 0) {
                    scoreBadge.removeClass().addClass('label label-warning score-badge').text(obj.score + ' điểm');
                } else {
                    scoreBadge.removeClass().addClass('label label-danger score-badge').text('0 điểm');
                }
                var passInfoEl = $('.pass-info[data-submissionid="' + submission.attr('data-submissionid') + '"]');
                if (passInfoEl.length) {
                    passInfoEl.text((obj.waiting !== "true" && obj.pass_info && obj.pass_info !== '0/0') ? '(' + obj.pass_info + ' test đúng)' : '');
                }
            }
        }
    });
}
var waitingCount = $("strong[waiting=true]").length;
if (waitingCount > 0) {
    var interval = null;
    var waitingQueue = [];
    $("strong[waiting=true]").each(function(){
        waitingQueue.push($(this));
    });
    waitingQueue.reverse();
    var testWaitingsDone = function () {
        updateVerdictByKey(waitingQueue[0]);
        var waitingCount = $("strong[waiting=true]").length;
        while (waitingCount < waitingQueue.length) {
            if (waitingCount < waitingQueue.length) {
                waitingQueue.shift();
            }
            if (waitingQueue.length === 0) {
                break;
            }
            updateVerdictByKey(waitingQueue[0]);
            waitingCount = $("strong[waiting=true]").length;
        }
        
        if (interval && waitingCount === 0) {
            clearInterval(interval);
            interval = null;
        }
    }
    interval = setInterval(testWaitingsDone, 2000);
}
EOF;
$this->registerJs($js);
?>

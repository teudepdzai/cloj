<?php

use app\models\Solution;
use yii\helpers\Html;
use yii\widgets\ActiveForm;
use yii\bootstrap\Modal;
use yii\bootstrap\Nav;

$this->title = Html::encode($model->title) . ' - ' . ($problem['title'] ?? null);
$this->params['model'] = $model;

if (!Yii::$app->user->isGuest) {
    $solution->language = Yii::$app->user->identity->language;
}
$problems = $model->problems;
if (empty($problems)) {
    echo 'Please add problem';
    return;
}

$nav = [];
foreach ($problems as $key => $p) {
    $nav[] = [
        'label' => chr(65 + $key),
        'url' => [
            'problem',
            'id' => $model->id,
            'pid' => $key,
        ]
    ];
}
$sample_input = unserialize($problem['sample_input']);
$sample_output = unserialize($problem['sample_output']);
$loadingImgUrl = Yii::getAlias('@web/images/loading.gif');
$submitLimit = isset($submitLimit) ? intval($submitLimit) : 0;
$usedAttempts = isset($usedAttempts) ? intval($usedAttempts) : 0;
$remainingAttempts = $submitLimit > 0 ? max(0, $submitLimit - $usedAttempts) : 0;
?>
<div class="problem-view">
    <div class="text-center">
        <?= Nav::widget([
            'items' => $nav,
            'options' => ['class' => 'pagination']
        ]) ?>
    </div>
    <div class="row">
        <div class="col-md-8 problem-view">
            <?php if ($this->beginCache('contest_problem_view' . $model->id . '_' . $problem['num'] . '_ '. $problem['id'], ['duration' => 300])): ?>
                <h1><?= Html::encode(chr(65 + $problem['num']) . '. ' . $problem['title']) ?></h1>

                <h3><?= Yii::t('app', 'Description') ?></h3>
                <div class="content-wrapper">
                    <?= Yii::$app->formatter->asMarkdown($problem['description']) ?>
                </div>

                <h3><?= Yii::t('app', 'Input') ?></h3>
                <div class="content-wrapper">
                    <?= Yii::$app->formatter->asMarkdown($problem['input']) ?>
                </div>

                <h3><?= Yii::t('app', 'Output') ?></h3>
                <div class="content-wrapper">
                    <?= Yii::$app->formatter->asMarkdown($problem['output']) ?>
                </div>

                <h3><?= Yii::t('app', 'Examples') ?></h3>
                <div class="content-wrapper">
                    <div class="sample-test">
                        <div class="input">
                            <h4><?= Yii::t('app', 'Input') ?></h4>
                            <pre><?= $sample_input[0] ?></pre>
                        </div>
                        <div class="output">
                            <h4><?= Yii::t('app', 'Output') ?></h4>
                            <pre><?= $sample_output[0] ?></pre>
                        </div>

                        <?php if (($sample_input[1] ?? '') != '' || ($sample_output[1] ?? '') != ''):?>
                            <div class="input">
                                <h4><?= Yii::t('app', 'Input') ?></h4>
                                <pre><?= $sample_input[1] ?></pre>
                            </div>
                            <div class="output">
                                <h4><?= Yii::t('app', 'Output') ?></h4>
                                <pre><?= $sample_output[1] ?></pre>
                            </div>
                        <?php endif; ?>

                        <?php if (($sample_input[2] ?? '') != '' || ($sample_output[2] ?? '') != ''):?>
                            <div class="input">
                                <h4><?= Yii::t('app', 'Input') ?></h4>
                                <pre><?= $sample_input[2] ?></pre>
                            </div>
                            <div class="output">
                                <h4><?= Yii::t('app', 'Output') ?></h4>
                                <pre><?= $sample_output[2] ?></pre>
                            </div>
                        <?php endif; ?>
                    </div>
                </div>
                <?php if (!empty($problem['hint'])): ?>
                    <h3><?= Yii::t('app', 'Hint') ?></h3>
                    <div class="content-wrapper">
                        <?= Yii::$app->formatter->asMarkdown($problem['hint']) ?>
                    </div>
                <?php endif; ?>
                <?php $this->endCache(); ?>
            <?php endif; ?>
            <hr>
            <h3 id="submit-code">Nộp bài</h3>
            <?php if ($submitLimit > 0): ?>
                <div class="alert <?= $remainingAttempts > 0 ? 'alert-info' : 'alert-warning' ?>">
                    Lượt nộp bài: đã dùng <strong><?= $usedAttempts ?>/<?= $submitLimit ?></strong> — còn lại <strong><?= $remainingAttempts ?></strong> lượt.
                    <?php if ($remainingAttempts <= 0): ?>
                        <div><strong>Bạn đã dùng hết lượt nộp bài cho bài này.</strong></div>
                    <?php endif; ?>
                </div>
            <?php endif; ?>
            <div class="content-wrapper">
                <?php if ($model->isContestEnd() && time() < strtotime($model->end_time) + 5 * 60): ?>
                    Kỳ thi đã kết thúc. Có thể nộp bài sau khi kết thúc 5 phút.
                <?php elseif ($submitLimit > 0 && $remainingAttempts <= 0): ?>
                    <div class="alert alert-warning">Bạn đã dùng hết <?= $submitLimit ?>/<?= $submitLimit ?> lượt nộp bài cho bài này. Không thể nộp thêm.</div>
                <?php else: ?>
                    <?php if (Yii::$app->user->isGuest): ?>
                        <?= app\widgets\login\Login::widget(); ?>
                    <?php else: ?>
                        <?php $form = ActiveForm::begin(); ?>

                        <?= $form->field($solution, 'language')->dropDownList($solution::getLanguageList()) ?>

                        <?= $form->field($solution, 'source')->widget('app\widgets\codemirror\CodeMirror'); ?>

                        <div class="form-group">
                            <?= Html::submitButton(Yii::t('app', 'Submit'), ['class' => 'btn btn-primary']) ?>
                        </div>
                        <?php ActiveForm::end(); ?>
                    <?php endif; ?>
                <?php endif; ?>
            </div>
        </div>
        <div class="col-md-4 problem-info">
            <div class="panel panel-default">
                <!-- Table -->
                <table class="table">
                    <tbody>
                    <tr>
                        <td><?= Yii::t('app', 'Time Limit') ?></td>
                        <td>
                            <?= Yii::t('app', '{t, plural, =1{# second} other{# seconds}}', ['t' => intval($problem['time_limit'])]); ?>
                        </td>
                    </tr>
                    <tr>
                        <td><?= Yii::t('app', 'Memory Limit') ?></td>
                        <td><?= $problem['memory_limit'] ?> MB</td>
                    </tr>
                    </tbody>
                </table>
            </div>

            <a class="btn btn-success" href="#submit-code">
                <span class="glyphicon glyphicon-plus"></span> <?= Yii::t('app', 'Submit') ?>
            </a>

            <?php if (!Yii::$app->user->isGuest && !empty($submissions)): ?>
            <div class="panel panel-default" style="margin-top: 40px">
                <div class="panel-heading"><strong>Bài nộp của tôi — Kết quả &amp; điểm</strong><div><small>Điểm (0–100) hiện ngay tại đây khi hệ thống chấm xong, không cần tải lại trang.</small></div></div>
                <!-- Table -->
                <table class="table">
                    <tbody>
                    <?php foreach($submissions as $sub): ?>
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
                            // OI 比赛过程中结果不可见
                            if ($model->type == \app\models\Contest::TYPE_OI && !$model->isContestEnd()) {
                                $waitingHtmlDom = 'waiting="false"';
                                $loadingImg = "";
                                $sub['result'] = 0;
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
                            $hideScore = ($model->type == \app\models\Contest::TYPE_OI && !$model->isContestEnd());
                            $isWaiting = $sub['result'] <= Solution::OJ_WAITING_STATUS;
                            $scoreVal = intval($sub['score'] ?? 0);
                            $passInfo = trim($sub['pass_info'] ?? '');
                            if ($hideScore) {
                                $badgeClass = 'label-default';
                                $badgeText = '—';
                                $passInfo = '';
                            } elseif ($isWaiting) {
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
                                ['title' => 'Xem mã nguồn', 'onclick' => 'return false', 'data-click' => "solution_info", 'data-pjax' => 0]) ?>
                        </td>
                    </tr>
                    <?php endforeach; ?>
                    </tbody>
                </table>
            </div>
            <?php endif; ?>
        </div>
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
    console.log("There is waitingCount=" + waitingCount + ", starting submissionsEventCatcher...");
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
        console.log("There is waitingCount=" + waitingCount + ", starting submissionsEventCatcher...");
        
        if (interval && waitingCount === 0) {
            console.log("Stopping submissionsEventCatcher.");
            clearInterval(interval);
            interval = null;
        }
    }
    interval = setInterval(testWaitingsDone, 2000);
}
EOF;
$this->registerJs($js);
?>

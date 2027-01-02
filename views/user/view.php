<?php

use yii\helpers\Html;
use yii\widgets\DetailView;

$this->title = $model->nickname;
$solutionStats = $model->getSolutionStats();
$recentSubmission = $model->getRecentSubmission();
$this->registerJsFile("/js/flot/jquery.flot.js", ['depends' => 'yii\web\JqueryAsset']);
$this->registerJsFile("/js/flot/jquery.flot.time.js", ['depends' => 'yii\web\JqueryAsset']);
$plotJS = <<<EOT
var contests_json = {$contests};
var data1 = new Array();
var data2 = new Array();
var min_score = 6000, max_score = 0;
for (var i in contests_json) {
    if (min_score > contests_json[i].total)
        min_score = contests_json[i].total;
    if (max_score < contests_json[i].total)
        max_score = contests_json[i].total;
    data1.push([
        contests_json[i].start_time * 1000,
        contests_json[i].total,
        contests_json[i].title,
        contests_json[i].rating_change,
        contests_json[i].rank,
        contests_json[i].url
    ]);
    data2.push([
        contests_json[i].start_time * 1000, contests_json[i].total
    ]);
}
var datas = [
    {label: "{$model->username}", data: data1},
    {clickable: false, hoverable: false, color: "red", data: data2}
];

var options = {
    lines: { show: true },
    points: { show: true },
    xaxis: { mode: "time" },
    yaxis: { min: min_score - 400, max: max_score + 600 },
    grid: { hoverable: true }
};

var plot = $.plot($("#placeholder"), datas, options);

function showTooltip(x, y, contents) {
    $('<div id="tooltip">' + contents + '</div>').css( {
        position: 'absolute',
        display: 'none',
        top: y - 20,
        left: x + 10,
        border: '1px solid #fdd',
        padding: '2px',
        'font-size' : '11px',
        'background-color': '#fee',
        opacity: 0.80
    }).appendTo("body").fadeIn(200);
}

var prev = -1;
$("#placeholder").bind("plothover", function (event, pos, item) {
    if (item) {
        if (prev != item.dataIndex) {
            $("#tooltip").remove();
            var params = data1[item.dataIndex];
            var total = params[1];
            var change = params[3] > 0 ? "+" + params[3] : params[3];
            var contestName = params[2];
            var contestUrl = params[5];
            var rank = params[4];
            var html = "= " + total + " (" + change + ")<br/>"
                            + "Rank: " + rank + "<br/>"
                            + "<a href='" + contestUrl + "'>" + contestName + "</a>";
            showTooltip(item.pageX, item.pageY, html);
            setTimeout(function () {
                $("#tooltip").fadeOut(200);
                prev = -1;
            }, 4000);
            prev = item.dataIndex;
        }
    }
});
EOT;
$this->registerJs($plotJS);

?>
<div class="user-view">

    <?php $rankInfo = $model->getRankInfo(); ?>
    <h1><?= $model->getColorName() ?> <small><?= \app\models\User::rankBadgeHtml($rankInfo) ?></small></h1>
    <p class="text-muted">
        Đã giải <b><?= $rankInfo['solved'] ?></b>/<b><?= $rankInfo['total'] ?></b> bài
        (<?= $rankInfo['percent'] ?>%) · Tham gia <b><?= $rankInfo['contests'] ?></b> contest
        · Rating Elo: <b><?= $model->rating === null ? 'Chưa có' : $model->rating ?></b>
        <?php if ($rankInfo['next_title']): ?>
            · Còn <b><?= $rankInfo['need_solved'] ?></b> bài để lên
            <span class="user-<?= Html::encode($rankInfo['next_type']) ?>"><b><?= Html::encode($rankInfo['next_title']) ?></b></span>
        <?php endif; ?>
    </p>
    <hr>
    <h3>Bài nộp theo ngày</h3>
    <?= $this->render('_submission_calendar', ['calendar' => $calendar]) ?>
    <hr>
    <?php if ($model->role != \app\models\User::ROLE_PLAYER): ?>
        <div class="row">
            <div class="col-md-3">
                <?= DetailView::widget([
                    'model' => $model,
                    'attributes' => [
                        'username',
                        'nickname',
                        [
                            'attribute' => Yii::t('app', 'Zalo account'),
                            'value' => function ($model, $widget) {
                                return Html::encode($model->profile->qq_number);
                            },
                            'format' => 'raw'
                        ],
                        [
                            'attribute' => Yii::t('app', 'Major'),
                            'value' => function ($model, $widget) {
                                return Html::encode($model->profile->major);
                            },
                            'format' => 'raw'
                        ],
                        [
                            'attribute' => Yii::t('app', 'Student Number'),
                            'value' => function ($model, $widget) {
                                return $model->profile->student_number;
                            },
                            'format' => 'raw'
                        ]
                    ],
                ]) ?>
            </div>
            <div class="col-md-9">
                <?php if ($contestCnt): ?>
                <div id="placeholder" style="width:100%;height:300px;"></div>
                    <hr>
                <?php endif; ?>
                <p><?=Yii::t('app','Recent Submissions')?></p>
                <div class="list-group">
                    <?php foreach ($recentSubmission as $submission): ?>
                    <a href="<?= \yii\helpers\Url::toRoute(['/solution/detail', 'id' => $submission['id']]) ?>" class="list-group-item">
                        <span>
                            <?= Html::encode($submission['problem_id'] . '. '. $submission['title']) ?>
                        </span>
                        <span style="float: right">
                            <?= \app\models\Solution::getResultList($submission['result']) ?>
                            <?= Yii::$app->formatter->asRelativeTime($submission['created_at']) ?>
                        </span>
                    </a>
                    <?php endforeach; ?>
                </div>
            </div>
        </div>
        <hr>
        <h3><?=Yii::t('app','Problem Solved')?> <small>(<?= count($solutionStats['solved_problem']) ?>)</small></h3>
        <ul>
            <?php foreach ($solutionStats['solved_problem'] as $p): ?>
                <li class="label label-default"><?= Html::a($p, ['/problem/view', 'id' => $p], ['style' => 'color:#fff']) ?></li>
            <?php endforeach; ?>
        </ul>
        <hr>
        <h3><?=Yii::t('app','Problem Unsolved')?> <small>(<?= count($solutionStats['unsolved_problem']) ?>)</small></h3>
        <ul>
            <?php foreach ($solutionStats['unsolved_problem'] as $p): ?>
                <li class="label label-default"><?= Html::a($p, ['/problem/view', 'id' => $p], ['style' => 'color:#fff']) ?></li>
            <?php endforeach; ?>
        </ul>

        <hr>
        <h2><?=Yii::t('app','Stats')?></h2>
        <div class="row">
            <div class="left-list col-md-6">
                <ul class="stat-list">
                    <li>
                        <strong><?=Yii::t('app','Total Submission')?>: </strong><span> <?= $solutionStats['all_count'] ?></span>
                    </li>
                    <li>
                        <strong><?=Yii::t('app','Total Accepted')?>: </strong><span> <?= $solutionStats['ac_count'] ?></span>
                    </li>
                    <li>
                        <strong><?=Yii::t('app','Accepted Rate')?>: </strong>
                        <span>
                            <?= $solutionStats['all_count'] == 0 ? 0 : number_format($solutionStats['ac_count'] / $solutionStats['all_count'] * 100, 2) ?> %
                        </span>
                    </li>
                </ul>
            </div>
            <div class="right-list col-md-6">
                <ul class="stat-list">
                    <li>
                        <strong><?=Yii::t('app','Wrong Answer')?>: </strong><span> <?= $solutionStats['wa_count'] ?></span>
                    </li>
                    <li>
                        <strong><?=Yii::t('app','Time Limit Exceeded')?>: </strong><span> <?= $solutionStats['tle_count'] ?></span>
                    </li>
                    <li>
                        <strong><?=Yii::t('app','Compile Error')?>: </strong><span> <?= $solutionStats['ce_count'] ?></span>
                    </li>
                </ul>
            </div>
        </div>
    <?php else: ?>
        <p>Tên đăng nhập: <?= Html::encode($model->username) ?></p>
        <p>Tài khoản dự thi offline.</p>
    <?php endif; ?>
</div>

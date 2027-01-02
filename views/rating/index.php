<?php

use yii\helpers\Html;
use app\models\User;

$this->title = Yii::t('app', 'Rating');
$tiers = User::RANK_TIERS;
$totalProblems = User::getTotalVisibleProblems();
$threshold = function ($ratio) {
    return rtrim(rtrim(number_format($ratio * 100, 2, '.', ''), '0'), '.');
};
?>
<p style="text-align: center">
    <?= Html::a(Yii::t('app', 'Total Problem Solved'), ['problem'], ['class' => 'btn btn-secondary']) ?>
    <?= Html::a(Yii::t('app', 'Rating'), ['index'], ['class' => 'btn btn-primary']) ?>
</p>
<div class="rating-index">
    <div class="row"><div class="col-md-8 col-md-offset-2"><div class="alert alert-info" style="margin-top: 10px">
        <b>Hệ thống xếp hạng kiểu CodeFun:</b> danh hiệu và màu tên tính theo tỉ lệ
        <b>số bài đã giải / tổng số bài hiển thị</b> (hiện có <b><?= $totalProblems ?></b> bài).
        <ul style="margin: 6px 0 0 0">
            <?php foreach ($tiers as $tier): ?>
                <li>
                    <span class="user-<?= Html::encode($tier['type']) ?>"><b><?= Html::encode($tier['title']) ?></b></span>:
                    từ <b><?= $threshold($tier['min_ratio']) ?>%</b> số bài
                </li>
            <?php endforeach; ?>
        </ul>
    </div></div></div>
    <div class="row">
        <div class="col-md-8 col-md-offset-2">
            <div class="row rating-top">
                <?php if (isset($top3users[1])): ?>
                <div class="col-md-4 col-xs-4">
                    <div class="rating-two">
                        2
                    </div>
                    <h3 class="rating-two-name"><?= Html::a($top3users[1]->colorName, ['/user/view', 'id' => $top3users[1]->id]) ?></h3>
                    <?php $r1 = $top3users[1]->getRankInfo(); ?>
                    <div><?= User::rankBadgeHtml($r1) ?></div>
                    <div><?= $r1['solved'] ?>/<?= $r1['total'] ?> bài (<?= $r1['percent'] ?>%)</div>
                </div>
                <?php endif; ?>
                <div class="col-md-4 col-xs-4">
                    <div class="rating-one">
                        1
                    </div>
                    <h3 class="rating-one-name"><?= Html::a($top3users[0]->colorName, ['/user/view', 'id' => $top3users[0]->id]) ?></h3>
                    <?php $r0 = $top3users[0]->getRankInfo(); ?>
                    <div><?= User::rankBadgeHtml($r0) ?></div>
                    <div><?= $r0['solved'] ?>/<?= $r0['total'] ?> bài (<?= $r0['percent'] ?>%)</div>
                </div>
                <?php if (isset($top3users[2])): ?>
                <div class="col-md-4 col-xs-4">
                    <div class="rating-three">
                        3
                    </div>
                    <h3 class="rating-three-name"><?= Html::a($top3users[2]->colorName, ['/user/view', 'id' => $top3users[2]->id]) ?></h3>
                    <?php $r2 = $top3users[2]->getRankInfo(); ?>
                    <div><?= User::rankBadgeHtml($r2) ?></div>
                    <div><?= $r2['solved'] ?>/<?= $r2['total'] ?> bài (<?= $r2['percent'] ?>%)</div>
                </div>
                <?php endif; ?>
            </div>
            <hr>
            <div class="table-responsive">
                <table class="table rating-table">
                    <thead>
                    <tr>
                        <th>#</th>
                        <th><?= Yii::t('app','User')?></th>
                        <th>Danh hiệu</th>
                        <th>Đã giải</th>
                        <th>Tỉ lệ</th>
                        <th>Contest</th>
                    </tr>
                    </thead>
                    <tbody>
                    <?php foreach ($users as $k => $user): ?>
                        <?php $num = $k + $currentPage * $defaultPageSize + 1; ?>
                        <?php $ri = $user->getRankInfo(); ?>
                        <tr>
                            <th scope="row"><?= $num ?></th>
                            <td>
                                <?= Html::a($user->colorName, ['/user/view', 'id' => $user->id]) ?>
                            </td>
                            <td>
                                <?= User::rankBadgeHtml($ri) ?>
                            </td>
                            <td><?= $ri['solved'] ?>/<?= $ri['total'] ?></td>
                            <td><?= $ri['percent'] ?>%</td>
                            <td><?= $ri['contests'] ?></td>
                        </tr>
                    <?php endforeach; ?>
                    </tbody>
                </table>
            </div>
            <?= \yii\widgets\LinkPager::widget(['pagination' => $pages]) ?>
        </div>
    </div>
</div>

<?php

use app\models\User;
use yii\helpers\Html;

$this->title = Yii::t('app', 'Rating');
$tiers = User::RANK_TIERS;
$totalProblems = User::getTotalVisibleProblems();
$threshold = function ($ratio) {
    return rtrim(rtrim(number_format($ratio * 100, 2, '.', ''), '0'), '.');
};
?>
<p style="text-align: center">
    <?= Html::a(Yii::t('app', 'Total Problem Solved'), ['problem'], ['class' => 'btn btn-primary']) ?>
    <?= Html::a(Yii::t('app', 'Rating'), ['index'], ['class' => 'btn btn-secondary']) ?>
</p>
<div class="rating-index">
    <div class="row">
        <div class="col-md-8 col-md-offset-2">
            <div class="row rating-top">
                <?php if (isset($top3users[1])): ?>
                <div class="col-md-4 col-xs-4">
                    <div class="rating-two">
                        2
                    </div>
                    <h3 class="rating-two-name">
                        <?= Html::a(User::getColorNameBySolved($top3users[1]['nickname'], $top3users[1]['solved'], $top3users[1]['role'] ?? null, $top3users[1]['rating'] ?? null), ['/user/view', 'id' => $top3users[1]['id']]) ?>
                    </h3>
                    <span><?= $top3users[1]['solved'] ?> bài</span>
                </div>
                <?php endif; ?>
                <?php if (isset($top3users[0])): ?>
                <div class="col-md-4 col-xs-4">
                    <div class="rating-one">
                        1
                    </div>
                    <h3 class="rating-one-name">
                        <?= Html::a(User::getColorNameBySolved($top3users[0]['nickname'], $top3users[0]['solved'], $top3users[0]['role'] ?? null, $top3users[0]['rating'] ?? null), ['/user/view', 'id' => $top3users[0]['id']]) ?>
                    </h3>
                    <span><?= $top3users[0]['solved'] ?> bài</span>
                </div>
                <?php endif; ?>
                <?php if (isset($top3users[2])): ?>
                <div class="col-md-4 col-xs-4">
                    <div class="rating-three">
                        3
                    </div>
                    <h3 class="rating-three-name">
                        <?= Html::a(User::getColorNameBySolved($top3users[2]['nickname'], $top3users[2]['solved'], $top3users[2]['role'] ?? null, $top3users[2]['rating'] ?? null), ['/user/view', 'id' => $top3users[2]['id']]) ?>
                    </h3>
                    <span><?= $top3users[2]['solved'] ?> bài</span>
                </div>
                <?php endif; ?>
            </div>
            <hr>
            <div class="alert alert-info" style="font-size: 13px">
                <b>Hệ thống xếp hạng kiểu CodeFun:</b> danh hiệu và màu tên tính theo tỉ lệ
                <b>số bài đã giải / tổng số bài hiển thị</b> (hiện có <b><?= $totalProblems ?></b> bài):
                <?= implode(' · ', array_map(function ($tier) use ($threshold) {
                    return '<span class="user-' . Html::encode($tier['type']) . '"><b>'
                        . Html::encode($tier['title']) . '</b></span> ≥ ' . $threshold($tier['min_ratio']) . '%';
                }, $tiers)) ?>.
            </div>
            <div class="table-responsive">
                <table class="table">
                    <thead>
                    <tr>
                        <th>#</th>
                        <th width="200"><?= Yii::t('app','User')?></th>
                        <th><?= Yii::t('app','Total Problem Solved')?></th>
                        <th>Contest</th>
                        <th>Danh hiệu</th>
                    </tr>
                    </thead>
                    <tbody>
                    <?php foreach ($users as $k => $user): ?>
                        <?php $num = $k + $currentPage * $defaultPageSize + 1; ?>
                        <?php
                        $uObj = User::findOne($user['id']);
                        $ri = $uObj ? $uObj->getRankInfo() : null;
                        ?>
                        <tr>
                            <th scope="row"><?= $num ?></th>
                            <td>
                                <?= Html::a(User::getColorNameBySolved($user['nickname'], $user['solved'], $user['role'] ?? null, $user['rating'] ?? null), ['/user/view', 'id' => $user['id']]) ?>
                            </td>
                            <td>
                                <?= $user['solved'] ?>
                            </td>
                            <td><?= $ri ? $ri['contests'] : 0 ?></td>
                            <td><?= $ri ? User::rankBadgeHtml($ri) : '—' ?></td>
                        </tr>
                    <?php endforeach; ?>
                    </tbody>
                </table>
            </div>
            <?= \yii\widgets\LinkPager::widget(['pagination' => $pages]) ?>
        </div>
    </div>
</div>

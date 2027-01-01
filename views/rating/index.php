<?php

use yii\helpers\Html;

$this->title = Yii::t('app', 'Rating');
?>
<p style="text-align: center">
    <?= Html::a(Yii::t('app', 'Total Problem Solved'), ['problem'], ['class' => 'btn btn-secondary']) ?>
    <?= Html::a(Yii::t('app', 'Rating'), ['index'], ['class' => 'btn btn-primary']) ?>
</p>
<div class="rating-index">
    <div class="row"><div class="col-md-8 col-md-offset-2"><div class="alert alert-info" style="margin-top: 10px">
        <b>Danh hiệu được tính theo một trong ba cách:</b>
        <ul style="margin: 6px 0 0 0">
            <li>Theo số bài đã giải: <?= implode(' · ', array_map(function ($t) {
                return $t['solved'] . '+ bài → ' . Html::encode($t['title']);
            }, \app\models\User::RANK_TIERS)) ?>.</li>
            <li>Theo số contest đã tham gia: <?= implode(' · ', array_map(function ($t) {
                return $t['contests'] . '+ contest → ' . Html::encode($t['title']);
            }, \app\models\User::RANK_TIERS)) ?>.</li>
            <li>Theo rating Elo sau các contest có tính điểm (bậc cao nhất đạt được sẽ được tính).</li>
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
                    <span><?= \app\models\User::rankBadgeHtml($r1) ?></span>
                    <span><?= $top3users[1]->rating === null ? '—' : $top3users[1]->rating ?></span>
                </div>
                <?php endif; ?>
                <div class="col-md-4 col-xs-4">
                    <div class="rating-one">
                        1
                    </div>
                    <h3 class="rating-one-name"><?= Html::a($top3users[0]->colorName, ['/user/view', 'id' => $top3users[0]->id]) ?></h3>
                    <?php $r0 = $top3users[0]->getRankInfo(); ?>
                    <span><?= \app\models\User::rankBadgeHtml($r0) ?></span>
                    <span><?= $top3users[0]->rating === null ? '—' : $top3users[0]->rating ?></span>
                </div>
                <?php if (isset($top3users[2])): ?>
                <div class="col-md-4 col-xs-4">
                    <div class="rating-three">
                        3
                    </div>
                    <h3 class="rating-three-name"><?= Html::a($top3users[2]->colorName, ['/user/view', 'id' => $top3users[2]->id]) ?></h3>
                    <?php $r2 = $top3users[2]->getRankInfo(); ?>
                    <span><?= \app\models\User::rankBadgeHtml($r2) ?></span>
                    <span><?= $top3users[2]->rating === null ? '—' : $top3users[2]->rating ?></span>
                </div>
                <?php endif; ?>
            </div>
            <hr>
            <div class="table-responsive">
                <table class="table">
                    <thead>
                    <tr>
                        <th>#</th>
                        <th><?= Yii::t('app','User')?></th>
                        <th>Rating</th>
                        <th>Danh hiệu</th>
                        <th>Số bài</th>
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
                                <?= $user->rating === null ? '<span class="text-muted">—</span>' : $user->rating ?>
                            </td>
                            <td>
                                <?= \app\models\User::rankBadgeHtml($ri) ?>
                            </td>
                            <td><?= $ri['solved'] ?></td>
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

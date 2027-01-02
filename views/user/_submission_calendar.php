<?php

use yii\helpers\Html;

/** @var array $calendar */
$weeksData = $calendar['weeks'];
$monthLabels = $calendar['month_labels'];
$weekCount = count($weeksData);
$gridWidth = $weekCount * 14 - 3;
?>
<div class="submission-calendar">
    <div class="calendar-head">
        <span class="calendar-total">
            Tổng cộng <b><?= (int) $calendar['total'] ?></b> bài nộp trong 12 tháng qua
        </span>
        <span class="text-muted small">
            (<?= Html::encode($calendar['start']->format('d/m/Y')) ?> – <?= Html::encode($calendar['end']->format('d/m/Y')) ?>)
        </span>
    </div>
    <div class="calendar-scroll">
        <div class="calendar-inner">
            <div class="calendar-months" style="width: <?= (int) $gridWidth ?>px">
                <?php foreach ($monthLabels as $weekIndex => $label): ?>
                    <span class="calendar-month" style="left: <?= (int) $weekIndex * 14 ?>px"><?= Html::encode($label) ?></span>
                <?php endforeach; ?>
            </div>
            <div class="calendar-body">
                <div class="calendar-weekdays" aria-hidden="true">
                    <span></span>
                    <span>T2</span>
                    <span></span>
                    <span>T4</span>
                    <span></span>
                    <span>T6</span>
                    <span></span>
                </div>
                <div class="calendar-grid" role="img" aria-label="Lịch nộp bài theo ngày trong 12 tháng qua">
                    <?php foreach ($weeksData as $week): ?>
                        <?php foreach ($week as $day): ?>
                            <?php if ($day['future']): ?>
                                <span class="calendar-cell future"></span>
                            <?php else: ?>
                                <span class="calendar-cell level-<?= (int) $day['level'] ?>"
                                      data-date="<?= Html::encode($day['date']) ?>"
                                      data-count="<?= (int) $day['count'] ?>"
                                      title="<?= (int) $day['count'] ?> bài nộp ngày <?= Html::encode($day['label']) ?>"></span>
                            <?php endif; ?>
                        <?php endforeach; ?>
                    <?php endforeach; ?>
                </div>
            </div>
        </div>
    </div>
    <div class="calendar-legend">
        <span>Ít</span>
        <span class="calendar-cell level-0"></span>
        <span class="calendar-cell level-1"></span>
        <span class="calendar-cell level-2"></span>
        <span class="calendar-cell level-3"></span>
        <span class="calendar-cell level-4"></span>
        <span>Nhiều</span>
    </div>
</div>

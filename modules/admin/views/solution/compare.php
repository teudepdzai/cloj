<?php

use yii\helpers\Html;
use yii\helpers\Url;
use app\models\Solution;

/* @var $this yii\web\View */
/* @var $a Solution|null */
/* @var $b Solution|null */
/* @var $infoA \app\models\SolutionInfo|null */
/* @var $infoB \app\models\SolutionInfo|null */
/* @var $idA */
/* @var $idB */

$this->title = 'So sánh 2 bài nộp';

$verdictBadge = function ($v) {
    if ($v === null || $v === '') {
        return '<span class="label label-default">—</span>';
    }
    $v = (int) $v;
    if ($v == Solution::OJ_AC) {
        $cls = 'success';
    } elseif ($v == Solution::OJ_CE) {
        $cls = 'warning';
    } elseif ($v >= 4) {
        $cls = 'danger';
    } else {
        $cls = 'default';
    }
    $list = Solution::getResultList();
    return '<span class="label label-' . $cls . '">' . Html::encode($list[$v] ?? ('#' . $v)) . '</span>';
};

$parse = function ($info) {
    if ($info === null || empty($info->run_info)) {
        return null;
    }
    $j = json_decode($info->run_info, true);
    return is_array($j) ? $j : null;
};
$jA = $parse($infoA);
$jB = $parse($infoB);

$langs = Solution::getLanguageList();

$card = function ($sol, $info, $label, $j) use ($verdictBadge, $langs) {
    if ($sol === null) {
        return '<div class="col-md-6"><div class="well text-center" style="margin-bottom:10px">'
            . '<h3>Bài nộp ' . $label . '</h3><p class="text-muted">Chưa chọn (nhập mã bài nộp ở trên)</p></div></div>';
    }
    $problem = $sol->problem;
    $user = $sol->user;
    $score = $j ? array_sum(array_map(function ($st) {
        return (int) ($st['score'] ?? 0);
    }, $j['subtasks'] ?? [])) : null;
    return '<div class="col-md-6"><div class="well" style="margin-bottom:10px">'
        . '<h4 style="margin-top:0">Bài nộp ' . $label . ': '
        . Html::a('#' . $sol->id, ['/solution/detail', 'id' => $sol->id]) . '</h4>'
        . '<table class="table table-condensed" style="margin-bottom:0"><tbody>'
        . '<tr><td>Bài tập</td><td>' . ($problem ? Html::a(Html::encode($problem->title), ['/problem/view', 'id' => $problem->id]) : '—') . '</td></tr>'
        . '<tr><td>Người nộp</td><td>' . ($user ? Html::a(Html::encode($user->nickname), ['/user/view', 'id' => $user->id]) : '—') . '</td></tr>'
        . '<tr><td>Ngôn ngữ</td><td>' . Html::encode($langs[$sol->language] ?? ('#' . $sol->language)) . '</td></tr>'
        . '<tr><td>Kết quả</td><td>' . $verdictBadge($sol->result)
        . ' &nbsp;Điểm: <b>' . ($score ?? (int) $sol->score) . '</b>'
        . ($sol->pass_info ? ' <span class="text-muted">(' . Html::encode($sol->pass_info) . ')</span>' : '') . '</td></tr>'
        . '<tr><td>Nộp lúc</td><td>' . Html::encode($sol->created_at) . '</td></tr>'
        . '</tbody></table></div></div>';
};
?>
<div class="solution-compare">
    <h1><?= Html::encode($this->title) ?></h1>

    <form method="get" class="form-inline" style="margin-bottom: 15px">
        <div class="form-group">
            <label>Bài nộp A:</label>
            <?= Html::textInput('a', $idA, ['class' => 'form-control', 'style' => 'width: 110px', 'placeholder' => 'mã bài nộp']) ?>
        </div>
        &nbsp;
        <div class="form-group">
            <label>Bài nộp B:</label>
            <?= Html::textInput('b', $idB, ['class' => 'form-control', 'style' => 'width: 110px', 'placeholder' => 'mã bài nộp']) ?>
        </div>
        &nbsp;
        <?= Html::submitButton('<span class="glyphicon glyphicon-sort"></span> So sánh', ['class' => 'btn btn-primary']) ?>
    </form>

    <?php if ($a === null && $b === null): ?>
        <p class="text-muted">
            Nhập mã hai bài nộp (cùng một bài tập nếu muốn so điểm từng test) rồi bấm <b>So sánh</b>.
            Mã bài nộp xem ở <a href="<?= Url::to(['/admin/solution/index']) ?>">Quản lý bài nộp</a>
            hoặc trên trang chi tiết bài nộp.
        </p>
    <?php else: ?>
        <div class="row">
            <?= $card($a, $infoA, 'A', $jA) ?>
            <?= $card($b, $infoB, 'B', $jB) ?>
        </div>

        <?php if ($a !== null && $b !== null && $a->problem_id == $b->problem_id): ?>
            <?php if ($jA !== null && $jB !== null): ?>
                <?php
                $subsA = $jA['subtasks'] ?? [];
                $subsB = $jB['subtasks'] ?? [];
                $nSub = max(count($subsA), count($subsB));
                $totalA = 0;
                $totalB = 0;
                foreach ($subsA as $st) {
                    $totalA += (int) ($st['score'] ?? 0);
                }
                foreach ($subsB as $st) {
                    $totalB += (int) ($st['score'] ?? 0);
                }
                ?>
                <div class="table-responsive">
                    <table class="table table-bordered">
                        <thead>
                        <tr>
                            <th style="width: 180px">Subtask / Test</th>
                            <th class="text-center">Bài A</th>
                            <th class="text-center">Bài B</th>
                            <th class="text-center" style="width: 90px">Khác biệt?</th>
                        </tr>
                        </thead>
                        <tbody>
                        <?php for ($i = 0; $i < $nSub; $i++): ?>
                            <?php
                            $sa = $subsA[$i] ?? null;
                            $sb = $subsB[$i] ?? null;
                            $scoreA = $sa === null ? null : (int) ($sa['score'] ?? 0);
                            $scoreB = $sb === null ? null : (int) ($sb['score'] ?? 0);
                            $totalA += 0;
                            $casesA = $sa['cases'] ?? [];
                            $casesB = $sb['cases'] ?? [];
                            $nCase = max(count($casesA), count($casesB));
                            $subDiff = ($scoreA !== $scoreB);
                            ?>
                            <tr class="<?= $subDiff ? 'danger' : 'active' ?>">
                                <th>Subtask <?= $i + 1 ?></th>
                                <td class="text-center"><b><?= $scoreA === null ? '—' : $scoreA ?></b> điểm</td>
                                <td class="text-center"><b><?= $scoreB === null ? '—' : $scoreB ?></b> điểm</td>
                                <td class="text-center"><?= $subDiff ? '<span class="label label-danger">KHÁC</span>' : '<span class="label label-success">giống</span>' ?></td>
                            </tr>
                            <?php for ($j = 0; $j < $nCase; $j++): ?>
                                <?php
                                $ca = $casesA[$j] ?? null;
                                $cb = $casesB[$j] ?? null;
                                $va = $ca === null ? null : ($ca['verdict'] ?? null);
                                $vb = $cb === null ? null : ($cb['verdict'] ?? null);
                                $diff = ($va !== $vb);
                                $fmt = function ($c) {
                                    if ($c === null) {
                                        return '—';
                                    }
                                    $t = isset($c['time']) ? $c['time'] . 'ms' : '?';
                                    $m = isset($c['memory']) ? round($c['memory'] / 1024, 1) . 'MB' : '?';
                                    return $t . ' · ' . $m;
                                };
                                ?>
                                <tr class="<?= $diff ? 'warning' : '' ?>">
                                    <td style="padding-left: 25px">Test <?= $j + 1 ?></td>
                                    <td class="text-center"><?= $verdictBadge($va) ?><br><small class="text-muted"><?= $fmt($ca) ?></small></td>
                                    <td class="text-center"><?= $verdictBadge($vb) ?><br><small class="text-muted"><?= $fmt($cb) ?></small></td>
                                    <td class="text-center"><?= $diff ? '<span class="label label-warning">khác</span>' : '' ?></td>
                                </tr>
                            <?php endfor; ?>
                        <?php endfor; ?>
                        <tr class="<?= $totalA != $totalB ? 'danger' : 'success' ?>">
                            <th>Tổng điểm</th>
                            <th class="text-center"><?= $totalA ?></th>
                            <th class="text-center"><?= $totalB ?></th>
                            <th class="text-center"><?= $totalA != $totalB ? ('Δ ' . ($totalA - $totalB > 0 ? '+' : '') . ($totalA - $totalB)) : '=' ?></th>
                        </tr>
                        </tbody>
                    </table>
                </div>
                <p class="text-muted">Dòng đỏ: subtask/test có kết quả khác nhau. Cột "Bài A/B" hiển thị verdict, thời gian chạy và bộ nhớ.</p>
            <?php else: ?>
                <div class="alert alert-info">
                    Chưa có dữ liệu chi tiết từng test để so sánh (bài nộp chưa được chấm, đang chờ chấm,
                    hoặc là bài nộp cũ không lưu run_info). Thông tin tổng quan ở trên vẫn so sánh được.
                </div>
            <?php endif; ?>
        <?php elseif ($a !== null && $b !== null): ?>
            <div class="alert alert-warning">
                Hai bài nộp thuộc <b>hai bài tập khác nhau</b> nên không thể so điểm từng test —
                chỉ so sánh thông tin tổng quan ở trên.
            </div>
        <?php endif; ?>
    <?php endif; ?>
</div>

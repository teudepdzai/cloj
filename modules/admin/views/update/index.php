<?php

use yii\helpers\Html;

/* @var $this yii\web\View */
/* @var $changelog string|null */
/* @var $error string|null */

$this->title = Yii::t('app', 'Update');
?>

<div class="update-index">

    <h1><?= Html::encode($this->title) ?></h1>

    <?php if ($error !== null): ?>
        <div class="alert alert-warning"><?= Html::encode($error) ?></div>
    <?php endif; ?>

    <?php if (!empty($changelog)): ?>
        <div class="panel panel-default">
            <div class="panel-body">
                <pre style="white-space: pre-wrap; word-break: break-word;"><?= Html::encode($changelog) ?></pre>
            </div>
        </div>
    <?php elseif ($error === null): ?>
        <p>Chưa có thông tin cập nhật mới.</p>
    <?php endif; ?>

</div>

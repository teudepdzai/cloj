<?php

use yii\helpers\Html;
use yii\bootstrap\ActiveForm;
use app\models\Contest;

$contestList = ['' => 'Tất cả cuộc thi (kể cả bài lẻ)'];
foreach (Contest::find()->orderBy(['id' => SORT_DESC])->all() as $contest) {
    $contestList[$contest->id] = $contest->id . ' - ' . $contest->title;
}

?>

<div class="solution-search">

    <?php $form = ActiveForm::begin([
        'action' => ['index'],
        'method' => 'get',
        'options' => [
            'class' => 'form-inline',
            'data-pjax' => 1
        ],
    ]); ?>

    <?= $form->field($model, 'problem_id', [
        'template' => "{label}\n<div class=\"input-group\"><span class=\"input-group-addon\"><span class='glyphicon glyphicon-sunglasses'></span></span>{input}</div>",
    ])->textInput(['maxlength' => 128, 'autocomplete'=>'off', 'placeholder' => Yii::t('app', 'Problem ID')])->label(false) ?>

    <?= $form->field($model, 'username', [
        'template' => "{label}\n<div class=\"input-group\"><span class=\"input-group-addon\"><span class='glyphicon glyphicon-user'></span></span>{input}</div>",
    ])->textInput(['maxlength' => 128, 'autocomplete'=>'off', 'placeholder' => Yii::t('app', 'User')])->label(false) ?>

    <?= $form->field($model, 'contest_id', [
        'template' => "{label}\n<div class=\"input-group\"><span class=\"input-group-addon\">" . Yii::t('app', 'Contest') . "</span>{input}</div>",
    ])->dropDownList($contestList)->label(false) ?>

    <?= $form->field($model, 'result', [
        'template' => "{label}\n<div class=\"input-group\"><span class=\"input-group-addon\">" . Yii::t('app', 'Result') . "</span>{input}</div>",
    ])->dropDownList($model::getResultList())->label(false) ?>

    <?= $form->field($model, 'language', [
        'template' => "{label}\n<div class=\"input-group\"><span class=\"input-group-addon\">" . Yii::t('app', 'Lang') . "</span>{input}</div>",
    ])->dropDownList($model::getLanguageList())->label(false) ?>

    <?php if (!Yii::$app->user->isGuest && Yii::$app->user->identity->isAdmin()): ?>
    <?= $form->field($model, 'hidden', [
        'template' => "{label}\n<div class=\"input-group\"><span class=\"input-group-addon\">Ẩn/hiện</span>{input}</div>",
    ])->dropDownList(['' => 'Tất cả', 0 => 'Đang hiện', 1 => 'Đang ẩn'])->label(false) ?>
    <?php endif; ?>

    <div class="form-group">
        <?= Html::submitButton(Yii::t('app', 'Search'), ['class' => 'btn btn-primary']) ?>
        <?= Html::resetButton(Yii::t('app', 'Reset'), ['class' => 'btn btn-default']) ?>
    </div>

    <?php ActiveForm::end(); ?>

</div>

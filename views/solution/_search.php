<?php

use yii\helpers\Html;
use yii\bootstrap\ActiveForm;
use app\models\Contest;

$contestList = ['' => Yii::t('app', 'All contests (incl. standalone)')];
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

    <div class="form-group">
        <?= Html::submitButton(Yii::t('app', 'Search'), ['class' => 'btn btn-primary']) ?>
        <?= Html::resetButton(Yii::t('app', 'Reset'), ['class' => 'btn btn-default']) ?>
    </div>

    <?php ActiveForm::end(); ?>

</div>

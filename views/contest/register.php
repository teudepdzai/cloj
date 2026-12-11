<?php

use yii\helpers\Html;

/* @var $this yii\web\View */
/* @var $model app\models\Contest */

$this->title = $model->title;
$this->params['breadcrumbs'][] = ['label' => Yii::t('app', 'Contest'), 'url' => ['/contest/index']];
$this->params['breadcrumbs'][] = $this->title;
?>

<h2>Sắp tham gia: <?= Html::encode($model->title) ?></h2>

<h4>Thỏa thuận tham gia</h4>
<p>1. Không chia sẻ lời giải với người khác.</p>
<p>2. Không phá hoại hoặc tấn công hệ thống chấm bài dưới bất kỳ hình thức nào.</p>

<?= Html::a(Yii::t('app', 'Agree above and register'), ['/contest/register', 'id' => $model->id, 'register' => 1]) ?>

<?php

namespace app\modules\admin\controllers;

use Yii;
use yii\web\Controller;
use yii\helpers\ArrayHelper;
use yii\filters\AccessControl;
use app\components\AccessRule;
use app\models\User;

class UpdateController extends Controller
{
    public $layout = 'main';

    public function behaviors()
    {
        return [
            'access' => [
                'class' => AccessControl::className(),
                'ruleConfig' => [
                    'class' => AccessRule::className(),
                ],
                'rules' => [
                    [
                        'allow' => true,

                        'roles' => [
                            User::ROLE_ADMIN
                        ],
                    ],
                ],
            ],
        ];
    }

    public function actionIndex()
    {
        $changelog = null;
        $error = null;
        $context = stream_context_create([
            'http' => [
                'timeout' => 5,
                'header' => "User-Agent: CLOJ-Judge\r\n",
            ],
        ]);
        $content = @file_get_contents('https://raw.githubusercontent.com/VietThienTran/onlinejudge/master/CHANGELOG.md', false, $context);
        if ($content === false || $content === '') {
            $error = 'Không kiểm tra được thông báo cập nhật mới nhất (mạng hoặc GitHub không truy cập được).';
        } else {
            $changelog = $content;
        }
        return $this->render('index', [
            'changelog' => $changelog,
            'error' => $error,
        ]);
    }
}

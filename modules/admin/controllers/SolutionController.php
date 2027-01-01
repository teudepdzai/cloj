<?php

namespace app\modules\admin\controllers;

use Yii;
use yii\web\Controller;
use yii\web\NotFoundHttpException;
use yii\filters\AccessControl;
use yii\filters\VerbFilter;
use app\components\AccessRule;
use app\models\User;
use app\models\Solution;
use app\models\SolutionInfo;
use app\models\SolutionSearch;
use app\models\Contest;

class SolutionController extends Controller
{
    public $layout = 'main';

    public function behaviors()
    {
        return [
            'verbs' => [
                'class' => VerbFilter::className(),
                'actions' => [
                    'rejudge' => ['POST'],
                    'delete' => ['POST'],
                    'hide' => ['POST'],
                ],
            ],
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
        $searchModel = new SolutionSearch();
        $contests = Contest::find()->select(['id', 'title'])->orderBy(['id' => SORT_DESC])->all();
        $contestList = ['' => 'Tất cả cuộc thi (kể cả bài lẻ)'];
        foreach ($contests as $contest) {
            $contestList[$contest->id] = $contest->id . ' - ' . $contest->title;
        }

        return $this->render('index', [
            'searchModel' => $searchModel,
            'dataProvider' => $searchModel->search(Yii::$app->request->queryParams),
            'contestList' => $contestList,
        ]);
    }

    public function actionRejudge($id)
    {
        $model = $this->findModel($id);
        $transaction = Yii::$app->db->beginTransaction();
        try {
            SolutionInfo::deleteAll(['solution_id' => $model->id]);
            Solution::updateAll([
                'result' => Solution::OJ_WT0,
                'time' => 0,
                'memory' => 0,
                'score' => 0,
                'pass_info' => '',
                'judgetime' => null,
            ], ['id' => $model->id]);
            Solution::refreshProblemStatistics($model->problem_id);
            $transaction->commit();
        } catch (\Exception $e) {
            $transaction->rollBack();
            throw $e;
        }
        Yii::$app->cache->flush();
        Yii::$app->session->setFlash('success', 'Đã đưa bài nộp vào hàng đợi chấm lại.');
        return $this->redirect($this->getReturnUrl());
    }

    public function actionDelete($id)
    {
        $model = $this->findModel($id);
        $problemId = $model->problem_id;
        $transaction = Yii::$app->db->beginTransaction();
        try {
            SolutionInfo::deleteAll(['solution_id' => $model->id]);
            Solution::deleteAll(['id' => $model->id]);
            Solution::refreshProblemStatistics($problemId);
            $transaction->commit();
        } catch (\Exception $e) {
            $transaction->rollBack();
            throw $e;
        }
        Yii::$app->cache->flush();
        Yii::$app->session->setFlash('success', 'Đã xóa bài nộp.');
        $return = $this->getReturnUrl();
        if (is_string($return) && strpos($return, '/solution/detail') === 0) {
            $return = ['index'];
        }
        return $this->redirect($return);
    }

    public function actionHide($id, $hidden = 1)
    {
        $model = $this->findModel($id);
        $hidden = intval($hidden) ? 1 : 0;
        Solution::updateAll(['hidden' => $hidden], ['id' => $model->id]);
        Yii::$app->cache->flush();
        Yii::$app->session->setFlash('success', $hidden
            ? 'Đã ẩn bài nộp.'
            : 'Đã hiện lại bài nộp.');
        return $this->redirect($this->getReturnUrl());
    }

    public function actionCompare($a = null, $b = null)
    {
        $sols = ['a' => null, 'b' => null];
        $infos = ['a' => null, 'b' => null];
        $error = null;
        foreach (['a' => $a, 'b' => $b] as $k => $id) {
            $id = (int) $id;
            if ($id <= 0) {
                continue;
            }
            $sols[$k] = Solution::findOne($id);
            if ($sols[$k] === null) {
                $error = "Mã bài nộp $id không tồn tại.";
            } else {
                $infos[$k] = SolutionInfo::findOne(['solution_id' => $id]);
            }
        }
        if ($error !== null) {
            Yii::$app->session->setFlash('error', $error);
        }
        return $this->render('compare', [
            'a' => $sols['a'],
            'b' => $sols['b'],
            'infoA' => $infos['a'],
            'infoB' => $infos['b'],
            'idA' => $a,
            'idB' => $b,
        ]);
    }

    protected function findModel($id)
    {
        if (($model = Solution::findOne($id)) !== null) {
            return $model;
        }
        throw new NotFoundHttpException('The requested page does not exist.');
    }

    protected function getReturnUrl($default = ['index'])
    {
        $return = Yii::$app->request->post('return', Yii::$app->request->get('return', ''));
        if (is_string($return) && $return !== '' && $return[0] === '/'
            && substr($return, 0, 2) !== '//' && strpos($return, '\\') === false) {
            return $return;
        }
        $referrer = Yii::$app->request->referrer;
        if (!empty($referrer)) {
            $host = Yii::$app->request->hostInfo;
            if (strpos($referrer, $host) === 0) {
                $path = substr($referrer, strlen($host));
                if ($path !== '' && $path[0] === '/' && substr($path, 0, 2) !== '//') {
                    return $path;
                }
            }
        }
        return $default;
    }
}

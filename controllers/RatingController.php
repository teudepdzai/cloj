<?php

namespace app\controllers;

use app\components\BaseController;
use app\models\User;
use yii\db\Query;
use yii\data\Pagination;

class RatingController extends BaseController
{
    public function actionIndex()
    {
        // Xếp hạng kiểu CodeFun: theo tỉ lệ số bài đã giải / tổng số bài hiển thị
        // (tương đương số bài giải giảm dần), rồi số contest, rating và id.
        $all = User::find()->all();
        usort($all, function ($a, $b) {
            $ra = $a->getRankInfo();
            $rb = $b->getRankInfo();
            if ($ra['solved'] != $rb['solved']) {
                return $rb['solved'] <=> $ra['solved'];
            }
            if ($ra['ratio'] != $rb['ratio']) {
                return $rb['ratio'] <=> $ra['ratio'];
            }
            if ($ra['contests'] != $rb['contests']) {
                return $rb['contests'] <=> $ra['contests'];
            }
            $ar = $a->rating === null ? -1 : (int) $a->rating;
            $br = $b->rating === null ? -1 : (int) $b->rating;
            if ($ar != $br) {
                return $br <=> $ar;
            }
            return $a->id <=> $b->id;
        });
        $top3users = array_slice($all, 0, 3);
        $defaultPageSize = 50;
        $pages = new Pagination([
            'totalCount' => count($all),
            'defaultPageSize' => $defaultPageSize
        ]);
        $users = array_slice($all, $pages->offset, $pages->limit);

        return $this->render('index', [
            'top3users' => $top3users,
            'users' => $users,
            'pages' => $pages,
            'currentPage' => $pages->page,
            'defaultPageSize' => $defaultPageSize
        ]);
    }

    public function actionProblem()
    {
        $query = (new Query())->select('u.id, u.nickname, u.rating, u.role, s.solved')
            ->from('{{%user}} AS u')
            ->innerJoin('(SELECT COUNT(DISTINCT problem_id) AS solved, created_by FROM {{%solution}} WHERE result=4 AND hidden=0 GROUP BY created_by ORDER BY solved DESC) as s',
                'u.id=s.created_by')
            ->orderBy('solved DESC, id');
        $top3users = $query->limit(3)->all();
        $defaultPageSize = 50;
        $countQuery = clone $query;
        $pages = new Pagination([
            'totalCount' => $countQuery->count(),
            'defaultPageSize' => $defaultPageSize
        ]);
        $users = $query->offset($pages->offset)
            ->limit($pages->limit)
            ->all();

        return $this->render('problem', [
            'top3users' => $top3users,
            'users' => $users,
            'pages' => $pages,
            'currentPage' => $pages->page,
            'defaultPageSize' => $defaultPageSize
        ]);
    }
}

<?php

namespace app\modules\admin\models;

use Yii;
use yii\db\Query;
use yii\base\Model;
use app\models\Solution;
use app\models\SolutionInfo;

class Rejudge extends Model
{
    public $problem_id;
    public $contest_id;
    public $run_id;

    public function rules()
    {
        return [
            [['problem_id', 'contest_id', 'run_id'], 'integer'],
        ];
    }

    public function attributeLabels()
    {
        return [
            'problem_id' => 'Problem ID',
            'contest_id' => 'Contest ID',
            'run_id' => 'Run ID',
        ];
    }

    public function getContestIdList()
    {
        $list = (new Query())->select('id, title')
            ->from('{{%contest}}')
            ->where(['status' => 1])
            ->orderBy(['id' => SORT_DESC])
            ->all();
        $res = ['' => ''];
        foreach ($list as $v) {
            $res[$v['id']] = $v['title'] . ' [' . $v['id'] . ']';
        }
        return $res;
    }

    public function run()
    {
        if (!empty($this->problem_id)) {
            $this->rejudgeByCondition(['problem_id' => $this->problem_id]);
        }
        if (!empty($this->contest_id)) {
            $this->rejudgeByCondition(['contest_id' => $this->contest_id]);
        }
        if (!empty($this->run_id)) {
            $this->rejudgeByCondition(['id' => $this->run_id]);
        }
    }

    protected function rejudgeByCondition($condition)
    {
        $ids = Solution::find()->select('id')->where($condition)->column();
        if (empty($ids)) {
            return;
        }
        $problemIds = Solution::find()->select('problem_id')->distinct()->where(['id' => $ids])->column();
        $transaction = Yii::$app->db->beginTransaction();
        try {
            SolutionInfo::deleteAll(['solution_id' => $ids]);
            Solution::updateAll([
                'result' => Solution::OJ_WT0,
                'time' => 0,
                'memory' => 0,
                'score' => 0,
                'pass_info' => '',
                'judgetime' => null,
            ], ['id' => $ids]);
            foreach ($problemIds as $problemId) {
                Solution::refreshProblemStatistics($problemId);
            }
            $transaction->commit();
        } catch (\Exception $e) {
            $transaction->rollBack();
            throw $e;
        }
        Yii::$app->cache->flush();
    }
}

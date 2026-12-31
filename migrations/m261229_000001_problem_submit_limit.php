<?php

use yii\db\Migration;

class m261229_000001_problem_submit_limit extends Migration
{
    public function safeUp()
    {
        $this->addColumn('{{%problem}}', 'submit_limit', 'TINYINT UNSIGNED NOT NULL DEFAULT 0 AFTER memory_limit');
    }

    public function safeDown()
    {
        $this->dropColumn('{{%problem}}', 'submit_limit');
    }
}

<?php

use yii\db\Migration;

class m261223_000001_solution_hidden extends Migration
{
    public function safeUp()
    {
        $this->addColumn('{{%solution}}', 'hidden', 'TINYINT(1) NOT NULL DEFAULT 0 AFTER status');
    }

    public function safeDown()
    {
        $this->dropColumn('{{%solution}}', 'hidden');
    }
}

<?php

use yii\db\Migration;

class m261223_000002_solution_info_fk extends Migration
{
    public function safeUp()
    {
        $this->addForeignKey(
            'fk_solution_info_solution',
            '{{%solution_info}}',
            'solution_id',
            '{{%solution}}',
            'id',
            'CASCADE',
            'CASCADE'
        );
    }

    public function safeDown()
    {
        $this->dropForeignKey('fk_solution_info_solution', '{{%solution_info}}');
    }
}

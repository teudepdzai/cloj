<?php

use yii\db\Migration;

/**
 * Cột virtual_of cho bảng contest:
 *  0 = contest thường; >0 = contest "luyện tập ảo" của 1 contest gốc
 *  (bản sao cá nhân để luyện lại — không tính BXH chính thức,
 *   không tiêu tốn lượt nộp, không ảnh hưởng rating).
 */
class m270101_000001_contest_virtual_of extends Migration
{
    public function safeUp()
    {
        $this->addColumn('{{%contest}}', 'virtual_of', 'INT NOT NULL DEFAULT 0 AFTER type');
        $this->createIndex('idx-contest-virtual_of', '{{%contest}}', 'virtual_of');
    }

    public function safeDown()
    {
        $this->dropIndex('idx-contest-virtual_of', '{{%contest}}');
        $this->dropColumn('{{%contest}}', 'virtual_of');
    }
}

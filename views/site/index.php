<?php

use yii\helpers\Html;

$this->title = Yii::t('app', 'Home');
?>
<div class="row blog" style="padding-left: 15px; padding-right: 15px">
    <div class="col-md-12">
        <style>
            @keyframes clojFade {
                from { opacity: 0.4; }
                to { opacity: 1; }
            }
            .cloj-fade {
                animation: clojFade 2.5s ease-in;
            }
        </style>
        <div style="max-width: 90%; margin: 0 auto 14px;">
            <img class="cloj-fade" src="<?= Yii::getAlias('@web') ?>/images/cloj-photo-1.jpg" alt="Lễ khai giảng Trường THCS Cát Linh" style="width: 100%;">
        </div>
    </div>
    <div class="col-md-12">
        <div style="border-left: 4px solid #DA291C; background: #fbfbf9; padding: 18px 22px; margin-bottom: 20px;">
            <h2 style="font-size: 26px; margin: 0 0 8px; color: #1f1f1f;"><b>Chào mừng đến với CLOJ</b></h2>
            <p style="font-size: 15px; margin: 0 0 4px; color: #333;"><b>Cat Linh Online Judge</b> — sân chơi lập trình của <b>THCS Cát Linh</b>.</p>
            <p style="font-size: 14px; margin: 0; color: #666;">Nộp bài, xem kết quả, leo bảng xếp hạng và cùng nhau tiến bộ mỗi ngày.</p>
            <?php if (!Yii::$app->user->isGuest): ?>
            <p style="font-size: 14px; margin: 10px 0 0; color: #444;">Chào mừng trở lại, <b><?= Html::encode(Yii::$app->user->identity->nickname) ?></b>. Chúc bạn làm bài tốt.</p>
            <?php endif; ?>
        </div>
        <p style="text-align: justify; font-size: 14px;">CLOJ l&agrave; h&#7879; th&#7889;ng ch&#7845;m &#273;i&#7875;m l&#7853;p tr&igrave;nh tr&#7921;c tuy&#7871;n do <b>THCS C&aacute;t Linh</b> x&acirc;y d&#7921;ng v&agrave; v&#7853;n h&agrave;nh, ph&aacute;t tri&#7875;n d&#7921;a tr&ecirc;n n&#7873;n t&#7843;ng m&atilde; ngu&#7891;n m&#7903; <a href="http://www.hustoj.org/">HUSTOJ</a>. M&atilde; ngu&#7891;n c&#7911;a b&#7841;n s&#7869; &#273;&#432;&#7907;c t&#7921; &#273;&#7897;ng bi&ecirc;n d&#7883;ch, ch&#7841;y th&#7917; v&agrave; &#273;&#7889;i chi&#7871;u v&#7899;i b&#7897; test c&oacute; s&#7861;n &#273;&#7875; tr&#7843; v&#7873; k&#7871;t qu&#7843; ngay l&#7853;p t&#7913;c.</p>
        <p style="text-align: justify; font-size: 14px;">H&#7879; th&#7889;ng h&#7895; tr&#7907; nhi&#7873;u ng&ocirc;n ng&#7919; nh&#432; C, C++, Java, Python v&agrave; Pascal; cho ph&eacute;p luy&#7879;n t&#7853;p theo ch&#7911; &#273;&#7873;, t&#7893; ch&#7913;c c&aacute;c k&#7923; thi theo th&#7875; th&#7913;c ICPC/OI-IOI v&agrave; theo d&otilde;i ti&#7871;n b&#7897; qua b&#7843;ng x&#7871;p h&#7841;ng.</p>
        <p style="text-align: justify; font-size: 14px;">CLOJ hi&#7879;n <b>kh&ocirc;ng m&#7903; &#273;&#259;ng k&yacute; c&ocirc;ng khai</b>. T&agrave;i kho&#7843;n &#273;&#432;&#7907;c c&#7845;p b&#7903;i qu&#7843;n tr&#7883; vi&ecirc;n &mdash; n&#7871;u b&#7841;n c&#7847;n t&agrave;i kho&#7843;n, h&atilde;y li&ecirc;n h&#7879; qua <a href="https://www.facebook.com/nguyen.trung.hieu.738369/">Facebook</a> ho&#7863;c <a href="https://discord.gg/VsMXm7jZW">Discord tr&#432;&#7901;ng</a>.</p>
        <p style="text-align: justify; font-size: 14px;">L&#7847;n &#273;&#7847;u gh&eacute; th&#259;m? H&atilde;y <a href="/site/login">&#273;&#259;ng nh&#7853;p</a> r&#7891;i th&#7917; ngay b&agrave;i <a href="/p/1000">A+B</a> nh&eacute;!</p>
        <p style="font-size: 14px;">Shoutout tới <b>Thầy Phươngvip</b> — người truyền cảm hứng cho phong trào lập trình của trường.</p>
    </div>
</div>
<div class="row blog" style="padding-left: 15px; padding-right: 15px;">
    <div class="blog-main">
        <div class="col-md-4">
            <h2 class="text-info" style="font-size: 24px;"><span><b><?=Yii::t('app','Notification')?></b></span></h2>
            <?php foreach ($news as $v): ?>
                <div class="blog-post">
                    <h4 class="blog-post-title" style="font-size: 18px; padding-left: 15px;"><?= Html::a(Html::encode($v['title']), ['/site/news', 'id' => $v['id']]) ?></h4>
                    <p class="blog-post-meta"><span class="glyphicon glyphicon-time"></span> <?= Yii::$app->formatter->asDate($v['created_at']) ?></p>
                </div>
            <?php endforeach; ?>
            
            <?= \yii\widgets\LinkPager::widget([
                'pagination' => $pages,
                ]); ?>
            <hr>
        </div>

        <div class="col-md-4">
            <h2 class="text-info" style="font-size: 24px;"><span><b><?=Yii::t('app','Recent Contest')?></b></span></h2>
            <div class="sidebar-module">
                <ol class="list-unstyled">
                    <?php foreach ($contests as $contest): ?>
                        <li>
                            <h4 class="blog-post-title" style="font-size: 18px; padding-left: 15px;"><?= Html::a(Html::encode($contest['title']), ['/contest/view', 'id' => $contest['id']]) ?></h4>
                        </li>
                    <?php endforeach; ?>
                </ol>
            </div>
            <hr>
        </div>
        <div class="col-md-4">
            <h2 class="text-info" style="font-size: 24px;"><span><b><?=Yii::t('app','Recent Discussion')?></b></span></h2>
            <div class="sidebar-module">
                <ol class="list-unstyled">
                    <?php foreach ($discusses as $discuss): ?>
                        <li class="index-discuss-item">
                            <div>
                                <?= Html::a(Html::encode($discuss['title']), ['/discuss/view', 'id' => $discuss['id']]) ?>
                            </div>
                            <small class="text-muted">
                                <span class="glyphicon glyphicon-user"></span>
                                <?= Html::a(Html::encode($discuss['nickname']), ['/user/view', 'id' => $discuss['username']]) ?>
                                    &nbsp;•&nbsp;
                                    <span class="glyphicon glyphicon-time"></span> <?= Yii::$app->formatter->asRelativeTime($discuss['created_at']) ?>
                                    &nbsp;•&nbsp;
                                    <?= Html::a(Html::encode($discuss['ptitle']), ['/problem/view', 'id' => $discuss['pid']]) ?>
                            </small>
                        </li>
                    <?php endforeach; ?>
                </ol>
            </div>
            <hr>
        </div>
    </div>
</div>
<?php
namespace app\components;

use Yii;
use yii\web\Controller;

class BaseController extends Controller
{

    public function init()
    {
        parent::init();
        $this->setLanguage();
    }

    /**
     * Khách (chưa đăng nhập) chỉ được xem trang chủ và các trang xác thực
     * (đăng nhập, quên/đổi mật khẩu, xác minh email, captcha, lỗi).
     * Mọi trang nội dung khác đều chuyển hướng về trang đăng nhập.
     */
    public function beforeAction($action)
    {
        if (Yii::$app->user->isGuest) {
            $route = $action->getUniqueId();
            $allowed = [
                'site/index',
                'site/login',
                'site/logout',
                'site/captcha',
                'site/error',
                'site/request-password-reset',
                'site/reset-password',
                'site/resend-verification-email',
                'site/verify-email',
            ];
            if (!in_array($route, $allowed, true)) {
                Yii::$app->user->loginRequired();
                return false;
            }
        }
        return parent::beforeAction($action);
    }

    public function setLanguage()
    {
        if(isset($_GET['lang']) && $_GET['lang'] != "") {

            Yii::$app->language = htmlspecialchars($_GET['lang']);

            $cookies = Yii::$app->response->cookies;

            $cookies->add(new \yii\web\Cookie([
                'name' => 'lang',
                'value' => htmlspecialchars($_GET['lang']),
                'expire' => time() + (365 * 24 * 60 * 60),
            ]));
        } elseif (isset(Yii::$app->request->cookies['lang']) &&
            Yii::$app->request->cookies['lang']->value != "") {
            
            Yii::$app->language = Yii::$app->request->cookies['lang']->value;
        } elseif (isset($_SERVER['HTTP_ACCEPT_LANGUAGE'])) {
            $lang = explode(',',$_SERVER['HTTP_ACCEPT_LANGUAGE']);
            Yii::$app->language = $lang[0];
        } else {
            Yii::$app->language = 'vi';
        }
    }
}
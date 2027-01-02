<?php
namespace app\models;

use Yii;
use yii\base\NotSupportedException;
use yii\behaviors\TimestampBehavior;
use yii\db\Query;
use yii\helpers\Html;
use yii\web\IdentityInterface;

class User extends ActiveRecord implements IdentityInterface
{
    const STATUS_DELETED = 0;
    const STATUS_DISABLE = 8;
    const STATUS_INACTIVE = 9;
    const STATUS_ACTIVE = 10;
    const STATUS_MAP = [
        self::STATUS_DELETED => 'Deleted',
        self::STATUS_DISABLE => 'Disabled',
        self::STATUS_INACTIVE => 'Inactived',
        self::STATUS_ACTIVE => 'Actived',
    ];

    const ROLE_PLAYER = 0;
    const ROLE_USER = 10;
    const ROLE_VIP = 20;
    const ROLE_ADMIN = 30;

    public $oldPassword;
    public $newPassword;
    public $verifyPassword;

    const VERIFY_EMAIL_NO = 0;
    const VERIFY_EMAIL_YES = 1;

    public static function tableName()
    {
        return '{{%user}}';
    }

    public function behaviors()
    {
        return [
            'timestamp' => $this->timeStampBehavior(),
        ];
    }

    public function rules()
    {
        return [
            [['language', 'rating', 'role', 'is_verify_email'], 'integer'],
            ['verification_token', 'string'],
            [['username', 'nickname'], 'required'],
            [['nickname'], 'string', 'max' => 16],
            ['password', 'string', 'min' => 6, 'max' => 16],
            ['username', 'match', 'pattern' => '/^(?!_)(?!.*?_$)(?!\d{4,16}$)[a-z\d_]{4,16}$/i', 'message' => 'Username can only contain numbers, letters, underscores, and not pure numbers, and the length is between 4 and 16 characters'],
            ['username', 'match', 'pattern' => '/^(?!c[\d]+user[\d])/', 'message' => 'Use c+number+user+number as the account name reserved by the system', 'when' => function($model) {
                return $model->role != User::ROLE_PLAYER;
            }],
            ['username', 'unique', 'targetClass' => '\app\models\User', 'message' => 'This username has already been taken.'],
            ['status', 'in', 'range' => [self::STATUS_ACTIVE, self::STATUS_DELETED, self::STATUS_INACTIVE, self::STATUS_DISABLE]],
            ['role', 'in', 'range' => [self::ROLE_PLAYER, self::ROLE_USER, self::ROLE_VIP, self::ROLE_ADMIN]],

            [['oldPassword'], 'validateOldPassword'],
            [['verifyPassword'], 'compare', 'compareAttribute' => 'newPassword'],
            [['oldPassword', 'verifyPassword', 'newPassword'], 'required'],
            ['newPassword', 'string', 'min' => 6, 'max' => 16]
        ];
    }

    public function validateOldPassword()
    {
        $user = self::findOne($this->id);

        if (!$user || !$user->validatePassword($this->oldPassword)) {
            Yii::$app->getSession()->setFlash('error', 'Incorrect old password.');
            $this->addError('password', 'Incorrect old password.');
        }
    }

    public function attributeLabels()
    {
        return [
            'id' => Yii::t('app', 'ID'),
            'username' => Yii::t('app', 'Username'),
            'nickname' => Yii::t('app', 'Nickname'),
            'password' => Yii::t('app', 'Password'),
            'oldPassword' => Yii::t('app', 'Old Password'),
            'newPassword' => Yii::t('app', 'New Password'),
            'verifyPassword' => Yii::t('app', 'Verify Password'),
            'status' => Yii::t('app', 'Status'),
            'email' => Yii::t('app', 'Email'),
            'created_at' => Yii::t('app', 'Created At'),
            'updated_at' => Yii::t('app', 'Updated At'),
            'avatar' => Yii::t('app', 'User Icon'),
            'rating' => Yii::t('app', 'Rating'),
            'role' => Yii::t('app', 'Role')
        ];
    }

    public function scenarios()
    {
        return [
            'default' => ['username', 'email'],
            'profile' => ['nickname'],
            'security' => ['oldPassword', 'newPassword', 'verifyPassword'],
        ];
    }

    public static function findIdentity($id)
    {
        return static::findOne(['id' => $id, 'status' => self::STATUS_ACTIVE]);
    }

    public static function findIdentityByAccessToken($token, $type = null)
    {
        throw new NotSupportedException('"findIdentityByAccessToken" is not implemented.');
    }

    public static function findByLoginID($loginID)
    {
        if (is_numeric($loginID)) {
            $param = 'id';
        } elseif (strpos($loginID, '@')) {
            $param = 'email';
        } else {
            $param = 'username';
        }
        return static::findOne([$param => $loginID]);
    }

    public static function findByPasswordResetToken($token)
    {
        if (!static::isPasswordResetTokenValid($token)) {
            return null;
        }

        return static::findOne([
            'password_reset_token' => $token,
            'status' => self::STATUS_ACTIVE,
        ]);
    }

    public static function findByVerificationToken($token) {
        return static::findOne([
            'verification_token' => $token,
        ]);
    }

    public static function isPasswordResetTokenValid($token)
    {
        if (empty($token)) {
            return false;
        }

        $timestamp = (int) substr($token, strrpos($token, '_') + 1);
        $expire = Yii::$app->setting->get('passwordResetTokenExpire');
        return $timestamp + $expire >= time();
    }

    public function getId()
    {
        return $this->getPrimaryKey();
    }

    public function getAuthKey()
    {
        return $this->auth_key;
    }

    public function validateAuthKey($authKey)
    {
        return $this->getAuthKey() === $authKey;
    }

    public function validatePassword($password)
    {
        return Yii::$app->security->validatePassword($password, $this->password_hash);
    }

    public function setPassword($password)
    {
        $this->generateAuthKey();
        $this->password_hash = Yii::$app->security->generatePasswordHash($password);
    }

    public static function setLanguage($language)
    {
        return Yii::$app->db->createCommand()->update('{{%user}}', [
            'language' => $language
        ], ['id' => Yii::$app->user->id])->execute();
    }

    public function generateAuthKey()
    {
        $this->auth_key = Yii::$app->security->generateRandomString();
    }

    public function generatePasswordResetToken()
    {
        $this->password_reset_token = Yii::$app->security->generateRandomString() . '_' . time();
    }

    public function generateEmailVerificationToken()
    {
        $this->verification_token = Yii::$app->security->generateRandomString() . '_' . time();
    }

    public function removePasswordResetToken()
    {
        $this->password_reset_token = null;
    }

    public function getProfile()
    {
        return $this->hasOne(UserProfile::className(), ['user_id' => 'id']);
    }

    public function getSolutionStats()
    {
        $data = Yii::$app->db->createCommand(
            'SELECT problem_id, language, result FROM {{%solution}} WHERE created_by=:uid AND hidden=0',
            [':uid' => $this->id]
        )->queryAll();

        $ac_count = 0;
        $tle_count = 0;
        $ce_count = 0;
        $wa_count = 0;
        $all_count = count($data);
        $solved_problem = [];
        $unsolved_problem = [];
        foreach ($data as $v) {
            if ($v['result'] == Solution::OJ_AC) {
                array_push($solved_problem, $v['problem_id']);
            } else {
                array_push($unsolved_problem, $v['problem_id']);
            }

            if ($v['result'] == Solution::OJ_WA) {
                $wa_count++;
            } else if ($v['result'] == Solution::OJ_AC) {
                $ac_count++;
            } else if ($v['result'] == Solution::OJ_CE) {
                $ce_count++;
            } else if ($v['result'] == Solution::OJ_TL) {
                $tle_count++;
            }
        }
        $solved_problem = array_unique($solved_problem);
        $unsolved_problem = array_unique($unsolved_problem);
        $unsolved_problem = array_diff($unsolved_problem, $solved_problem);
        $solved_problem = array_values($solved_problem);
        $unsolved_problem = array_values($unsolved_problem);
        return [
            'ac_count' => $ac_count,
            'ce_count' => $ce_count,
            'wa_count' => $wa_count,
            'tle_count' => $tle_count,
            'all_count' => $all_count,
            'solved_problem' => $solved_problem,
            'unsolved_problem' => $unsolved_problem
        ];
    }

    public function getRecentSubmission() {
        return (new Query())->select('s.id, p.title, p.id as problem_id, s.created_at, s.result')
            ->from('{{%solution}} s')
            ->leftJoin('{{%problem}} p', 'p.id=s.problem_id')
            ->where('s.created_by=:id AND s.status=:status AND s.hidden=0', [':id' => $this->id, ':status' => Solution::STATUS_VISIBLE])
            ->orderBy('s.id DESC')
            ->limit(10)
            ->all();
    }

    /**
     * Hệ thống danh hiệu kiểu CodeFun.VN: xếp theo tỉ lệ số bài đã giải trên
     * tổng số bài đang hiển thị. Ngưỡng và màu tên lấy theo CodeFun.
     */
    const RANK_TIERS = [
        ['type' => 'newbie',      'title' => 'Newbie',      'min_ratio' => 0.0],
        ['type' => 'beginner',    'title' => 'Beginner',    'min_ratio' => 0.02],
        ['type' => 'novice',      'title' => 'Novice',      'min_ratio' => 0.05],
        ['type' => 'coder',       'title' => 'Coder',       'min_ratio' => 0.10],
        ['type' => 'expert',      'title' => 'Expert',      'min_ratio' => 0.25],
        ['type' => 'master',      'title' => 'Master',      'min_ratio' => 0.375],
        ['type' => 'hacker',      'title' => 'Hacker',      'min_ratio' => 0.55],
        ['type' => 'grandmaster', 'title' => 'Grandmaster', 'min_ratio' => 0.90],
    ];

    private static $solvedCache = [];
    private static $contestCache = [];
    private static $totalVisibleProblems = null;

    /**
     * Tổng số bài đang hiển thị (status=1), dùng làm mẫu số cho tỉ lệ xếp hạng.
     */
    public static function getTotalVisibleProblems()
    {
        if (self::$totalVisibleProblems === null) {
            $total = (int) Problem::find()
                ->where(['status' => Problem::STATUS_VISIBLE])
                ->count();
            self::$totalVisibleProblems = max(1, $total);
        }
        return self::$totalVisibleProblems;
    }

    public function getSolvedCount()
    {
        $uid = (int) $this->id;
        if (!isset(self::$solvedCache[$uid])) {
            self::$solvedCache[$uid] = (int) (new Query())->from('{{%solution}}')
                ->where(['created_by' => $uid, 'result' => Solution::OJ_AC, 'hidden' => 0])
                ->select('COUNT(DISTINCT problem_id)')->scalar();
        }
        return self::$solvedCache[$uid];
    }

    public function getContestCount()
    {
        $uid = (int) $this->id;
        if (!isset(self::$contestCache[$uid])) {
            self::$contestCache[$uid] = (int) (new Query())->from('{{%solution}} s')
                ->innerJoin('{{%contest}} c', 'c.id = s.contest_id')
                ->where(['s.created_by' => $uid, 's.hidden' => 0, 'c.virtual_of' => 0])
                ->andWhere(['not', ['s.contest_id' => null]])
                ->select('COUNT(DISTINCT s.contest_id)')->scalar();
        }
        return self::$contestCache[$uid];
    }

    /**
     * Chọn bậc danh hiệu theo tỉ lệ (0..1). Trả về [index, tier].
     */
    public static function rankTierByRatio($ratio)
    {
        $level = 0;
        foreach (self::RANK_TIERS as $i => $tier) {
            if ($ratio >= $tier['min_ratio']) {
                $level = $i;
            } else {
                break;
            }
        }
        return [$level, self::RANK_TIERS[$level]];
    }

    /**
     * Thông tin danh hiệu từ số bài giải. Dùng chung cho model và các bảng BXH
     * chỉ có sẵn cột solved (không cần load cả User).
     */
    public static function buildRankInfo($solved, $role = null, $rating = null)
    {
        $solved = max(0, (int) $solved);
        $total = self::getTotalVisibleProblems();
        $ratio = $total > 0 ? min(1.0, $solved / $total) : 0.0;
        list($level, $tier) = self::rankTierByRatio($ratio);
        $isAdmin = ((int) $role === self::ROLE_ADMIN);
        $next = (!$isAdmin && isset(self::RANK_TIERS[$level + 1])) ? self::RANK_TIERS[$level + 1] : null;
        $needSolved = null;
        if ($next !== null) {
            $needSolved = max(0, (int) ceil($next['min_ratio'] * $total) - $solved);
        }
        return [
            'type' => $isAdmin ? 'admin' : $tier['type'],
            'title' => $isAdmin ? 'Admin' : $tier['title'],
            'level' => $level,
            'solved' => $solved,
            'total' => $total,
            'ratio' => $ratio,
            'percent' => round($ratio * 100, 2),
            'rating' => $rating,
            'next_title' => $next ? $next['title'] : null,
            'next_type' => $next ? $next['type'] : null,
            'next_min_ratio' => $next ? $next['min_ratio'] : null,
            'need_solved' => $needSolved,
        ];
    }

    public static function rankInfoForSolved($solved, $role = null, $rating = null)
    {
        return self::buildRankInfo($solved, $role, $rating);
    }

    /**
     * Thông tin danh hiệu của user: số bài đã giải, tỉ lệ, số contest chính thức
     * đã tham gia (không tính contest ảo), rating và mốc kế tiếp.
     */
    public function getRankInfo()
    {
        $info = self::buildRankInfo($this->getSolvedCount(), $this->role, $this->rating);
        $info['contests'] = $this->getContestCount();
        return $info;
    }

    public static function rankBadgeHtml($info)
    {
        return '<span class="rank-badge user-' . Html::encode($info['type']) . '" title="'
            . Html::encode('Danh hiệu: ' . $info['title']) . '">'
            . Html::encode($info['title']) . '</span>';
    }

    public static function getColorNameBySolved($nickname, $solved, $role = null, $rating = null)
    {
        $info = self::buildRankInfo($solved, $role, $rating);
        $raw = (string) $nickname;
        return '<span class="user-' . Html::encode($info['type']) . ' rated-user" title="'
            . Html::encode($info['title'] . ' ' . $raw) . '">'
            . Html::encode($raw) . '</span>';
    }

    public function getColorName()
    {
        return self::getColorNameBySolved($this->nickname, $this->getSolvedCount(), $this->role, $this->rating);
    }

    /**
     * Tên có màu theo danh hiệu cho các bảng chỉ có user_id.
     */
    public static function colorNameById($uid, $fallback = '')
    {
        static $cache = [];
        $uid = (int) $uid;
        if (!isset($cache[$uid])) {
            $user = self::findOne($uid);
            $cache[$uid] = $user ? $user->colorName : Html::encode((string) $fallback);
        }
        return $cache[$uid];
    }

    /**
     * Lịch nộp bài theo ngày kiểu GitHub (53 tuần gần nhất, bắt đầu Chủ nhật).
     * Chỉ tính các bài nộp hiển thị (hidden=0).
     */
    public function getSubmissionCalendar($weeks = 53)
    {
        $weeks = max(1, (int) $weeks);
        $tz = new \DateTimeZone(Yii::$app->timeZone);
        $today = new \DateTimeImmutable('today', $tz);
        $dayOfWeek = (int) $today->format('w');
        $thisWeekStart = $today->modify('-' . $dayOfWeek . ' days');
        $start = $thisWeekStart->modify('-' . ($weeks - 1) . ' weeks');
        $endExclusive = $today->modify('+1 day');

        $rows = Yii::$app->db->createCommand(
            'SELECT DATE(created_at) AS d, COUNT(*) AS c FROM {{%solution}}
             WHERE created_by=:uid AND hidden=0
               AND created_at >= :start AND created_at < :end
             GROUP BY DATE(created_at)',
            [
                ':uid' => $this->id,
                ':start' => $start->format('Y-m-d 00:00:00'),
                ':end' => $endExclusive->format('Y-m-d 00:00:00'),
            ]
        )->queryAll();
        $counts = [];
        foreach ($rows as $row) {
            $counts[(string) $row['d']] = (int) $row['c'];
        }

        $weeksData = [];
        $monthLabels = [];
        $cursor = $start;
        $total = 0;
        $max = 0;
        $lastLabelMonth = null;
        for ($w = 0; $w < $weeks; $w++) {
            $week = [];
            for ($d = 0; $d < 7; $d++) {
                $dateStr = $cursor->format('Y-m-d');
                $future = $cursor > $today;
                $count = $future ? 0 : (isset($counts[$dateStr]) ? $counts[$dateStr] : 0);
                if (!$future) {
                    $total += $count;
                    $max = max($max, $count);
                }
                if ($count <= 0) {
                    $level = 0;
                } elseif ($count <= 2) {
                    $level = 1;
                } elseif ($count <= 5) {
                    $level = 2;
                } elseif ($count <= 9) {
                    $level = 3;
                } else {
                    $level = 4;
                }
                $week[] = [
                    'date' => $dateStr,
                    'label' => $cursor->format('d/m/Y'),
                    'day' => (int) $cursor->format('j'),
                    'month' => (int) $cursor->format('n'),
                    'count' => $count,
                    'level' => $level,
                    'future' => $future,
                ];
                $cursor = $cursor->modify('+1 day');
            }
            $weeksData[] = $week;

            $labelMonth = $w === 0 ? (int) $start->format('n') : null;
            if ($w > 0) {
                foreach ($week as $day) {
                    if (!$day['future'] && $day['day'] === 1) {
                        $labelMonth = $day['month'];
                        break;
                    }
                }
            }
            if ($labelMonth !== null && $labelMonth !== $lastLabelMonth) {
                $monthLabels[$w] = 'T' . $labelMonth;
                $lastLabelMonth = $labelMonth;
            }
        }

        return [
            'weeks' => $weeksData,
            'month_labels' => $monthLabels,
            'total' => $total,
            'max' => $max,
            'start' => $start,
            'end' => $today,
        ];
    }

    public function isAdmin()
    {
        return $this->role == self::ROLE_ADMIN;
    }

    public function isVerifyEmail()
    {
        return $this->is_verify_email == self::VERIFY_EMAIL_YES;
    }

    public function getStatusLabel()
    {
        return self::STATUS_MAP[$this->status];
    }
}

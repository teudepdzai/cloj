# AGENTS.md — Hướng dẫn cho trợ lý AI làm việc trên repo CLOJ

> Tài liệu này dành cho AI (OpenCode/Claude/...) cần hiểu nhanh hiện trạng, kiến trúc,
> quy tắc và bẫy khi làm việc trên dự án. Cập nhật lần cuối: 2027-01-02.
> README.md (cài đặt, tính năng) vẫn là tài liệu chính cho con người.

## 1. Dự án là gì

- **CLOJ** — online judge tiếng Việt cho **THCS Cát Linh**, fork từ
  [Greenhat/VietThienTran onlinejudge](https://github.com/VietThienTran/onlinejudge) (nền HUSTOJ), framework **Yii2 2.0.47**.
- Đang chạy thật trên **WSL2 Ubuntu 24.04** (Windows): nginx 1.24 → php8.3-fpm → Yii2, MySQL 8.0.46, judge dispatcher C.
- Người dùng chính: giáo viên (admin) + 4 tài khoản (id 1=admin, 2=khoi, 3=nhat, 4=thanh — học sinh).

## 2. Services & lệnh nhanh

```bash
systemctl status nginx php8.3-fpm mysql onlinejudge-judge   # 4 service chính
# Trong WSL, chạy từ Windows:
wsl -d Ubuntu-24.04 -u root <lệnh>
cd /home/judge/onlinejudge && php yii cache/flush-all       # BẮT BUỘC sau khi UPDATE metadata bằng SQL thô
systemctl restart php8.3-fpm                                # sau khi sửa PHP mà opcache còn ăn code cũ
mysql -uoj_app -p12345 onlinejudge                          # DB (mật khẩu cũng ở config/db.php — KHÔNG commit)
```

- Site: `http://localhost` (HTTP, chưa có HTTPS). Socket realtime: WorkMan PHPSocketIO cổng **2120** (bridge Text cổng 2121).
- Log: `runtime/logs/app.log` (xoay vòng bởi `/etc/logrotate.d/cloj`, copytruncate). Log nginx: `/var/log/nginx/error.log` (500 không vào app.log thì xem ở đây). Log fpm: `/var/log/php8.3-fpm.log`.
- **Backup DB**: `scripts/backup_db.sh` chạy hằng ngày qua `/etc/cron.daily/cloj-backup-db`
  → `/var/backups/cloj-db/*.sql.gz` (giữ 14 ngày; log `/var/log/cloj-backup.log`).
- Backup cấu hình hệ thống (perf tuning): `/root/cloj-backups/*.bak-clojperf`.

## 3. Đường dẫn quan trọng

| Đường dẫn | Nội dung |
|---|---|
| `web/` | docroot (chỉ `index.php`, assets, uploads — nginx CHẶN thực thi PHP trong uploads) |
| `config/web.php`, `config/params.php` | cấu hình app; `config/db.php` + `judge/config.ini` **bị gitignore** (có `.example`) |
| `models/`, `controllers/`, `modules/admin/` | code chính; admin = `modules/admin` (route `/admin/...`) |
| `judge/` | dispatcher (binary, ignore) + `src/` (nguồn C) + `data/<pid>/` (test data, TRACKED trong git) + `config.ini` (secret) |
| `judge/data/<pid>/` | `<0..14>.in/.out` (15 test) + `config` (điểm subtask, tổng = 100) + `fileio.conf` |
| `docs/de-thi/` | đề HSG (PDF gốc — **giữ PDF, đã xoá ảnh render dư thừa**), `docs/de-thi/_work/` = toàn bộ script build/test/audit |
| `messages/vi-VN/app.php` | bản dịch tiếng Việt (KHÔNG có `messages/en/` — warning log là bình thường) |
| `views/user/_submission_calendar.php` | partial lịch nộp bài kiểu GitHub (53 tuần) trên `/user/view`, dữ liệu từ `User::getSubmissionCalendar()` |
| `.git/COMMIT_MSG_TMP` | mẹo: viết commit message ra file rồi `git commit -F` (tránh lỗi quoting) |

## 4. Database — ngữ nghĩa các cột hay nhầm

- `problem.submit_limit`: **0 = không giới hạn**, 1..255 = tối đa lượt nộp. `getUsedSubmitCount()` tính **tất cả** solution `hidden=0` của user cho bài đó (mọi contest + tự do) — trừ bài nộp trong contest ảo (`contest.virtual_of <> 0`).
- `problem.tags`: từ 01/2027 **được dùng làm tên contest** chứa bài (nhiều contest nối bằng dấu phẩy; script `retag_contests.py`). Trang bài vẫn hiện mục "Thuộc contest" lấy từ `contest_problem` (không phụ thuộc tags).
- `contest.virtual_of`: 0 = contest thật; >0 = id contest gốc của bản **luyện tập ảo** (shadow row riêng từng user, tiêu đề `[Ảo] ...`, `created_by` = chủ). Contest ảo bị ẩn khỏi danh sách/trang chủ/dropdown admin, chỉ chủ + admin xem được, không tính rating (`calRating` return sớm), bài nộp không tiêu tốn lượt nộp chính thức và không tính số contest tham gia.
- `problem.submit/accepted`: bộ đếm thô; **judge/dispatcher cập nhật khi chấm** (kể cả bài nộp tạm trong contest ảo) → test có nộp bài thật vào contest ảo phải snapshot + khôi phục `submit/accepted/solved` của bài liên quan khi dọn dẹp.
- `user` danh hiệu: hệ thống kiểu CodeFun.VN — `User::getRankInfo()` tính `tỉ lệ = số bài AC distinct / tổng bài hiển thị (problem.status=1)`; ngưỡng ở `User::RANK_TIERS` (Newbie 0%, Beginner 2%, Novice 5%, Coder 10%, Expert 25%, Master 37.5%, Hacker 55%, Grandmaster 90%); admin luôn `user-admin`/`Admin`. Màu tên + badge hiển thị ở `/rating/index`, `/rating/problem`, `/user/view` và BXH contest (`_standing_*` dùng `User::colorNameById`). CSS `.user-newbie`..`.user-grandmaster`/`.user-admin` ở `web/css/site.css`.
- Lịch nộp bài `/user/view`: `User::getSubmissionCalendar()` đếm `solution.created_at` (`hidden=0`, đúng user) theo ngày Asia/Ho_Chi_Minh, 53 tuần CN–T7 kết thúc tuần hiện tại; mức màu 0 / 1–2 / 3–5 / 6–9 / 10+; tooltip "N bài nộp ngày dd/mm/yyyy".
- `problem.status`: 0 ẩn, 1 hiện, 2 riêng tư.
- `contest.type`: 0 educational, 1/2 rank, **3 homework, 4 OI, 5 IOI**. Contest HSG 15–18 hiện là **IOI (5)**: điểm hiện ngay trong lúc thi, BXH không khóa.
- `solution.status`: 0 = ẩn chi tiết lỗi (mặc định khi nộp trong contest; admin bật lại bằng toggle), 1 = hiện. IOI + homework + hết contest → được xem (`Solution::canViewErrorInfo`).
- `solution.result`: 0..13 (`Solution::OJ_*`: 4=AC, 6=WA, 7=TL, 8=ML, 11=CE...). `result<2` = chờ chấm (dispatcher vớt).
- `user.status`: 0 xóa, **8_disable, 9_inactive, 10_active** (chỉ ACTIVE đăng nhập được — LoginForm chặn). `user.role`: 10 user, 30 admin.
- `setting`: cấu hình site (ojName=CLOJ, isShareCode=1, email SMTP...). **Mật khẩu SMTP nằm plaintext ở đây** — đã biết, đang ghi todo.

## 5. Judge

- `judge/config.ini`: `OJ_LANG_SET=0,1,2,3,4` (C, C++, Java, **Python**, Pascal), `OJ_SLEEP_TIME=1` (**kiểu int — đừng đặt 0.5, sẽ thành 0 → busy-loop**), `OJ_TOTAL/OJ_MOD` = shard đa máy (đừng hiểu là số worker).
- Số client chấm song song = `get_nprocs()` (hiện 8) — tự động, không cần cấu hình. Python/PyPy được cộng thêm 2s.
- `time_limit` trong DB là giây (đề HSG: 1s/256MB).
- Restart judge: `systemctl restart onlinejudge-judge`.
- Test data do script sinh: `docs/de-thi/_work/gen_hsg_data.py` + `hsg_solvers.py` (lời giải chuẩn) + `hsg_meta.py` (metadata 40 bài). Chạy lại bằng `build_hsg_contests.py` / `build_hsg_added.py` (đã đồng bộ type=5, submit_limit=5).

## 6. Hiện trạng đề HSG (quan trọng)

- 44 bài **1234–1277**, mỗi bài 15 test, `submit_limit=5`, tiêu đề **phải có năm**, không trùng lặp.
- Contest **15** (12 bài: 1238–1245, 1234–1237), **16** (17 bài, DELROW=1272 ở num 10), **17** (5 bài: 1262–1266), **18** (10 bài: 1273–1277 đầu, rồi 1267–1271).
- Trong DB có **bài nộp thật của học sinh** (hiện 125 bài, max id 288; một số thuộc contest 18) — **TUYỆT ĐỐI không xóa/đụng**, chúng tính vào giới hạn lượt nộp. Test phải snapshot baseline động (count/max/AUTO_INCREMENT) thay vì hardcode.
- Tags 6 bài bổ sung (1272–1277) và toàn bộ bài thuộc contest đã đổi sang tên contest (vd `[BDDTCL] HSG Hà Nội 2018–2022`); `verify_hsg_final.py` kiểm tra theo giá trị mới.
- Verify toàn diện: `python3 docs/de-thi/_work/verify_hsg_final.py` (chạy sau khi flush cache).

## 7. Quy tắc vàng khi sửa đổi

1. **Không bao giờ** DELETE/UPDATE solution của học sinh khi test; test phải dùng row tạm rồi dọn (xóa solution + solution_info + khôi phục bộ đếm `problem.submit/accepted/solved` + `ALTER TABLE solution AUTO_INCREMENT = max_trước+1`). **Tuyệt đối không tin `cur.lastrowid` sau `executemany`** (PyMySQL trả id của dòng ĐẦU → từng xóa nhầm solution 275 và phải khôi phục từ binlog); luôn insert từng dòng hoặc query lại id, và chỉ xóa id > max baseline. Snapshot bộ đếm problem trước khi nộp bài test vào judge để khôi phục sau.
2. UPDATE `problem`/`contest` bằng SQL thô → **flush cache Yii ngay** (nếu không, app dùng giá trị cũ — đã từng gây nộp lọt giới hạn).
3. Sửa file PHP từ Windows (đường dẫn `\\wsl.localhost\...`) → opcache có thể còn giữ bản cũ: `touch` file hoặc restart fpm rồi mới test.
4. Mọi script/payload phức tạp → **viết thành file** (`.py`, `.sh`, `.sql`) rồi chạy; PowerShell trên Windows phá quoting của `wsl bash -lc` rất dễ đau (dấu `\"`, `$()`, `|`, ngoặc đơn).
5. Không bật `YII_DEBUG` trong `web/index.php`; không commit `config/db.php`, `judge/config.ini`, secret.
6. Sau khi sửa: `php -l` các file đổi → chạy test liên quan → `verify_hsg_final.py` + `audit_smoke.py` → commit.\n   Chạy PHP CLI có boot Yii (vd `test_submit_limit_model.php`) bằng `www-data` (`runuser -u www-data -- php ...`), KHÔNG chạy bằng root: cache FileCache sẽ thuộc root → warning Permission denied và dễ đọc cache cũ. Sau khi test PHẢI `chown -R judge:judge` repo rồi trả `judge/data runtime web/uploads web/assets` về `www-data` trước khi commit/push.
7. **Chặn khách**: `BaseController::beforeAction` chỉ cho khách `site/index`, `site/login`, `site/logout`, `site/captcha`, `site/error`, `site/request-password-reset`, `site/reset-password`, `site/verify-email`, `site/resend-verification-email`; mọi route khác redirect về `/site/login` (POST cũng vậy, chặn trước CSRF). Admin/polygon dùng AccessControl riêng — `modules/polygon/controllers/DefaultController` đã thêm `roles => ['@']`. Thêm route công khai phải cập nhật whitelist + test ma trận ở `test_features_jan2027.py`/`audit_smoke.py`.

## 8. Bẫy môi trường đã biết

- **Đồng hồ WSL nhảy ±vài phút** (dmesg: "Time jumped backwards"): timestamp trong log/DB có thể lệch; dùng `time.monotonic()` khi đo hiệu năng; đã từng khiến số đo bench ra số âm/285s "ma".
- `php yii cache/flush-all` là FileCache — xoá sạch cache DB-dependent (đề, BXH, setting).
- Session test: tạo file `/var/lib/php/sessions/sess_<sid>` nội dung `__flash|a:0:{}__id|i:<uid>;__authKey|s:32:"<key>";`, chown `www-data`, chmod 600, gửi cookie `PHPSESSID`. (auth_key lấy từ DB.)
- POST cần CSRF: lấy token từ trang GET (`name="_csrf"` hoặc meta `csrf-token`); exception: controller admin/polygon/Image đang TẮT CSRF (todo bên dưới).
- Tài nguyên tĩnh: nginx gzip + cache 7 ngày; php-fpm 24 worker; opcache JIT tracing 256MB; MySQL buffer pool 1GB (SET PERSIST). Đừng hạ xuống khi chưa đo.

## 9. Bộ test trong `docs/de-thi/_work/`

| Script | Kiểm tra gì |
|---|---|
| `verify_hsg_final.py` | Toàn trạng HSG: DB, file data, HTTP 44 trang, contest IOI, giới hạn 5, bộ đếm khớp bài nộp thật, tags = tên contest |
| `test_features_jan2027.py` | E2E tính năng 01/2027: tags/Thuộc contest, tỉ lệ accept, `/site/judge-status`, danh hiệu/màu tên CodeFun, lịch nộp bài GitHub, chặn khách, calRating idempotent, contest ảo (tạo/nộp/chặn người khác/không tốn lượt), so sánh 2 bài nộp admin; tự dọn sạch theo baseline động |
| `run_regression_jan2027.sh` | Chạy lần lượt toàn bộ bộ test hồi quy + verify + smoke (gồm cả `test_features_jan2027.py`, `test_admin_solution_http.py`; PHP test chạy bằng `www-data`) |
| `lint_jan2027.sh` | `php -l` các file PHP của đợt tính năng 01/2027 |
| `retag_contests.py` | Chuyển `problem.tags` thành tên các contest chứa bài (idempotent) |
| `audit_smoke.py` | 98 request smoke 3 vai trò (khách/học sinh/admin), kiểm tra ma trận chặn khách -> `/site/login`, bắt 5xx/trống/chậm |
| `test_fixes_e2e.py` | Đợt sửa 1: admin 500, upload test-data (CRLF, traversal), login chặn, mail try/catch, verdict JSON, uploads deny |
| `test_logic_fixes.py` | Thảo luận: khách bị chặn, status ép PUBLIC, search không lộ bài ẩn |
| `test_ioi_visibility.py` | IOI: điểm hiện ngay cho mọi học sinh, BXH không khóa |
| `test_admin_form_limit.py` | Form admin: trường submit_limit, POST trống → 0, số → lưu |
| `test_added_limit_http.py` | Cơ chế hết lượt nộp bị chặn (tự đặt limit=3 + flush cache, độc lập baseline) |
| `test_submit_limit_model.php` | Chuẩn hóa submit_limit ở tầng model |
| `perf_web_bench.py`, `perf_concurrent.py`, `perf_wire.sh` | Đo hiệu năng (đồng hồ monotonic) |
| `hsg_gen.py`, `gen_hsg_data.py`, `hsg_solvers.py`, `hsg_meta.py`, `build_hsg_*.py` | Sinh data + lời giải + build DB cho 40 bài HSG mới |

## 10. Git

- Branch `main`. Remote `cloj` = github.com/teudepdzai/cloj — **push được, nhưng phải chạy dưới user `judge`**
  (SSH key ở `/home/judge/.ssh/id_ed25519`, user root KHÔNG có key):
  `runuser -u judge -- git -C /home/judge/onlinejudge push cloj main`
- **Quy tắc ownership**: command git nên chạy bằng user `judge` (hoặc `chown -R judge:judge` sau khi chạy bằng root),
  nếu không object mới thuộc root và `judge` sẽ không push được lần sau. Riêng `judge/data`, `runtime`,
  `web/uploads`, `web/assets` phải thuộc `www-data` (web ghi test-data).
- Remote có thể bị **force-update bởi chủ repo** (GitHub Desktop trên Windows) → luôn `git fetch cloj` trước;
  nếu phân nhánh thì ưu tiên `git merge cloj/main` (rebase dễ kẹt với file untracked trong `docs/`).
- Branch `cloj/master` trên GitHub = bản deploy Render (`cloj.onrender.com`) — đừng đụng khi push `main`.
- Remote `origin` = upstream gốc (VietThienTran/onlinejudge) — chỉ để tham khảo.
- `vendor/` được commit có chủ đích (server offline, không chạy composer). `judge/data/` cũ được track; data mới sinh bởi script vẫn track được.
- Style commit: message tiếng Anh, tiêu đề ≤ ~72 ký tự, body gạch đầu dòng chi tiết (xem `git log`).
- `.gitignore` hiện có: binary judge, `judge/config.ini`, `config/db.php`, pid/log workerman, `__pycache__`, `*.pyc`.

## 11. Tính năng 01/2027 (migration `m270101_000001_contest_virtual_of`)

- **Tags → contest**: `problem.tags` = tên contest; trang bài hiện "Thuộc contest" kèm link; danh sách bài lọc theo tag vẫn hoạt động.
- **Tỉ lệ accept**: cột trên `/problem/index` + dòng trên trang bài, tính từ `problem.accepted/submit`.
- **Danh hiệu kiểu CodeFun + màu tên**: thay hoàn toàn thang Tân binh→Huyền thoại và nhãn Bronze..Challenger cũ bằng `User::RANK_TIERS` theo tỉ lệ số bài AC distinct / tổng bài `status=1` (Newbie, Beginner, Novice, Coder, Expert, Master, Hacker, Grandmaster); admin override `Admin`/`user-admin`. Màu tên đúng CSS CodeFun (`.user-newbie`…`.user-grandmaster` rainbow 5s, `.user-admin` maroon) ở `/rating`, `/rating/problem`, `/user/view`, mọi biến thể BXH contest. Vẫn giữ số rating Elo trong DB/trang user nhưng không dùng để phân bậc. BXH số bài (`/rating/problem`) tính cả bài nộp contest.
- **Lịch nộp bài GitHub trên `/user/view`**: `User::getSubmissionCalendar()` + partial `views/user/_submission_calendar.php` — lưới 53 tuần CN–T7, đếm bài nộp `hidden=0` theo ngày (Asia/Ho_Chi_Minh), 5 mức xanh 0/1–2/3–5/6–9/10+, nhãn tháng, tổng 12 tháng, tooltip tiếng Việt, CSS thuần không cần JS.
- **Chặn khách**: chỉ còn trang chủ + luồng đăng nhập/xác thực; mọi trang bài/contest/rating/user/solution/wiki/discuss/group/homework/judge-status + `/admin` + `/polygon` đều redirect `/site/login` (route lạ vẫn 404). `modules/polygon/controllers/DefaultController` được bổ sung AccessControl `@`.
- **Virtual contest**: `/contest/virtual?id=<contest>` tạo shadow row `virtual_of=<id>` cho user (idempotent), clone `contest_problem` + `contest_user`; chỉ chủ/admin xem (`canView`), cấm register/standing2 người khác; nộp bài trong contest ảo vẫn được judge chấm nhưng `getUsedSubmitCount` bỏ qua, `calRating` bỏ qua, ẩn khỏi danh sách/trang chủ/form admin; mục "Contest luyện tập ảo của bạn" ở `/contest/index`.
- **So sánh 2 bài nộp (admin)**: `/admin/solution/compare?a=&b=` (ROLE_ADMIN) — thẻ tổng quan 2 bài + bảng subtask/test từ `solution_info.run_info` (verdict/thời gian/bộ nhớ), đánh dấu khác biệt, tổng điểm Δ; nút truy cập ở `/admin/solution/index`.
- **Trạng thái judge**: `/site/judge-status` (học sinh/admin xem được; khách bị redirect login) — số đang chờ, đã chấm 1h/hôm nay, lần chấm gần nhất, cảnh báo kẹt quá 5 phút; link ở footer.
- **Sửa calRating**: guard `virtual_of`; bỏ `return` sớm khi 1 user đã có `rating_change` (giờ chỉ skip user đó → idempotent); guard `$rankResult` thiếu user; sửa `usort` comparator dùng `<=>` đúng chiều; prefix `{{%contest_user}}`.
- Migration bookkeeping: 3 migration cũ chưa ghi nhận (`m261223_000001_solution_hidden`, `m261223_000002_solution_info_fk`, `m261229_000001_problem_submit_limit`) đã `migrate/mark`, sau đó `m270101_000001_contest_virtual_of` đã apply (bảng `migration` có đủ).
- Đã test (2027-01-02): `run_regression_jan2027.sh` ALL_PASS — `test_features_jan2027.py` PASS (gồm CodeFun rank/màu tên, lịch nộp bài, ma trận chặn khách, cleanup baseline động), `test_admin_solution_http.py` PASS (guest redirect, chủ bài nộp thấy bài của mình trong contest OI, counters +1 khi rejudge rồi khôi phục, AUTO_INCREMENT khôi phục), `verify_hsg_final.py` PASS, `audit_smoke.py` PASS (98 request, 0 bất thường; đã chuyển sang `time.monotonic()` tránh cảnh báo SLOW ảo do đồng hồ WSL nhảy), cùng các test hồi quy khác PASS. DB sạch sau test: solution 125 bài / max id 288 / AUTO_INCREMENT 289, solution_info 125, không contest ảo/tạm, rating users khôi phục NULL, bộ đếm problem khôi phục.

## 12. Đã sửa xong đợt trước (2026-12-31, commit `18f9947` + đợt tiếp)

Đợt 1 + bảo mật + hiệu suất: xem message 2 commit gần nhất trong `git log`. nổi bật:
500 `/admin` (2 chỗ `HTTP_ACCEPT_LANGUAGE`), `/admin/update` (URL chết + thiếu view), ngày trang chủ,
`isContestAdmin` (so created_by), thiếu `return` ở toggle admin, `updateproblem` sai biến, clarify null,
`/solution/result` trắng trang → thông báo + mở cho IOI, đuôi Pascal, verdict `asJson`, socket notify an toàn,
upload test-data (basename + regex CRLF + quyền `judge/data` cho www-data), SQLi GenerateUserForm,
login chặn INACTIVE/DISABLE, mail try/catch, nginx deny PHP uploads, robots.txt, bỏ `index-test.php`,
thảo luận chặn khách + ép status, search nhóm OR (chặn lộ bài ẩn), `Setting::get` guard,
VerifyEmailForm token 1 lần, sắp xếp lại kiểm tra thời gian trước giới hạn lượt nộp trong luồng nộp contest.

## 13. Việc còn lại (todo đã thống nhất với người dùng)

**Đợt 2 (cần test kỹ, ảnh hưởng luồng đang chạy):**
1. Bật lại CSRF cho `modules/admin/controllers/ProblemController`, `modules/polygon/controllers/ProblemController`, `controllers/ImageController` (hiện `enableCsrfValidation=false`) — phải test mọi luồng upload/import/SPJ compile.
2. Xác thực socket 2120/2121 (hiện ai cũng gửi `login` với uid tùy ý → giả thông báo).
3. Rotate `cookieValidationKey` (hardcode trong `config/web.php`) + đổi mật khẩu DB `12345` (HS sẽ phải đăng nhập lại).
4. Chống race double-submit (đếm lượt + insert không transaction).

**Đợt 3 (lớn hơn, bàn lại):**
5. Admin "Tạo user" đang hỏng (form thiếu username, password không hash) — sửa hoặc gỡ.
6. `SignupForm` + view đăng ký bị bỏ hoang — nối lại hoặc gỡ (README ghi "đăng ký công khai đã tắt" → có thể chỉ cần gỡ code chết).
7. Nâng cấp: Yii 2.0.47 → bản 2.0.x mới; swiftmailer (EOL) → symfony/mailer; bootstrap 3, jquery 3.6.1, workerman 4.1.4.
8. HTTPS (tự ký hoặc Let's Encrypt nếu có domain).
9. Lỗi còn biết nhưng chưa sửa (rủi ro thấp, cần cân nhắc): `chr(65+num)` nhãn câu hỏi >26 bài; `Solution::afterSave` dùng `user->identity->language` (fatal nếu lưu ngoài web session); DiscussController gán `entity=PROBLEM` cứng khi trả lời thread contest; `UserController::actionSetting` fatal nếu user chưa có profile row; đăng xuất bằng link GET; mật khẩu tài khoản dự thi plaintext trong `contest_user.user_password`.

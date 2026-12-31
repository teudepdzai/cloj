# CLOJ — Online Judge cho THCS Cát Linh

<p align="center">
  <img src="web/images/cloj-wordmark.png" alt="CLOJ" height="120">
</p>

**CLOJ** là hệ thống chấm điểm lập trình trực tuyến (Online Judge) được tùy biến cho
**THCS Cát Linh**, từ mã nguồn [Greenhat Online Judge](https://github.com/VietThienTran/onlinejudge)
phát triển trên nền tảng mã nguồn mở [HUSTOJ](https://github.com/zhblue/hustoj).

Học sinh nộp mã nguồn (C, C++, Java, Python3, Pascal...), hệ thống tự động biên dịch và
chấm theo bộ dữ liệu kiểm tra (test) đã chuẩn bị sẵn, phục vụ luyện tập và tổ chức các cuộc thi.

Repo này: <https://github.com/teudepdzai/cloj>

> 🤖 **Cho trợ lý AI**: đọc [AGENTS.md](AGENTS.md) trước khi sửa đổi — có kiến trúc,
> ngữ nghĩa database, quy tắc vàng, bẫy môi trường và danh sách todo đã thống nhất.

## Khác biệt so với bản Greenhat gốc

- Giao diện và nhận diện CLOJ (logo, hình ảnh trường) tại `web/images/`, bố cục trang chủ được rút gọn.
- **Đăng ký tài khoản công khai đã tắt** — tài khoản học sinh do giáo viên/admin cấp.
- Mặc định chạy **production** (`YII_DEBUG=false`, `YII_ENV=prod` trong `web/index.php`).
- Thông tin đăng nhập cơ sở dữ liệu **không nằm trong git**: dùng file mẫu `*.example` rồi tạo bản thật ở máy (đã khai báo trong `.gitignore`).
- Đã thêm patch `judge/src/okcalls64-modern-syscalls.patch` để dispatcher biên dịch/chạy được trên kernel hiện đại.
- Đã kiểm chứng chạy thực tế trên **Ubuntu 24.04 + PHP 8.3 + Nginx + MySQL** (kể cả trong WSL2 trên Windows).

## Tính năng kế thừa từ Greenhat Online Judge

- OI Mode — chấm theo chế độ OI/IOI, cấu hình điểm theo từng subtask.
- Scrollboard — hiệu ứng cuộn bảng điểm khi công bố kết quả cuộc thi offline.
- Groups — tạo nhóm, giao bài tập, tổ chức thi trong nhóm.
- Testlib — hỗ trợ `testlib.h` cho special judge.
- Contest offline/online — phân quyền tài khoản theo thể thức cuộc thi.
- Print service / in đề PDF, tải bài nộp của thí sinh để kiểm tra trùng lặp mã nguồn.
- Thông báo (notification) dạng popup trong cuộc thi.
- Tags gắn thẻ bài tập; hệ thống Polygon hỗ trợ soạn bài và sinh dữ liệu kiểm tra.
- Đa ngôn ngữ lập trình: C, C++, Java, Python3, Pascal.

## Yêu cầu hệ thống

- Linux Ubuntu 22.04 trở lên (đã kiểm chứng trên Ubuntu 24.04). Trên Windows dùng WSL2.
- `nginx`, `mysql-server`, `php8.3-fpm` và các extension `php8.3-mysql`, `php8.3-common`, `php8.3-gd`, `php8.3-zip`, `php8.3-mbstring`, `php8.3-xml`.
- Công cụ biên dịch dispatcher/polygon: `git`, `make`, `gcc`, `g++`, `libmysqlclient-dev`, `libmysql++-dev`.
- Tùy chọn theo ngôn ngữ chấm: `openjdk-11-jdk` (Java), `fp-compiler` (Pascal).

## Cài đặt

### 1. Cài gói phần mềm

```bash
sudo apt update
sudo apt install nginx mysql-server php8.3-fpm php8.3-mysql php8.3-common php8.3-gd php8.3-zip php8.3-mbstring php8.3-xml
sudo apt install libmysqlclient-dev libmysql++-dev git make gcc g++ fp-compiler openjdk-11-jdk
```

### 2. Tạo người dùng chạy chấm bài và lấy mã nguồn

```bash
sudo /usr/sbin/useradd -m -u 1536 judge
sudo -u judge git clone https://github.com/teudepdzai/cloj.git /home/judge/onlinejudge
cd /home/judge/onlinejudge
```

Thư mục `vendor/` đã đi kèm trong repo. Nếu cần cài lại phụ thuộc PHP:

```bash
sudo -u judge composer install
```

### 3. Tạo cơ sở dữ liệu

```bash
mysql -u root -p
```

```sql
CREATE DATABASE onlinejudge;
CREATE USER 'oj_app'@'localhost' IDENTIFIED BY 'đổi-mật-khẩu-này';
GRANT ALL PRIVILEGES ON onlinejudge.* TO 'oj_app'@'localhost';
FLUSH PRIVILEGES;
EXIT;
```

### 4. Cấu hình (từ file mẫu — không commit bản thật lên git)

```bash
cd /home/judge/onlinejudge
cp config/db.php.example config/db.php
cp judge/config.ini.example judge/config.ini
cp polygon/config.ini.example polygon/config.ini
```

Điền `username`/`password` (hoặc `OJ_USER_NAME`/`OJ_PASSWORD`) trong 3 file trên khớp với bước 3.

### 5. Khởi tạo dữ liệu và tài khoản admin đầu tiên

```bash
cd /home/judge/onlinejudge
sudo ./yii install
```

Làm theo các câu hỏi trên màn hình (tạo bảng dữ liệu và tài khoản admin đầu tiên, đặt mật khẩu mạnh).

### 6. Biên dịch dispatcher và polygon

```bash
cd /home/judge/onlinejudge/judge && sudo make
cd /home/judge/onlinejudge/polygon && sudo make
```

### 7. Cấu hình Nginx trỏ về thư mục `web/`

Tạo `/etc/nginx/sites-available/cloj` với nội dung:

```nginx
server {
    listen 80 default_server;
    listen [::]:80 default_server;

    root /home/judge/onlinejudge/web;
    index index.php;

    server_name _;
    client_max_body_size 128M;

    location / {
        try_files $uri $uri/ /index.php?$args;
    }

    location ~ \.php$ {
        include snippets/fastcgi-php.conf;
        fastcgi_pass unix:/run/php/php8.3-fpm.sock;
    }

    location ~ /\. {
        deny all;
    }
}
```

Kích hoạt site (gỡ site mặc định nếu trùng cổng 80):

```bash
sudo ln -s /etc/nginx/sites-available/cloj /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx php8.3-fpm
```

Các thư mục web cần ghi (upload bài nộp, cache, ảnh sinh tự động):

```bash
sudo chown -R www-data:www-data /home/judge/onlinejudge/runtime /home/judge/onlinejudge/web/assets /home/judge/onlinejudge/web/uploads
sudo chmod -R 775 /home/judge/onlinejudge/runtime /home/judge/onlinejudge/web/assets /home/judge/onlinejudge/web/uploads
```

### 8. Chạy dispatcher như một dịch vụ systemd

Tạo `/etc/systemd/system/onlinejudge-judge.service`:

```ini
[Unit]
Description=CLOJ judge dispatcher
After=network.target mysql.service
Requires=mysql.service

[Service]
Type=forking
PIDFile=/home/judge/onlinejudge/judge/etc/judge.pid
WorkingDirectory=/home/judge/onlinejudge/judge
ExecStart=/home/judge/onlinejudge/judge/dispatcher
Restart=always
RestartSec=3
User=root

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now onlinejudge-judge
```

Polygon (dùng khi soạn bài) chạy tương tự từ thư mục `polygon/` bằng `./polygon`, hoặc tạo unit systemd tương tự.

### 9. Kiểm tra

```bash
sudo systemctl status nginx mysql php8.3-fpm onlinejudge-judge --no-pager
curl -I http://localhost
```

Mở <http://localhost> trên trình duyệt và đăng nhập bằng tài khoản admin đã tạo ở bước 5
(tài khoản học sinh do admin cấp trong trang quản trị, đăng ký công khai đã tắt).

## Cấu trúc thư mục chính

| Thư mục | Vai trò |
|---|---|
| `web/` | Điểm vào web (`index.php`), tài nguyên tĩnh, ảnh upload |
| `config/` | Cấu hình Yii2 (DB dùng `db.php.example`) |
| `controllers/`, `models/`, `views/` | Mã nguồn web chính |
| `modules/admin/` | Trang quản trị (bài tập, cuộc thi, tài khoản...) |
| `modules/polygon/` | Giao diện hệ thống Polygon soạn bài |
| `judge/` | Bộ chấm: dispatcher viết bằng C++ (`src/`), cấu hình `config.ini` |
| `polygon/` | Engine Polygon sinh và kiểm tra dữ liệu bài |
| `migrations/` | Các thay đổi cấu trúc cơ sở dữ liệu |

## Vận hành

- Log ứng dụng: `runtime/logs/app.log`; log dispatcher: `judge/log/`; log nginx: `/var/log/nginx/error.log`.
- Nhật ký dịch vụ: `journalctl -u onlinejudge-judge -f`, `journalctl -u php8.3-fpm -f`.
- Khởi động lại sau khi sửa cấu hình: `sudo systemctl restart nginx php8.3-fpm onlinejudge-judge`.

## Cập nhật mã nguồn bằng git

Máy chủ đang chạy đặt tại `/home/judge/onlinejudge` với hai remote:

- `origin` — repo gốc Greenhat Online Judge (`VietThienTran/onlinejudge`), dùng để lấy cập nhật upstream (`git fetch origin`).
- `cloj` — repo này (`teudepdzai/cloj`), dùng để đẩy các thay đổi tùy biến (`git push`).

Quy tắc: **không commit file cấu hình thật** (`config/db.php`, `judge/config.ini`, `polygon/config.ini` — đã có trong `.gitignore`),
binary đã biên dịch và dữ liệu runtime cũng không đưa lên git; chỉ commit mã nguồn, giao diện và cấu hình mẫu `*.example`.

## Ghi nhận nguồn

- Greenhat Online Judge — <https://github.com/VietThienTran/onlinejudge> (các cựu thành viên đội tuyển OLP-ICPC, Trường Đại học Kỹ thuật Hậu cần CAND).
- Nền tảng gốc: [HUSTOJ](https://github.com/zhblue/hustoj).
- Giấy phép: xem file `LICENSE` trong thư mục gốc của repo.
- Bản tùy biến CLOJ cho THCS Cát Linh.

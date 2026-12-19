# Mini Online Judge (MVP) — 100% FREE trên Render

Hệ thống Online Judge tối ưu cho quy mô 4–5 người dùng đồng thời, hỗ trợ Python 3 và C/C++.

Kiến trúc tách 2 dịch vụ độc lập trên Render:

- `backend/` → Render **Web Service (Docker)**, 1 container, giới hạn 512 MB RAM / 0.1 CPU.
- `frontend/` → Render **Static Site** (React + Vite), không tốn RAM backend.

---

## Cấu trúc thư mục

```
mini-oj/
├── backend/                      # Render Web Service (Docker)
│   ├── Dockerfile                # python:3.11-slim + g++, uvicorn 1 worker
│   ├── main.py                   # FastAPI: /health, /problems, /submit, /submissions/{id}
│   ├── requirements.txt
│   ├── .env.example
│   └── README.md
├── frontend/                     # Render Static Site (Vite + React)
│   ├── index.html
│   ├── app.js                    # Cold start retry, poll 1.5s
│   ├── style.css
│   └── .env.example
└── README.md                     # Hướng dẫn deploy (file này)
```

---

## 1. Triển khai Backend lên Render (Web Service - Docker)

### Bước 1: Tạo Web Service
1. Vào https://dashboard.render.com
2. **"New +" → "Web Service"**
3. Kết nối GitHub repo chứa thư mục `mini-oj/backend/` (hoặc upload trực tiếp)
4. Runtime: **Docker**
5. Tên service (ví dụ: `mini-oj-backend`)

### Bước 2: Cấu hình Docker
Render sẽ sử dụng `Dockerfile` trong thư mục `backend/`. Dockerfile đã cấu hình:
- Base image `python:3.11-slim`, cài `g++` (`--no-install-recommends`, xóa apt lists)
- Chạy `uvicorn main:app --host 0.0.0.0 --port ${PORT} --workers 1`
- Lắng nghe `0.0.0.0:$PORT` (Render tự cấp `PORT`)

### Bước 3: Biến môi trường
Trong Render → Environment Variables, thêm:

| Key | Giá trị |
|-----|---------|
| `ALLOWED_ORIGINS` | `https://mini-oj-frontend.onrender.com` (hoặc `*` cho dev) |
| `PORT` | `10000` |

### Bước 4: Deploy
Render tự build Docker image và chạy. Sau khi xong:
- Mở `https://mini-oj-backend.onrender.com/health` → `{ "status": "ok" }`

> Lưu ý: Render Free tier web service ngủ sau 15 phút không có traffic. Lần gọi đầu tiên có thể mất ~1 phút để đánh thức. Frontend đã xử lý retry và hiển thị thông báo "Đang đánh thức server...".

---

## 2. Triển khai Frontend lên Render (Static Site)

### Bước 1: Tạo Static Site
1. Trong cùng project Render, **"New +" → "Static Site"**
2. Kết nối GitHub repo chứa `mini-oj/frontend/` (hoặc upload trực tiếp)
3. Build command: `npm install && npm run build` (nếu dùng Vite build) hoặc để trống nếu chỉ upload file tĩnh
4. Publish directory: `mini-oj/dist` (nếu build) hoặc `mini-oj/frontend/` (nếu upload file thô)
5. Tên site: `mini-oj-frontend`

### Bước 2: Biến môi trường
Trong Render → Environment Variables:

| Key | Giá trị |
|-----|---------|
| `VITE_API_BASE_URL` | `https://mini-oj-backend.onrender.com` |

### Bước 3: Gán URL backend vào frontend
Render Static Site không inject env trực tiếp vào file JS tĩnh. Sửa file `frontend/app.js`, thay dòng:

```js
const API = (window.__OJ_API_BASE__ || "").replace(/\/$/, "");
```

thành:

```js
const API = "https://mini-oj-backend.onrender.com".replace(/\/$/, "");
```

Sau đó push frontend lên GitHub, Render sẽ rebuild.

Mở: `https://mini-oj-frontend.onrender.com`

---

## 3. Cách dùng

1. Mở frontend URL.
2. Chờ thông báo "Server sẵn sàng chấm bài" (nếu backend đang ngủ, chờ ~1 phút).
3. Chọn bài tập → Chọn ngôn ngữ → Nhập code → **Nộp bài**.
4. UI tự poll kết quả mỗi 1.5 giây cho đến khi có kết quả cuối (AC/WA/TLE/RE/CE).
5. Xem lịch sử nộp gần đây.

### 2 bài tập mẫu có sẵn

| ID | Tiêu đề | Kết quả kiểm thử |
|----|---------|------------------|
| `prob-1` | Tổng hai số | Code đúng → AC; code sai công thức → WA |
| `prob-2` | Tổng 1 đến n | Code dùng công thức → AC; code vô hạn vòng lặp → TLE; code lỗi cú pháp → CE |

---

## 4. Rủi ro & hạn chế (Render Free)

1. **512 MB RAM / 0.1 CPU:** Đủ cho 4–5 người dùng submit tuần tự nhờ 1 worker. Không chạy song song → không tràn RAM.
2. **Render Free Sleep:** Backend ngủ sau 15 phút idle. Frontend đã xử lý cold start retry.
3. **RAM lưu tạm:** Submission lưu trong RAM (deque 100 bản), mất khi service restart. Không lưu database lâu dài.
4. **Không sandbox cứng:** Chạy `g++` / `python3` trực tiếp trong container. Chỉ dùng cho nhóm nhỏ nội bộ, không public công khai.

---

## 5. Thời gian hoàn thành (ước tính)

| Giai đoạn | Công việc | Thời gian |
|-----------|-----------|-----------|
| 1 | Backend: main.py, judge_runner, worker, Dockerfile | 2–3 giờ |
| 2 | Frontend: HTML/JS, cold start, polling | 1–2 giờ |
| 3 | Deploy Render (Web Service + Static Site), cấu hình env | 1 giờ |
| 4 | Kiểm tra e2e (AC, WA, TLE, CE) | 1 giờ |
| **Tổng** | | **~5–7 giờ** |

---

## 6. Mức độ hiệu quả

- **Chi phí:** $0 (Render Web Service free + Render Static Site free, không cần credit card).
- **RAM tối ưu:** 1 worker, `g++ -O0` với các tham số tiết kiệm RAM, `resource.setrlimit` giới hạn tiến trình con 256 MB.
- **Khả năng mở rộng:** Dễ thay storage bằng DB ngoài (Supabase/Neon); dễ thêm ngôn ngữ mới.

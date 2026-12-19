# Mini Online Judge Backend

Chạy 100% FREE trên **Render Web Service (Docker)** với giới hạn 512 MB RAM / 0.1 CPU.

## Tính năng
- `GET /health` — kiểm tra server
- `GET /problems` — danh sách bài tập mẫu
- `POST /submit` — nộp bài, trả `202` kèm `submission_id` (trạng thái queued)
- `GET /submissions/{id}` — tra cứu kết quả chấm bài
- `GET /submissions` — danh sách gần đây (tối đa 100 bản)
- CORS qua biến môi trường `ALLOWED_ORIGINS`

## Tối ưu RAM
- 1 process uvicorn (`--workers 1`)
- 1 background worker (`asyncio.Queue`) chấm tuần tự, không song song
- C++ compile: `g++ -O0 -std=c++17 --param ggc-min-expand=10 --param ggc-min-heapsize=8192 -pipe`
- Giới hạn RAM tiến trình con 256 MB qua `resource.setrlimit`
- Giới hạn source 64 KB, output 512 KB
- Lưu submission trong RAM (deque 100 bản), xóa tự động khi quá giới hạn

## Biến môi trường (Render)
| Key | Giá trị mẫu |
|-----|-------------|
| `ALLOWED_ORIGINS` | `https://your-frontend.onrender.com` |
| `MAX_SOURCE_KB` | `64` |
| `COMPILE_TIMEOUT` | `15` |
| `RUN_TIMEOUT` | `3` |
| `MAX_OUTPUT_KB` | `512` |
| `MAX_MEMORY_MB` | `256` |
| `PORT` | `10000` |

## Deploy lên Render
1. Tạo **Web Service** trên Render, chọn **Deploy using Docker**.
2. Kết nối repo GitHub chứa thư mục `mini-oj/backend/` (hoặc upload Dockerfile + source).
3. Render tự cổng `PORT` (mặc định 10000), Dockerfile đã cấu hình `uvicorn main:app --host 0.0.0.0 --port $PORT --workers 1`.
4. Thêm biến môi trường theo bảng ở trên.
5. Sau khi deploy, mở `https://<ten-service>.onrender.com/health` → `{ "status": "ok" }`.

> Lưu ý: Render Free tier web service ngủ sau 15 phút không có traffic. Lần gọi đầu tiên có thể mất ~1 phút để đánh thức. Frontend đã xử lý trường hợp này.

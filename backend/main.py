"""Mini Online Judge API — chạy 100% FREE trên Render Web Service (Docker).

- 1 process uvicorn (--workers 1) để tiết kiệm RAM.
- 1 background worker (asyncio.Queue) chấm bài tuần tự, không song song.
- Trạng thái submission lưu trong RAM (deque tối đa 100 bản ghi).
- Giới hạn RAM/CPU cho tiến trình con qua resource.setrlimit.
"""

import asyncio
import json
import os
import resource
import subprocess
import tempfile
import time
from collections import deque
from typing import Any, Deque, Dict, List, Optional

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# ---------------------------------------------------------------------- #
# Cấu hình từ biến môi trường
# ---------------------------------------------------------------------- #
PORT = int(os.getenv("PORT", "10000"))
ALLOWED_ORIGINS = [o.strip() for o in os.getenv("ALLOWED_ORIGINS", "*").split(",") if o.strip()]
MAX_SOURCE_KB = int(os.getenv("MAX_SOURCE_KB", "64"))
COMPILE_TIMEOUT = int(os.getenv("COMPILE_TIMEOUT", "15"))
RUN_TIMEOUT = int(os.getenv("RUN_TIMEOUT", "3"))
MAX_OUTPUT_KB = int(os.getenv("MAX_OUTPUT_KB", "512"))
MAX_MEMORY_MB = int(os.getenv("MAX_MEMORY_MB", "256"))
MAX_SUBMISSIONS_CACHE = int(os.getenv("MAX_SUBMISSIONS_CACHE", "100"))

MAX_OUTPUT_BYTES = MAX_OUTPUT_KB * 1024
MAX_SOURCE_BYTES = MAX_SOURCE_KB * 1024
MAX_MEMORY_BYTES = MAX_MEMORY_MB * 1024 * 1024

# ---------------------------------------------------------------------- #
# Lưu trữ tạm trong RAM
# ---------------------------------------------------------------------- #
submissions: Deque[Dict[str, Any]] = deque(maxlen=MAX_SUBMISSIONS_CACHE)
submissions_by_id: Dict[str, Dict[str, Any]] = {}


def _now() -> float:
    return time.time()


def _new_submission_id() -> str:
    return f"sub-{int(_now() * 1000)}"


def _create_submission(problem_id: str, language: str, source_code: str) -> Dict[str, Any]:
    sub = {
        "id": _new_submission_id(),
        "problem_id": problem_id,
        "language": language,
        "source_code": source_code,
        "status": "queued",
        "score": 0,
        "total_time_ms": 0,
        "result": None,
        "created_at": _now(),
        "finished_at": None,
    }
    submissions.appendleft(sub)
    submissions_by_id[sub["id"]] = sub
    return sub


def _get_submission(sub_id: str) -> Optional[Dict[str, Any]]:
    return submissions_by_id.get(sub_id)


def _update_submission(sub_id: str, **fields) -> Optional[Dict[str, Any]]:
    sub = _get_submission(sub_id)
    if sub is None:
        return None
    sub.update(fields)
    return sub


# ---------------------------------------------------------------------- #
# Các bài tập mẫu
# ---------------------------------------------------------------------- #
PROBLEMS: List[Dict[str, Any]] = [
    {
        "id": "prob-1",
        "title": "Tổng hai số",
        "description": "Nhập hai số nguyên a, b. In ra tổng a + b.",
        "difficulty": "easy",
        "languages": ["python", "cpp"],
        "tests": [
            {"id": 0, "input": "3 5\n", "expected_output": "8\n", "timeout": 3},
            {"id": 1, "input": "10 20\n", "expected_output": "30\n", "timeout": 3},
            {"id": 2, "input": "1 1\n", "expected_output": "2\n", "timeout": 3},
        ],
    },
    {
        "id": "prob-2",
        "title": "Tính tổng 1 đến n",
        "description": "Nhập số nguyên n (1 ≤ n ≤ 10^9). In ra tổng 1 + 2 + ... + n.",
        "difficulty": "easy",
        "languages": ["python", "cpp"],
        "tests": [
            {"id": 0, "input": "5\n", "expected_output": "15\n", "timeout": 3},
            {"id": 1, "input": "1000000000\n", "expected_output": "500000000500000000\n", "timeout": 3},
        ],
    },
]


# ---------------------------------------------------------------------- #
# Judge runner (tối ưu RAM)
# ---------------------------------------------------------------------- #
def _normalize(text: Optional[str]) -> str:
    if text is None:
        return ""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    lines = [line.rstrip() for line in text.split("\n")]
    while lines and lines[-1] == "":
        lines.pop()
    while lines and lines[0] == "":
        lines.pop(0)
    return "\n".join(lines)


def _read_limited(path: str, max_bytes: int) -> str:
    try:
        with open(path, "rb") as f:
            data = f.read(max_bytes + 1)
        if len(data) > max_bytes:
            data = data[:max_bytes] + b"\n... (output truncated) ..."
        return data.decode("utf-8", errors="replace")
    except FileNotFoundError:
        return ""
    except Exception as e:
        return f"<error reading output: {e}>"


def _set_child_limits() -> None:
    """Áp dụng giới hạn RAM cho tiến trình con (Linux)."""
    try:
        resource.setrlimit(resource.RLIMIT_AS, (MAX_MEMORY_BYTES, MAX_MEMORY_BYTES))
    except (ValueError, OSError):
        pass


def _run_cmd(cmd: List[str], cwd: str, timeout: int, stdin_data: Optional[str] = None):
    start = time.time()
    try:
        proc = subprocess.run(
            cmd,
            cwd=cwd,
            capture_output=True,
            timeout=timeout,
            input=stdin_data,
            text=True,
            preexec_fn=_set_child_limits,
        )
        elapsed = (time.time() - start) * 1000
        return proc.returncode, proc.stdout, proc.stderr, elapsed
    except subprocess.TimeoutExpired:
        elapsed = (time.time() - start) * 1000
        return -1, "", "TimeoutExpired", elapsed
    except Exception as e:
        elapsed = (time.time() - start) * 1000
        return -1, "", str(e), elapsed


def judge_submission(source_code: str, language: str, tests: List[dict]) -> Dict[str, Any]:
    if len(source_code.encode("utf-8")) > MAX_SOURCE_BYTES:
        return {
            "overall": "CE",
            "compile_error": f"Source quá dài (> {MAX_SOURCE_KB} KB)",
            "test_results": [],
            "total_time_ms": 0,
        }

    with tempfile.TemporaryDirectory(prefix="oj_") as workdir:
        if language == "cpp":
            src_path = os.path.join(workdir, "main.cpp")
            bin_path = os.path.join(workdir, "main")
            with open(src_path, "w", encoding="utf-8") as f:
                f.write(source_code)

            # Compile với các tùy chọn tiết kiệm RAM
            rc, out, err, elapsed = _run_cmd(
                [
                    "g++",
                    "-O0",
                    "-std=c++17",
                    "--param",
                    "ggc-min-expand=10",
                    "--param",
                    "ggc-min-heapsize=8192",
                    "-pipe",
                    src_path,
                    "-o",
                    bin_path,
                ],
                cwd=workdir,
                timeout=COMPILE_TIMEOUT,
            )
            if rc != 0:
                return {
                    "overall": "CE",
                    "compile_error": err[:MAX_OUTPUT_BYTES] if isinstance(err, str) else str(err)[:MAX_OUTPUT_BYTES],
                    "test_results": [],
                    "total_time_ms": elapsed,
                }

            return _run_tests_cpp(bin_path, tests, workdir)

        elif language == "python":
            src_path = os.path.join(workdir, "main.py")
            with open(src_path, "w", encoding="utf-8") as f:
                f.write(source_code)
            return _run_tests_python(src_path, tests, workdir)

        else:
            return {
                "overall": "CE",
                "compile_error": f"Ngôn ngữ không hỗ trợ: {language}",
                "test_results": [],
                "total_time_ms": 0,
            }


def _run_tests_cpp(bin_path: str, tests: List[dict], workdir: str) -> Dict[str, Any]:
    test_results: List[dict] = []
    overall = "AC"
    total_time = 0.0

    for t in tests:
        inp = t.get("input", "")
        expected = t.get("expected_output", "")
        timeout = t.get("timeout", RUN_TIMEOUT)

        start = time.time()
        try:
            rc, stdout, stderr, elapsed = _run_cmd(
                [bin_path],
                cwd=workdir,
                timeout=timeout,
                stdin_data=inp,
            )
            elapsed_ms = elapsed
        except Exception as e:
            elapsed_ms = (time.time() - start) * 1000
            test_results.append(
                {
                    "test_id": t["id"],
                    "status": "RE",
                    "time_ms": elapsed_ms,
                    "expected": _normalize(expected),
                    "actual": "",
                    "error": str(e),
                }
            )
            overall = "RE"
            total_time += elapsed_ms
            continue

        total_time += elapsed_ms

        if rc == -1 and stderr == "TimeoutExpired":
            test_results.append(
                {
                    "test_id": t["id"],
                    "status": "TLE",
                    "time_ms": elapsed_ms,
                    "expected": _normalize(expected),
                    "actual": "",
                    "error": f"Timeout sau {timeout}s",
                }
            )
            overall = "TLE"
            continue

        if rc != 0:
            test_results.append(
                {
                    "test_id": t["id"],
                    "status": "RE",
                    "time_ms": elapsed_ms,
                    "expected": _normalize(expected),
                    "actual": _read_limited_binary(stdout),
                    "error": stderr or f"Exit code {rc}",
                }
            )
            overall = "RE"
            continue

        if _normalize(stdout) == _normalize(expected):
            test_results.append(
                {
                    "test_id": t["id"],
                    "status": "AC",
                    "time_ms": elapsed_ms,
                    "expected": _normalize(expected),
                    "actual": _normalize(stdout),
                }
            )
        else:
            test_results.append(
                {
                    "test_id": t["id"],
                    "status": "WA",
                    "time_ms": elapsed_ms,
                    "expected": _normalize(expected),
                    "actual": _normalize(stdout),
                }
            )
            overall = "WA"

    return {"overall": overall, "test_results": test_results, "total_time_ms": total_time}


def _read_limited_binary(data: str) -> str:
    return data[:MAX_OUTPUT_BYTES] if isinstance(data, str) else str(data)[:MAX_OUTPUT_BYTES]


def _run_tests_python(src_path: str, tests: List[dict], workdir: str) -> Dict[str, Any]:
    test_results: List[dict] = []
    overall = "AC"
    total_time = 0.0

    env = os.environ.copy()
    env["PYTHONUNBUFFERED"] = "1"

    for t in tests:
        inp = t.get("input", "")
        expected = t.get("expected_output", "")
        timeout = t.get("timeout", RUN_TIMEOUT)

        start = time.time()
        try:
            rc, stdout, stderr, elapsed = _run_cmd(
                ["python3", src_path],
                cwd=workdir,
                timeout=timeout,
                stdin_data=inp,
                env=env,
            )
            elapsed_ms = elapsed
        except Exception as e:
            elapsed_ms = (time.time() - start) * 1000
            test_results.append(
                {
                    "test_id": t["id"],
                    "status": "RE",
                    "time_ms": elapsed_ms,
                    "expected": _normalize(expected),
                    "actual": "",
                    "error": str(e),
                }
            )
            overall = "RE"
            total_time += elapsed_ms
            continue

        total_time += elapsed_ms

        if rc == -1 and stderr == "TimeoutExpired":
            test_results.append(
                {
                    "test_id": t["id"],
                    "status": "TLE",
                    "time_ms": elapsed_ms,
                    "expected": _normalize(expected),
                    "actual": "",
                    "error": f"Timeout sau {timeout}s",
                }
            )
            overall = "TLE"
            continue

        if rc != 0:
            test_results.append(
                {
                    "test_id": t["id"],
                    "status": "RE",
                    "time_ms": elapsed_ms,
                    "expected": _normalize(expected),
                    "actual": _read_limited_binary(stdout),
                    "error": stderr or f"Exit code {rc}",
                }
            )
            overall = "RE"
            continue

        if _normalize(stdout) == _normalize(expected):
            test_results.append(
                {
                    "test_id": t["id"],
                    "status": "AC",
                    "time_ms": elapsed_ms,
                    "expected": _normalize(expected),
                    "actual": _normalize(stdout),
                }
            )
        else:
            test_results.append(
                {
                    "test_id": t["id"],
                    "status": "WA",
                    "time_ms": elapsed_ms,
                    "expected": _normalize(expected),
                    "actual": _normalize(stdout),
                }
            )
            overall = "WA"

    return {"overall": overall, "test_results": test_results, "total_time_ms": total_time}


# ---------------------------------------------------------------------- #
# Background worker (1 worker duy nhất, tuần tự)
# ---------------------------------------------------------------------- #
class QueueWorker:
    def __init__(self):
        self._queue: asyncio.Queue[Optional[str]] = asyncio.Queue()
        self._task: Optional[asyncio.Task] = None

    async def start(self):
        self._task = asyncio.create_task(self._loop())

    async def stop(self):
        await self._queue.put(None)
        if self._task:
            await self._task

    def enqueue(self, submission_id: str):
        try:
            loop = asyncio.get_running_loop()
            loop.call_soon_threadsafe(self._queue.put_nowait, submission_id)
        except RuntimeError:
            asyncio.run_coroutine_threadsafe(self._queue.put(submission_id), asyncio.get_event_loop())

    async def _loop(self):
        while True:
            sub_id = await self._queue.get()
            if sub_id is None:
                break
            await self._process(sub_id)

    async def _process(self, submission_id: str):
        sub = _get_submission(submission_id)
        if sub is None:
            return

        _update_submission(submission_id, status="running")

        problem = next((p for p in PROBLEMS if p["id"] == sub["problem_id"]), None)
        tests = problem["tests"] if problem else []

        try:
            result = judge_submission(sub["source_code"], sub["language"], tests)
        except Exception as e:
            result = {
                "overall": "RE",
                "compile_error": None,
                "runtime_error": str(e),
                "test_results": [],
                "total_time_ms": 0,
            }

        _update_submission(
            submission_id,
            status=result["overall"],
            score=int(
                (sum(1 for t in result["test_results"] if t["status"] == "AC") / max(1, len(result["test_results"]))) * 100
                if result["test_results"]
                else 0
            ),
            total_time_ms=int(result.get("total_time_ms", 0)),
            result=result,
            finished_at=_now(),
        )


worker = QueueWorker()

# ---------------------------------------------------------------------- #
# FastAPI app
# ---------------------------------------------------------------------- #
app = FastAPI(title="Mini Online Judge API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS if ALLOWED_ORIGINS != ["*"] else ["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
async def _startup():
    await worker.start()


@app.on_event("shutdown")
async def _shutdown():
    await worker.stop()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/problems")
def list_problems():
    public = []
    for p in PROBLEMS:
        public.append(
            {
                "id": p["id"],
                "title": p["title"],
                "description": p["description"],
                "difficulty": p["difficulty"],
                "languages": p["languages"],
                "tests": [
                    {"id": t["id"], "input": t["input"], "timeout": t["timeout"]}
                    for t in p["tests"]
                ],
            }
        )
    return public


class SubmitRequest(BaseModel):
    problem_id: str
    language: str
    source_code: str


@app.post("/submit", status_code=202)
def submit(req: SubmitRequest):
    if req.language not in ("python", "cpp"):
        raise HTTPException(400, "Ngôn ngữ không hỗ trợ")

    problem = next((p for p in PROBLEMS if p["id"] == req.problem_id), None)
    if problem is None:
        raise HTTPException(404, "Không tìm thấy bài tập")
    if req.language not in problem["languages"]:
        raise HTTPException(400, "Bài tập không hỗ trợ ngôn ngữ này")

    sub = _create_submission(req.problem_id, req.language, req.source_code)
    worker.enqueue(sub["id"])
    return {"submission_id": sub["id"], "status": "queued"}


@app.get("/submissions/{submission_id}")
def get_submission(submission_id: str):
    sub = _get_submission(submission_id)
    if sub is None:
        raise HTTPException(404, "Không tìm thấy bản nộp")
    return {
        "id": sub["id"],
        "problem_id": sub["problem_id"],
        "language": sub["language"],
        "status": sub["status"],
        "score": sub["score"],
        "total_time_ms": sub["total_time_ms"],
        "result": sub["result"],
        "created_at": sub["created_at"],
        "finished_at": sub["finished_at"],
    }


@app.get("/submissions")
def list_submissions(limit: int = 50):
    items = list(submissions)[:limit]
    return [
        {
            "id": s["id"],
            "problem_id": s["problem_id"],
            "language": s["language"],
            "status": s["status"],
            "score": s["score"],
            "created_at": s["created_at"],
        }
        for s in items
    ]


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=PORT, workers=1)

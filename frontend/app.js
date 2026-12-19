// Cấu hình API base URL (Render inject qua Environment Variables)
const API = (window.__OJ_API_BASE__ || "").replace(/\/$/, "");

let serverReady = false;
let pollingTimer = null;
let currentSubmissionId = null;

// Elements
const serverBanner = document.getElementById("server-banner");
const serverBannerText = document.getElementById("server-banner-text");
const problemsList = document.getElementById("problems-list");
const submitSection = document.getElementById("submit-section");
const submitProblem = document.getElementById("submit-problem");
const submitLanguage = document.getElementById("submit-language");
const submitCode = document.getElementById("submit-code");
const submitBtn = document.getElementById("submit-btn");
const submitError = document.getElementById("submit-error");
const resultSection = document.getElementById("result-section");
const resultCard = document.getElementById("result-card");
const submissionsList = document.getElementById("submissions-list");

// Helpers
function setBanner(ok, text) {
  serverBanner.className = ok ? "banner banner-ok" : "banner banner-waiting";
  serverBannerText.textContent = text;
  serverReady = ok;
  submitBtn.disabled = !ok;
}

// API call with timeout
async function api(path, opts = {}) {
  const ctrl = new AbortController();
  const timeout = setTimeout(() => ctrl.abort(), 8000);
  try {
    const res = await fetch(`${API}${path}`, {
      ...opts,
      headers: { "Content-Type": "application/json", ...opts.headers },
      signal: ctrl.signal,
    });
    if (!res.ok) {
      const err = await res.json().catch(() => ({ detail: "Lỗi không xác định" }));
      throw new Error(err.detail || "Lỗi API");
    }
    return res.json();
  } finally {
    clearTimeout(timeout);
  }
}

// Health check + cold start retry
async function checkHealth() {
  try {
    const res = await api("/health");
    if (res && res.status === "ok") {
      setBanner(true, "Server sẵn sàng chấm bài.");
      await loadProblems();
      await loadRecentSubmissions();
      return true;
    }
  } catch (_) {
    // server chưa sẵn sàng (Render free sleep)
  }
  setBanner(false, "Đang đánh thức server chấm bài (có thể mất ~1 phút)...");
  return false;
}

// Load problems
async function loadProblems() {
  try {
    const problems = await api("/problems");
    problemsList.innerHTML = problems.map(p => `
      <div class="problem-item" onclick="selectProblem('${p.id}')">
        <div>
          <div class="title">${escapeHtml(p.title)}</div>
          <div class="meta">${escapeHtml(p.description)} · ${(p.languages||[]).join(", ")}</div>
        </div>
        <span class="badge">${p.difficulty}</span>
      </div>
    `).join("");
  } catch (e) {
    problemsList.innerHTML = `<div class="placeholder">Không tải được danh sách bài tập.</div>`;
  }
}

let selectedProblemId = null;
function selectProblem(id) {
  selectedProblemId = id;
  submitSection.style.display = "block";
  submitError.textContent = "";
  submitCode.value = "";
  currentSubmissionId = null;
  resultSection.style.display = "none";
}

// Submit
submitBtn.addEventListener("click", async () => {
  if (!selectedProblemId) return;
  submitBtn.disabled = true;
  submitBtn.textContent = "Đang gửi...";
  submitError.textContent = "";
  try {
    const data = await api("/submit", {
      method: "POST",
      body: JSON.stringify({
        problem_id: selectedProblemId,
        language: submitLanguage.value,
        source_code: submitCode.value,
      }),
    });
    currentSubmissionId = data.submission_id;
    showResult("queued", "Đã vào hàng chờ...", `ID: ${data.submissionId}`);
    startPolling(data.submission_id);
  } catch (e) {
    submitError.textContent = e.message;
    submitBtn.disabled = false;
    submitBtn.textContent = "Nộp bài";
  }
});

// Polling result
function startPolling(id) {
  if (pollingTimer) clearInterval(pollingTimer);
  pollingTimer = setInterval(async () => {
    try {
      const s = await api(`/submissions/${id}`);
      if (s.status === "queued" || s.status === "running") {
        showResult(s.status, "", `ID: ${id}`);
        return;
      }
      clearInterval(pollingTimer);
      pollingTimer = null;
      showResult(s.status, buildDetail(s), `Điểm: ${s.score} · Thời gian: ${s.total_time_ms} ms`);
      submitBtn.disabled = false;
      submitBtn.textContent = "Nộp bài";
      await loadRecentSubmissions();
    } catch (_) {
      // Bỏ qua lỗi tạm thời, tiếp tục poll
    }
  }, 1500);
}

function buildDetail(s) {
  let detail = "";
  if (s.result) {
    if (s.result.compile_error) detail += "Lỗi biên dịch:\n" + s.result.compile_error + "\n";
    if (s.result.runtime_error) detail += "Lỗi runtime:\n" + s.result.runtime_error + "\n";
    const tests = s.result.test_results || [];
    const failed = tests.find(t => t.status !== "AC");
    if (failed) {
      detail += "\nTest #" + failed.test_id + "\nDự kiến:\n" + failed.expected + "\nThực tế:\n" + failed.actual;
    }
  }
  return detail;
}

function showResult(status, detail, meta) {
  resultSection.style.display = "block";
  resultCard.className = "result-card " + status;
  let text = "";
  switch (status) {
    case "queued": text = "Đang vào hàng chờ..."; break;
    case "running": text = "Đang chấm bài..."; break;
    case "AC": text = "✅ Đúng (Accepted)"; break;
    case "WA": text = "❌ Sai (Wrong Answer)"; break;
    case "TLE": text = "⏱ Hết thời gian (TLE)"; break;
    case "RE": text = "💥 Lỗi runtime (RE)"; break;
    case "CE": text = "🛠 Lỗi biên dịch (CE)"; break;
    default: text = status;
  }
  resultCard.innerHTML = `<div class="status">${text}</div>${detail ? `<div class="detail">${escapeHtml(detail)}</div>` : ""}${meta ? `<div class="meta">${meta}</div>` : ""}`;
}

// Load recent submissions
async function loadRecentSubmissions() {
  try {
    const items = await api("/submissions?limit=10");
    submissionsList.innerHTML = items.map(s => `
      <div class="submission-item">
        <div>
          <div class="title">Bài ${s.problem_id}</div>
          <div class="meta">${s.language} · ${new Date(s.created_at * 1000).toLocaleString()}</div>
        </div>
        <span class="badge ${s.status}">${s.status}</span>
      </div>
    `).join("");
  } catch (_) {}
}

// Escape HTML
function escapeHtml(s) {
  return String(s || "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
}

// Bootstrap: retry health check mỗi 3 giây cho khi ok
(async function init() {
  while (!serverReady) {
    await checkHealth();
    if (!serverReady) await new Promise(r => setTimeout(r, 3000));
  }
})();

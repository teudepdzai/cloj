#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh HTML de thi HSG TP Ha Noi (4 bai, file I/O) tu DB dump JSON."""
import html
import json
import os
import re
import subprocess

WORK_DIR = "/home/judge/onlinejudge/docs/de-thi/_work"
OUT_HTML = os.path.join(WORK_DIR, "de_thi.html")
DATA_JSON = os.path.join(WORK_DIR, "problems.json")
JUDGE_DATA = "/home/judge/onlinejudge/judge/data"


def php_unserialize(value):
    if not value:
        return []
    code = "echo json_encode(unserialize(stream_get_contents(STDIN)), JSON_UNESCAPED_UNICODE);"
    out = subprocess.check_output(["php", "-r", code], input=value.encode("utf-8"))
    return json.loads(out.decode("utf-8"))


def read_file_io(pid):
    conf = os.path.join(JUDGE_DATA, str(pid), "fileio.conf")
    result = {}
    with open(conf, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if "=" in line:
                k, v = line.split("=", 1)
                result[k.strip()] = v.strip()
    return result["input"], result["output"]


def render_math(text):
    text = re.sub(r"\^(\d+)", r"<sup>\1</sup>", text)
    text = re.sub(r"_([A-Za-z0-9])", r"<sub>\1</sub>", text)
    return text


def inline_md(text):
    parts = re.split(r"(`[^`]*`)", text)
    out = []
    for part in parts:
        if part.startswith("`") and part.endswith("`") and len(part) >= 2:
            raw = part[1:-1]
            code = render_math(html.escape(raw))
            if re.fullmatch(r"[A-Z0-9_]+\.(INP|OUT)", raw):
                out.append(f'<span class="file-inline">{code}</span>')
            elif re.fullmatch(r"[A-Za-z](_[A-Za-z0-9])?", raw) or re.fullmatch(
                r"[A-Za-z](_[A-Za-z0-9])?\s*[-+]\s*\d+", raw
            ):
                out.append(f'<span class="var">{code}</span>')
            elif re.fullmatch(r"\d+", raw):
                out.append(f'<span class="num">{code}</span>')
            else:
                out.append(f'<span class="math">{code}</span>')
        else:
            esc = html.escape(part)
            esc = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", esc)
            out.append(esc)
    result = "".join(out)
    # Giữ giới từ ngắn không bị ngắt dòng trước ký hiệu toán
    result = re.sub(
        r"\b(cho|của|từ|đến|với|là|tại|trong)\s+(<span class=\"(?:var|num|math)\")",
        r"\1&nbsp;\2",
        result,
    )
    return result


def md_to_html(text):
    if not text:
        return ""
    text = text.replace("\r\n", "\n").strip()
    chunks = re.split(r"\n\s*\n", text)
    blocks = []
    for chunk in chunks:
        lines = [ln.strip() for ln in chunk.split("\n") if ln.strip()]
        if not lines:
            continue
        if all(ln.startswith("- ") for ln in lines):
            items = "".join(f"<li>{inline_md(ln[2:].strip())}</li>" for ln in lines)
            blocks.append(f'<ul class="statement-list">{items}</ul>')
        else:
            blocks.append(f"<p>{inline_md(' '.join(lines))}</p>")
    return "\n".join(blocks)


def plain_md_to_html(text):
    if not text:
        return ""
    text = " ".join(ln.strip() for ln in text.replace("\r\n", "\n").strip().split("\n"))
    return inline_md(text)


CSS = r"""
:root {
  --navy: #12263a;
  --navy-2: #203b54;
  --gold: #b5862b;
  --gold-soft: #d9c08a;
  --cream: #fbf8f1;
  --slate: #556677;
  --rule: #d4dde5;
  --rule-soft: #e6ecf1;
  --code-bg: #f2f5f8;
  --ink: #1b2733;
}
* { box-sizing: border-box; }
html, body {
  margin: 0;
  padding: 0;
  background: #e9edf1;
  color: var(--ink);
  font-family: "Times New Roman", Times, serif;
  font-size: 11.9pt;
  line-height: 1.55;
  -webkit-font-smoothing: antialiased;
}
.page {
  position: relative;
  width: 210mm;
  height: 297mm;
  margin: 0 auto;
  padding: 12mm 16mm 19mm 16mm;
  background: #ffffff;
  overflow: hidden;
  page-break-after: always;
  break-after: page;
}
.page:last-child {
  page-break-after: auto;
  break-after: auto;
}
/* ---------- header trang 1 ---------- */
.official-top {
  display: grid;
  grid-template-columns: 1fr auto 1fr;
  align-items: start;
}
.agency {
  grid-column: 1 / 3;
  justify-self: start;
  text-align: center;
  min-width: 77mm;
}
.agency-name {
  font-family: "Arial", "Helvetica", sans-serif;
  font-size: 10.2pt;
  font-weight: 700;
  letter-spacing: 0.35px;
  color: var(--navy);
  padding-bottom: 3px;
  border-bottom: 1.5px solid var(--navy);
  white-space: nowrap;
}
.official-badge {
  justify-self: end;
  border: 1.4px solid var(--navy);
  color: var(--navy);
  font-family: "Arial", "Helvetica", sans-serif;
  font-size: 9.6pt;
  font-weight: 700;
  letter-spacing: 0.5px;
  padding: 4px 13px 3px 13px;
  background: #ffffff;
  white-space: nowrap;
}
.exam-title {
  text-align: center;
  margin-top: 4.2mm;
}
.exam-title .kthi {
  font-size: 14.4pt;
  font-weight: 700;
  letter-spacing: 0.25px;
  color: var(--navy);
  line-height: 1.32;
}
.exam-title .mon {
  font-size: 15.6pt;
  font-weight: 700;
  color: var(--navy);
  margin-top: 1px;
  line-height: 1.3;
}
.exam-title .meta {
  font-size: 10.4pt;
  font-style: italic;
  color: #273747;
  margin-top: 2px;
  line-height: 1.35;
}
.double-rule {
  margin: 3.3mm 0 0 0;
  height: 4px;
  border-top: 2.2px solid var(--navy);
  border-bottom: 0.8px solid var(--gold);
}
.candidate-line {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  gap: 10mm;
  margin-top: 3.5mm;
  font-size: 10.6pt;
  color: var(--ink);
}
.candidate-line .dots {
  display: inline-block;
  border-bottom: 1px dotted #5e6d7b;
  height: 11px;
  vertical-align: -2px;
  margin-left: 4px;
}
/* ---------- bảng tóm tắt ---------- */
.summary-wrap {
  margin-top: 4mm;
}
.summary-title {
  display: flex;
  align-items: center;
  gap: 6px;
  font-family: "Arial", "Helvetica", sans-serif;
  font-size: 8.8pt;
  font-weight: 700;
  letter-spacing: 0.85px;
  text-transform: uppercase;
  color: var(--navy);
  margin-bottom: 2.4mm;
}
.summary-title::before {
  content: "";
  width: 14px;
  height: 3px;
  background: var(--gold);
  border-radius: 1px;
}
.summary-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 9.8pt;
  border: 0.7px solid var(--rule);
}
.summary-table th {
  background: var(--navy);
  color: #ffffff;
  font-family: "Arial", "Helvetica", sans-serif;
  font-size: 7.6pt;
  font-weight: 700;
  letter-spacing: 0.18px;
  text-transform: uppercase;
  padding: 4px 6px 3.5px 6px;
  text-align: left;
  border-right: 0.6px solid rgba(255,255,255,0.22);
  white-space: nowrap;
}
.summary-table th:last-child { border-right: none; }
.summary-table td {
  padding: 3.2px 6px 3px 6px;
  border-top: 0.6px solid var(--rule);
  border-right: 0.5px solid var(--rule-soft);
  vertical-align: middle;
}
.summary-table td:last-child { border-right: none; }
.summary-table tbody tr:nth-child(even) { background: #f7f9fb; }
.summary-table td.num { text-align: center; font-weight: 700; color: var(--navy); width: 10mm; }
.summary-table td.title { font-weight: 700; color: var(--navy); }
.summary-table td.file-cell { font-family: "Consolas", "Courier New", monospace; font-size: 9.2pt; color: var(--navy-2); font-weight: 600; }
.summary-table td.limit { color: #3f4f5e; font-size: 9.2pt; white-space: nowrap; }
.summary-note {
  margin-top: 1.8mm;
  font-size: 9.6pt;
  font-style: italic;
  color: var(--slate);
  line-height: 1.38;
}
/* ---------- running head trang 2-4 ---------- */
.running-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-bottom: 2.2mm;
  border-bottom: 1px solid var(--rule);
  margin-bottom: 4.8mm;
  font-family: "Arial", "Helvetica", sans-serif;
  font-size: 7.8pt;
  font-weight: 700;
  letter-spacing: 0.55px;
  text-transform: uppercase;
  color: var(--slate);
}
.running-head .rh-right { color: var(--gold); }
/* ---------- bài thi ---------- */
.problem {
  margin-top: 4.6mm;
}
.page-1 .problem {
  margin-top: 5.2mm;
}
.problem-head {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  border-top: 2.2px solid var(--navy);
  border-bottom: 0.7px solid var(--rule);
  padding: 1.9mm 0 1.7mm 0;
  margin-bottom: 2.7mm;
}
.problem-kicker {
  font-family: "Arial", "Helvetica", sans-serif;
  font-size: 8.6pt;
  font-weight: 700;
  letter-spacing: 1.25px;
  color: var(--gold);
  text-transform: uppercase;
  line-height: 1.2;
}
.problem-title {
  margin: 1px 0 0 0;
  font-size: 17pt;
  line-height: 1.22;
  color: var(--navy);
  font-weight: 700;
}
.problem-badge {
  font-family: "Arial", "Helvetica", sans-serif;
  font-size: 8.1pt;
  font-weight: 700;
  letter-spacing: 0.3px;
  color: #6c4f12;
  background: #fbf6e9;
  border: 0.7px solid var(--gold-soft);
  border-radius: 11px;
  padding: 2.2px 9px 1.8px 9px;
  white-space: nowrap;
  margin-bottom: 2px;
}
.meta-strip {
  display: grid;
  grid-template-columns: 1.15fr 1.15fr 1fr 1fr;
  gap: 0;
  background: #f5f8fb;
  border: 0.65px solid var(--rule);
  border-left: 3.2px solid var(--gold);
  border-radius: 1.5px;
  padding: 2.1mm 0;
  margin-bottom: 3.2mm;
}
.meta-item {
  padding: 0 3.2mm;
  border-right: 0.6px solid var(--rule);
  line-height: 1.25;
}
.meta-item:last-child { border-right: none; }
.meta-label {
  display: block;
  font-family: "Arial", "Helvetica", sans-serif;
  font-size: 7.2pt;
  font-weight: 700;
  letter-spacing: 0.45px;
  text-transform: uppercase;
  color: var(--slate);
  margin-bottom: 1px;
}
.meta-value {
  display: block;
  font-size: 10.9pt;
  font-weight: 700;
  color: var(--navy);
  line-height: 1.25;
}
.meta-value.mono {
  font-family: "Consolas", "Courier New", monospace;
  font-size: 10.4pt;
  letter-spacing: 0.15px;
}
.statement > p {
  margin: 0 0 2.5mm 0;
  text-align: justify;
  text-justify: inter-word;
  text-wrap: pretty;
}
.statement > p:last-child { margin-bottom: 0; }
.section {
  margin-top: 3.7mm;
}
.section-title {
  display: flex;
  align-items: center;
  gap: 5px;
  font-family: "Arial", "Helvetica", sans-serif;
  font-size: 8.4pt;
  font-weight: 700;
  letter-spacing: 0.75px;
  text-transform: uppercase;
  color: var(--navy);
  margin-bottom: 1.5mm;
}
.section-title::before {
  content: "";
  width: 10px;
  height: 2.5px;
  background: var(--gold);
  border-radius: 1px;
  flex: 0 0 auto;
}
.section-content > p {
  margin: 0 0 1.7mm 0;
  text-align: justify;
  text-justify: inter-word;
  text-wrap: pretty;
}
.section-content > p:last-child { margin-bottom: 0; }
.statement-list {
  margin: 0 0 1.7mm 0;
  padding-left: 5.2mm;
}
.statement-list:last-child { margin-bottom: 0; }
.statement-list li {
  margin: 0 0 1.2mm 0;
  padding-left: 1mm;
  text-align: justify;
  text-wrap: pretty;
}
.statement-list li:last-child { margin-bottom: 0; }
.statement-list li::marker { color: var(--gold); }
code {
  font-family: "Consolas", "Courier New", monospace;
  font-size: 9.9pt;
  background: var(--code-bg);
  border: 0.5px solid #dbe4eb;
  border-radius: 2px;
  padding: 0.2px 3.5px 0.4px 3.5px;
  color: var(--navy-2);
}
code sup, code sub { font-size: 70%; line-height: 0; }
.var {
  font-family: "Times New Roman", Times, serif;
  font-style: italic;
  color: var(--navy);
  padding: 0 1px;
}
.num {
  font-family: "Times New Roman", Times, serif;
  font-weight: 600;
  color: var(--navy);
  padding: 0 1px;
}
.math {
  font-family: "Times New Roman", Times, serif;
  color: var(--navy);
  padding: 0 1.5px;
  white-space: nowrap;
}
.math sup, .var sup, .num sup { font-size: 68%; line-height: 0; }
.math sub, .var sub, .num sub { font-size: 68%; line-height: 0; }
.file-inline {
  font-family: "Consolas", "Courier New", monospace;
  font-size: 10.1pt;
  font-weight: 700;
  color: var(--navy);
  background: #eef3f8;
  border: 0.6px solid #cbd9e5;
  border-radius: 2.5px;
  padding: 0.3px 4px 0.5px 4px;
  white-space: nowrap;
}
strong { color: var(--navy); }
sup, sub { font-size: 68%; line-height: 0; }
/* ---------- ví dụ ---------- */
.examples-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 3.2mm;
}
.example {
  border: 0.7px solid var(--rule);
  border-radius: 2px;
  overflow: hidden;
  background: #ffffff;
}
.ex-title {
  font-family: "Arial", "Helvetica", sans-serif;
  font-size: 8.1pt;
  font-weight: 700;
  letter-spacing: 0.55px;
  text-transform: uppercase;
  color: var(--navy);
  background: #eef3f7;
  border-bottom: 0.65px solid var(--rule);
  padding: 3.2px 7px 2.8px 7px;
}
.ex-body {
  display: grid;
  grid-template-columns: 1fr 1fr;
}
.io {
  min-width: 0;
}
.io + .io {
  border-left: 0.65px solid var(--rule-soft);
}
.io-name {
  font-family: "Consolas", "Courier New", monospace;
  font-size: 8.1pt;
  font-weight: 700;
  color: #49627a;
  padding: 2.3px 7px 0 7px;
  letter-spacing: 0.15px;
}
.io pre {
  margin: 0;
  padding: 0.5px 7px 5.5px 7px;
  font-family: "Consolas", "Courier New", monospace;
  font-size: 9.8pt;
  line-height: 1.42;
  color: #172430;
  white-space: pre-wrap;
  word-break: break-word;
}
/* ---------- kết thúc ---------- */
.end-block {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 4mm;
  margin-top: 9mm;
}
.end-block .line {
  width: 38mm;
  height: 0.8px;
  background: linear-gradient(90deg, transparent, var(--gold));
}
.end-block .line.right {
  background: linear-gradient(90deg, var(--gold), transparent);
}
.end-word {
  font-family: "Arial", "Helvetica", sans-serif;
  font-size: 10.5pt;
  font-weight: 700;
  letter-spacing: 1.6px;
  color: var(--navy);
}
.end-note {
  text-align: center;
  margin-top: 2mm;
  font-size: 10.4pt;
  font-style: italic;
  color: var(--slate);
}
/* ---------- footer ---------- */
.page-footer {
  position: absolute;
  left: 16mm;
  right: 16mm;
  bottom: 6.5mm;
  padding-top: 2.1mm;
  border-top: 0.6px solid var(--rule);
  display: grid;
  grid-template-columns: 1fr auto 1fr;
  align-items: center;
  font-family: "Arial", "Helvetica", sans-serif;
  font-size: 7.5pt;
  letter-spacing: 0.25px;
  color: #6a7a89;
}
.page-footer .pf-left { justify-self: start; }
.page-footer .pf-center { justify-self: center; color: var(--navy); font-weight: 700; }
.page-footer .pf-right { justify-self: end; }
/* ---------- in ấn ---------- */
@page {
  size: A4;
  margin: 0;
}
@media print {
  html, body { background: #ffffff; }
  .page { margin: 0; }
}
"""


def build():
    with open(DATA_JSON, encoding="utf-8") as f:
        data = json.load(f)
    problems = data["problems"]
    if len(problems) != 4:
        raise SystemExit(f"Expected 4 problems, got {len(problems)}")

    items = []
    for idx, p in enumerate(problems, start=1):
        fin, fout = read_file_io(p["id"])
        s_in = php_unserialize(p["sample_input"])
        s_out = php_unserialize(p["sample_output"])
        samples = list(zip(s_in, s_out))
        if len(samples) != 2:
            raise SystemExit(f"Problem {p['id']} expected 2 samples, got {len(samples)}")
        examples_html = []
        for si, (sin, sout) in enumerate(samples, start=1):
            sin_disp = html.escape(sin.rstrip("\r\n"))
            sout_disp = html.escape(sout.rstrip("\r\n"))
            examples_html.append(f"""
            <div class="example">
              <div class="ex-title">Ví dụ {si}</div>
              <div class="ex-body">
                <div class="io">
                  <div class="io-name">{html.escape(fin)}</div>
                  <pre>{sin_disp}</pre>
                </div>
                <div class="io">
                  <div class="io-name">{html.escape(fout)}</div>
                  <pre>{sout_disp}</pre>
                </div>
              </div>
            </div>""")
        items.append(dict(
            idx=idx, p=p, fin=fin, fout=fout,
            desc_html=md_to_html(p["description"]),
            input_html=md_to_html(p["input"]),
            output_html=md_to_html(p["output"]),
            examples_html="".join(examples_html),
        ))

    summary_rows = []
    for it in items:
        p = it["p"]
        summary_rows.append(f"""
                  <tr>
                    <td class="num">{it['idx']}</td>
                    <td class="title">{html.escape(p['title'])}</td>
                    <td class="file-cell">{html.escape(it['fin'])}</td>
                    <td class="file-cell">{html.escape(it['fout'])}</td>
                    <td class="limit">{p['time_limit']},0 giây • {p['memory_limit']} MB</td>
                  </tr>""")
    summary_html = "".join(summary_rows)

    cards = []
    for it in items:
        idx = it["idx"]
        p = it["p"]
        fin, fout = it["fin"], it["fout"]
        page_class = "page page-1" if idx == 1 else "page"

        if idx == 1:
            header_html = f"""
            <div class="official-top">
              <div class="agency">
                <div class="agency-name">SỞ GIÁO DỤC VÀ ĐÀO TẠO HÀ NỘI</div>
              </div>
              <div class="official-badge">ĐỀ CHÍNH THỨC</div>
            </div>
            <div class="exam-title">
              <div class="kthi">KỲ THI CHỌN HỌC SINH GIỎI THÀNH PHỐ LỚP 9</div>
              <div class="mon">Môn thi: TIN HỌC</div>
              <div class="meta">Thời gian làm bài: 150 phút, không kể thời gian giao đề</div>
              <div class="meta">Đề thi gồm 04 bài, in trong 04 trang</div>
            </div>
            <div class="double-rule"></div>
            <div class="candidate-line">
              <span>Họ và tên thí sinh: <span class="dots" style="width:76mm"></span></span>
              <span>Số báo danh: <span class="dots" style="width:37mm"></span></span>
            </div>
            <div class="summary-wrap">
              <div class="summary-title">Bảng tóm tắt các bài thi</div>
              <table class="summary-table">
                <thead>
                  <tr>
                    <th style="width:10mm;text-align:center">Bài</th>
                    <th>Tên bài</th>
                    <th style="width:32mm">Tệp dữ liệu vào</th>
                    <th style="width:32mm">Tệp kết quả ra</th>
                    <th style="width:33mm">Giới hạn</th>
                  </tr>
                </thead>
                <tbody>{summary_html}
                </tbody>
              </table>
              <div class="summary-note">Thí sinh đọc dữ liệu từ tệp <b>.INP</b> và ghi kết quả ra tệp <b>.OUT</b> tương ứng; mỗi bài gồm 50 test được chia thành các subtask, chấm điểm tự động trên hệ thống CLOJ.</div>
            </div>"""
        else:
            header_html = """
            <div class="running-head">
              <span>Kỳ thi chọn HSG Thành phố Hà Nội • Môn Tin học</span>
              <span class="rh-right">Đề chính thức</span>
            </div>"""

        end_html = """
            <div class="end-block">
              <span class="line"></span>
              <span class="end-word">HẾT</span>
              <span class="line right"></span>
            </div>
            <div class="end-note">Thí sinh không được sử dụng tài liệu; cán bộ coi thi không giải thích gì thêm.</div>""" if idx == 4 else ""

        card = f"""
        <section class="{page_class}">
          {header_html}
          <div class="problem">
            <div class="problem-head">
              <div>
                <div class="problem-kicker">Bài {idx}</div>
                <h2 class="problem-title">{html.escape(p['title'])}</h2>
              </div>
              <div class="problem-badge">50 test</div>
            </div>
            <div class="meta-strip">
              <div class="meta-item"><span class="meta-label">Tệp dữ liệu vào</span><span class="meta-value mono">{html.escape(fin)}</span></div>
              <div class="meta-item"><span class="meta-label">Tệp kết quả ra</span><span class="meta-value mono">{html.escape(fout)}</span></div>
              <div class="meta-item"><span class="meta-label">Thời gian</span><span class="meta-value">{p['time_limit']},0 giây</span></div>
              <div class="meta-item"><span class="meta-label">Bộ nhớ</span><span class="meta-value">{p['memory_limit']} MB</span></div>
            </div>
            <div class="statement">
              {it['desc_html']}
            </div>
            <div class="section">
              <div class="section-title">Dữ liệu vào</div>
              <div class="section-content">{it['input_html']}</div>
            </div>
            <div class="section">
              <div class="section-title">Dữ liệu ra</div>
              <div class="section-content">{it['output_html']}</div>
            </div>
            <div class="section">
              <div class="section-title">Ví dụ</div>
              <div class="examples-grid">{it['examples_html']}</div>
            </div>
            {end_html}
          </div>
          <div class="page-footer">
            <span class="pf-left">CLOJ • Bí kíp luyện rồng – Kiểm tra lần 1</span>
            <span class="pf-center">Trang {idx} / 4</span>
            <span class="pf-right">Môn thi: Tin học</span>
          </div>
        </section>"""
        cards.append(card)

    html_doc = f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<title>Đề thi HSG TP Hà Nội – Môn Tin học – Kiểm tra lần 1</title>
<style>{CSS}</style>
</head>
<body>
{''.join(cards)}
</body>
</html>
"""
    with open(OUT_HTML, "w", encoding="utf-8") as f:
        f.write(html_doc)
    print("Wrote", OUT_HTML, len(html_doc), "bytes")


if __name__ == "__main__":
    build()

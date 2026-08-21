#!/usr/bin/env node
import fs from "node:fs/promises";
import path from "node:path";

const args = process.argv.slice(2);
const imageDir = args[0];
const outputHtml = args[1] || (imageDir ? path.join(imageDir, "index.html") : null);
const qaFlag = args.indexOf("--qa-report");
const qaReportPath = qaFlag >= 0 ? args[qaFlag + 1] : null;

if (!imageDir || !outputHtml || (qaFlag >= 0 && !qaReportPath)) {
  console.error("Usage: node build-image-gallery.mjs <image-dir> [output-html] [--qa-report <report.json>]");
  process.exit(1);
}

const absImageDir = path.resolve(imageDir);
const absOutputHtml = path.resolve(outputHtml);
const files = (await fs.readdir(absImageDir))
  .filter((file) => /\.(png|jpe?g|webp)$/i.test(file))
  .sort((a, b) => a.localeCompare(b, "en", { numeric: true }));

if (!files.length) {
  console.error(`No images found in ${absImageDir}`);
  process.exit(1);
}

function esc(value) {
  return String(value)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

let qaReport = null;
if (qaReportPath) {
  try {
    qaReport = JSON.parse(await fs.readFile(path.resolve(qaReportPath), "utf8"));
  } catch (error) {
    console.error(`Cannot read QA report ${qaReportPath}: ${error.message}`);
    process.exit(1);
  }
}

const qaFiles = Array.isArray(qaReport?.files) ? qaReport.files : [];
const qaByFile = new Map(qaFiles.map((item) => [String(item.file || path.basename(item.output || "")).toLowerCase(), item]));

function qaLabel(item) {
  if (!item) return "기술 미검사 · 시각 확인 필요";
  const technical = item.technical_status === "pass" ? "기술 통과" : "기술 실패";
  const visual = item.visual_status === "pass" ? "시각 통과" : item.visual_status === "fail" ? "시각 실패" : "시각 확인 필요";
  return `${technical} · ${visual}`;
}

function qaClass(item) {
  if (!item || item.technical_status !== "pass" || item.visual_status === "fail") return "fail";
  if (item.visual_status !== "pass") return "pending";
  return "pass";
}

const imageItems = files.map((file, index) => {
  const label = `cut-${String(index + 1).padStart(2, "0")}`;
  const rel = path.relative(path.dirname(absOutputHtml), path.join(absImageDir, file));
  const src = rel.startsWith(".") ? rel : `./${rel}`;
  const qa = qaByFile.get(file.toLowerCase()) || null;
  return { label, file, src, qa };
});

const html = `<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>상세페이지 이미지 리뷰</title>
  <style>
    :root { color-scheme:light; --ink:#171717; --muted:#6b7280; --line:#e5e7eb; --bg:#f8fafc; --pass:#047857; --pending:#a16207; --fail:#b91c1c; }
    body { margin:0; font-family:-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Pretendard",sans-serif; background:var(--bg); color:var(--ink); }
    header { position:sticky; top:0; z-index:2; background:rgba(255,255,255,.95); border-bottom:1px solid var(--line); padding:16px 20px; backdrop-filter:blur(12px); }
    h1 { margin:0 0 8px; font-size:20px; }
    .actions { display:flex; gap:8px; align-items:center; flex-wrap:wrap; }
    button, a.download { border:1px solid #111827; background:#111827; color:#fff; border-radius:8px; padding:9px 12px; font-size:14px; text-decoration:none; cursor:pointer; }
    a.download { background:#fff; color:#111827; }
    main { max-width:980px; margin:0 auto; padding:24px 14px 72px; }
    article { background:#fff; border:1px solid var(--line); border-radius:10px; margin:0 0 22px; overflow:hidden; box-shadow:0 10px 26px rgba(15,23,42,.05); }
    .meta { display:flex; justify-content:space-between; gap:12px; align-items:flex-start; padding:14px 16px; border-bottom:1px solid var(--line); }
    h2 { margin:0; font-size:16px; }
    .qa { font-size:13px; font-weight:700; text-align:right; }
    .qa.pass { color:var(--pass); } .qa.pending { color:var(--pending); } .qa.fail { color:var(--fail); }
    .facts { color:var(--muted); font-size:12px; margin-top:4px; }
    .issues { margin:8px 0 0; padding-left:18px; color:var(--fail); font-size:12px; }
    img { display:block; width:100%; height:auto; background:#fff; }
    .links { padding:12px 16px; border-top:1px solid var(--line); }
    .muted { color:var(--muted); font-size:13px; }
  </style>
</head>
<body>
  <header>
    <h1>상세페이지 이미지 리뷰</h1>
    <div class="actions">
      <button type="button" id="downloadAll">전체 다운로드</button>
      <span class="muted">총 ${imageItems.length}개 컷 · 자동 기술 QA는 시각 승인을 대체하지 않습니다.</span>
    </div>
  </header>
  <main>
    ${imageItems.map((item) => {
      const details = item.qa ? [
        item.qa.width && item.qa.height ? `${item.qa.width}×${item.qa.height}` : null,
        Number.isFinite(item.qa.bytes) ? `${Number(item.qa.bytes).toLocaleString("ko-KR")} bytes` : null,
        item.qa.progressive === true ? "progressive" : null,
      ].filter(Boolean).join(" · ") : "QA report 없음";
      const issues = [...(item.qa?.errors || []), ...(item.qa?.warnings || [])];
      return `
      <article>
        <div class="meta">
          <div><h2>${esc(item.label)} · ${esc(item.file)}</h2><div class="facts">${esc(details)}</div></div>
          <div class="qa ${qaClass(item.qa)}">${esc(qaLabel(item.qa))}</div>
        </div>
        ${issues.length ? `<ul class="issues">${issues.map((issue) => `<li>${esc(issue)}</li>`).join("")}</ul>` : ""}
        <img src="${esc(item.src)}" alt="${esc(item.label)}" />
        <div class="links"><a class="download" href="${esc(item.src)}" download="${esc(item.file)}">이 컷 다운로드</a></div>
      </article>`;
    }).join("")}
  </main>
  <script>
    const links = [...document.querySelectorAll("a.download")];
    document.getElementById("downloadAll").addEventListener("click", () => {
      links.forEach((link, index) => setTimeout(() => link.click(), index * 160));
    });
  </script>
</body>
</html>
`;

await fs.mkdir(path.dirname(absOutputHtml), { recursive: true });
await fs.writeFile(absOutputHtml, html, "utf8");
console.log(absOutputHtml);

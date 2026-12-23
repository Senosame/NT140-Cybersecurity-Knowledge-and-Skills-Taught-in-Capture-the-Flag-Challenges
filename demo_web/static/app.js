/* NT140 Demo Web Frontend — v11 finalized (4 focused tabs) */

const state = {
  meta: null,
  analytics: null,
  analyticsVer: "v11",
  analyticsGroup: "overall",
  corpusPage: 1,
  v11Final: null,
  g2: null,
  g2MismatchOnly: false,
  g3: null,
  kaColors: {},
};

const TAB_TITLES = {
  classifier: [
    "Phân loại Write-up Trực tiếp (v4 vs v11)",
    "Chạy trực tiếp engine Python classify_all_v4 (62 luật) và bản chốt classify_all_v11 (122 luật) qua POST /api/classify",
  ],
  analytics: [
    "Thống kê thăm dò G1 & Đối chiếu mô tả bài báo (v11)",
    "Phân bố KA/KU theo năm (2021–2026*), so sánh v4 → v11 trên 7.744 bài và đối chiếu tách biệt với Švábenský et al. (2020)",
  ],
  corpus: [
    "Tra cứu Corpus v1 (7.744 write-up ưu tiên)",
    "Lọc theo năm, thể thức, 8 KA, trạng thái phân loại, cờ OSINT và các bài thay đổi nhãn giữa v4 → v11",
  ],
  validation: [
    "Đánh giá bản chốt v11 (100 ID cuối), G2 & G3",
    "Tách bạch kết quả đối chiếu 1 lần trên 100 ID cuối đã khóa với hai tập phát triển in-sample G2 và G3",
  ],
};

function esc(str) {
  return String(str ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function fmtNum(n) {
  return Number(n || 0).toLocaleString("vi-VN");
}

function kaColor(kaName) {
  return (state.kaColors[kaName] && state.kaColors[kaName].color) || "#2563eb";
}

function renderKuBadges(kus, kuToKaMap = {}, extraClass = "") {
  if (!kus || !kus.length) {
    return '<span class="tag tag-slate">Chưa gán KU</span>';
  }
  return kus
    .map((ku) => {
      const ka = kuToKaMap[ku];
      const style = extraClass ? "" : `style="border-left-color:${kaColor(ka)}"`;
      return `<span class="ku-badge ${extraClass}" ${style}>${esc(ku)}</span>`;
    })
    .join("");
}

async function fetchJson(url, options) {
  const res = await fetch(url, options);
  const data = await res.json();
  if (!res.ok) throw new Error(data.error || `HTTP ${res.status}`);
  return data;
}

/* ==================== Navigation ==================== */
function switchTab(tabId, subTab = null) {
  document.querySelectorAll(".nav-item").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.tab === tabId);
  });
  document.querySelectorAll(".tab-panel").forEach((panel) => {
    panel.classList.toggle("active", panel.id === `tab-${tabId}`);
  });
  const [title, sub] = TAB_TITLES[tabId] || ["NT140 Demo", ""];
  document.getElementById("pageTitle").textContent = title;
  document.getElementById("pageSubtitle").textContent = sub;

  if (tabId === "analytics" && !state.analytics) loadAnalytics();
  if (tabId === "corpus") loadCorpus();
  if (tabId === "validation") {
    if (!state.v11Final) loadV11Final();
    if (!state.g2) loadG2();
    if (!state.g3) loadG3();
    if (subTab) switchSubTab(subTab);
  }
}

function switchSubTab(subId) {
  document.querySelectorAll(".subtab-btn").forEach((b) => {
    b.classList.toggle("active", b.dataset.subtab === subId);
  });
  document.querySelectorAll(".subtab-panel").forEach((p) => {
    p.classList.toggle("active", p.id === `subtab-${subId}`);
  });
}

/* ==================== Initial Metadata & Tab 1: Live Classifier ==================== */
async function loadMeta() {
  const data = await fetchJson("/api/meta");
  state.meta = data;
  state.kaColors = data.ka_meta || {};

  // Disclaimers
  document.getElementById("disclaimerList").innerHTML = data.disclaimers
    .map((d) => `<li>${esc(d)}</li>`)
    .join("");

  // Corpus KA dropdown & changed label
  const kaSelect = document.getElementById("corpusKa");
  kaSelect.innerHTML =
    '<option value="">Tất cả 8 KA</option>' +
    data.ka_order.map((ka) => `<option value="${esc(ka)}">${esc(ka)}</option>`).join("");
  document.getElementById("corpusChangedLabel").textContent =
    `Chỉ ${fmtNum(data.corpus_summary.v11_changed_count)} bài đổi nhãn v4→v11`;

  // Render live demo sample chips and pre-run sample 1 so screen is immediately rich
  renderSampleChips(data.demo_samples);
}

function renderSampleChips(samples) {
  const container = document.getElementById("sampleChips");
  container.innerHTML = samples
    .map(
      (s, idx) => `
      <button class="sample-chip" data-sample-idx="${idx}">
        <div class="sample-chip-cat">${esc(s.category)}</div>
        <div class="sample-chip-title">${esc(s.title)}</div>
      </button>
    `
    )
    .join("");

  container.querySelectorAll(".sample-chip").forEach((btn) => {
    btn.addEventListener("click", () => {
      const s = samples[Number(btn.dataset.sampleIdx)];
      container.querySelectorAll(".sample-chip").forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      const ta = document.getElementById("classifyInput");
      clearLoadedFileBadge();
      ta.value = s.text;
      updateCharInfo();
      runLiveClassification();
    });
  });
}

function updateCharInfo() {
  const len = document.getElementById("classifyInput").value.length;
  document.getElementById("inputCharInfo").textContent = `${fmtNum(len)} ký tự · Sẵn sàng gọi POST /api/classify`;
}

function fmtBytes(bytes) {
  if (bytes < 1024) return `${bytes} B`;
  if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
  return `${(bytes / (1024 * 1024)).toFixed(2)} MB`;
}

function clearLoadedFileBadge() {
  document.getElementById("loadedFileBar").classList.add("hidden");
  document.getElementById("loadedFileInfo").textContent = "";
  document.getElementById("fileInput").value = "";
  document.getElementById("hideFileTextToggle").checked = false;
  document.getElementById("classifyInput").classList.remove("hidden");
}

async function handleFileUpload(file) {
  if (!file) return;
  const btn = document.getElementById("runClassifyBtn");
  btn.disabled = true;
  btn.textContent = "Đang đọc & phân loại tệp...";
  document.querySelectorAll(".sample-chip").forEach((b) => b.classList.remove("active"));

  const formData = new FormData();
  formData.append("file", file);

  try {
    const res = await fetchJson("/api/classify-file", {
      method: "POST",
      body: formData,
    });
    const ta = document.getElementById("classifyInput");
    ta.value = res.text || "";
    updateCharInfo();

    const meta = res.file || { name: file.name, size_bytes: file.size };
    document.getElementById("loadedFileInfo").innerHTML =
      `📄 <strong>${esc(meta.name)}</strong> · ${fmtBytes(meta.size_bytes)} · ${esc(meta.encoding || "utf-8")}` +
      (meta.truncated ? ' <span class="tag tag-amber">Đã cắt tại 200.000 ký tự</span>' : "");
    document.getElementById("loadedFileBar").classList.remove("hidden");
    renderClassifyResult(res);
  } catch (err) {
    alert("Lỗi nạp tệp: " + err.message);
  } finally {
    btn.disabled = false;
    btn.textContent = "▶ Chạy phân loại v4 & v11";
  }
}

async function runLiveClassification() {
  const text = document.getElementById("classifyInput").value;
  if (!text.trim()) return;
  const btn = document.getElementById("runClassifyBtn");
  btn.disabled = true;
  btn.textContent = "Đang chạy v4 & v11...";
  try {
    const res = await fetchJson("/api/classify", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text }),
    });
    renderClassifyResult(res);
  } catch (err) {
    alert("Lỗi gọi API phân loại: " + err.message);
  } finally {
    btn.disabled = false;
    btn.textContent = "▶ Chạy phân loại v4 & v11";
  }
}

function renderClassifyResult(res) {
  const area = document.getElementById("classifyResultArea");
  area.classList.remove("hidden");

  const st = res.stats;
  document.getElementById("classifyStatsStrip").innerHTML = `
    <div class="stat-chip">Độ dài gốc: ${fmtNum(st.raw_characters)} ký tự</div>
    <div class="stat-chip">Sau làm sạch: ${fmtNum(st.clean_characters)} ký tự</div>
    <div class="stat-chip ${st.canary_detected ? "warn" : ""}">
      ${st.canary_detected ? `⚠ Đã phát hiện & loại ${st.canary_stripped_blocks} khối ctftimecanary trong bộ nhớ` : "✓ Không phát hiện ctftimecanary"}
    </div>
    ${st.html_shell_rejected ? '<div class="stat-chip warn">⚠ Phát hiện HTML shell — tự động từ chối gán nhãn</div>' : ""}
  `;

  const diff = res.diff;
  const diffBox = document.getElementById("classifyDiffBanner");
  if (diff.changed) {
    const parts = [];
    if (diff.added_in_v11.length) parts.push(`<strong>v11 thêm KU:</strong> ${diff.added_in_v11.map(esc).join(", ")}`);
    if (diff.removed_in_v11.length) parts.push(`<strong>v11 loại KU:</strong> ${diff.removed_in_v11.map(esc).join(", ")}`);
    if (diff.osint_changed) parts.push(`<strong>Cờ OSINT:</strong> ${res.v4.osint_signal ? "1" : "0"} → ${res.v11.osint_signal ? "1" : "0"}`);
    diffBox.innerHTML = `
      <div class="notice-banner success">
        <div class="notice-icon">Δ</div>
        <div>
          <strong>Phát hiện khác biệt giữa mốc v4 (${res.v4_rules_count} luật) và bản chốt v11 (${res.v11_rules_count} luật)!</strong>
          <div style="margin-top:4px">${parts.join(" &nbsp;·&nbsp; ")}</div>
        </div>
      </div>
    `;
  } else {
    diffBox.innerHTML = `
      <div class="notice-banner info">
        <div class="notice-icon">=</div>
        <div><strong>v4 và v11 cho cùng tập nhãn KU và cờ OSINT trên văn bản này.</strong></div>
      </div>
    `;
  }

  renderVersionCard("v4ResultCard", `Mốc v4 (${res.v4_rules_count} luật ngữ cảnh)`, res.v4_version, res.v4, "tag-slate");
  renderVersionCard("v11ResultCard", `Bản chốt v11 (${res.v11_rules_count} luật ngữ cảnh)`, res.v11_version, res.v11, "tag-blue");
}

function renderVersionCard(elId, title, verCode, data, tagClass) {
  const kaPills = data.ka.length
    ? data.ka
        .map(
          (ka) =>
            `<span class="tag" style="background:${kaColor(ka)}18;color:${kaColor(ka)};border:1px solid ${kaColor(ka)}44">${esc(ka)}</span>`
        )
        .join(" ")
    : '<span class="tag tag-slate">Không có KA (unclassified)</span>';

  const detailsHtml = data.details.length
    ? data.details
        .map(
          (d) => `
        <div class="signal-item">
          <div class="signal-item-head">
            <div>
              <strong>${esc(d.ku)}</strong>
              <span style="font-size:0.75rem;color:${kaColor(d.ka)};font-weight:600;margin-left:6px">${esc(d.ka)}</span>
            </div>
            <span class="tag tag-slate">${d.signals.length} tín hiệu</span>
          </div>
          <div class="signal-pills">
            ${d.terms.map((t) => `<span class="sig-pill term">term:${esc(t)}</span>`).join("")}
            ${d.rules.map((r) => `<span class="sig-pill rule">rule:${esc(r)}</span>`).join("")}
          </div>
        </div>`
        )
        .join("")
    : `<div class="card-foot-note">Không có từ khóa hoặc luật ngữ cảnh nào khớp. Bộ phân loại giữ trạng thái <code>unclassified</code> thay vì ép gán nhãn.</div>`;

  document.getElementById(elId).innerHTML = `
    <div class="card-header">
      <div>
        <h3>${esc(title)}</h3>
        <p class="card-desc"><code>${esc(verCode)}</code></p>
      </div>
      <span class="tag ${data.osint_signal ? "tag-rose" : tagClass}">
        ${data.osint_signal ? "OSINT Signal = 1" : "OSINT = 0"}
      </span>
    </div>
    <div style="margin-bottom:10px">
      <div style="font-size:0.74rem;font-weight:700;color:#64748b;margin-bottom:5px">KNOWLEDGE AREAS (ĐA NHÃN)</div>
      <div style="display:flex;flex-wrap:wrap;gap:6px">${kaPills}</div>
    </div>
    <div style="font-size:0.74rem;font-weight:700;color:#64748b;margin-top:14px">KNOWLEDGE UNITS & BẰNG CHỨNG KÍCH HOẠT</div>
    ${detailsHtml}
  `;
}

/* ==================== Tab 2: Analytics G1 ==================== */
async function loadAnalytics() {
  const data = await fetchJson(
    `/api/analytics?version=${encodeURIComponent(state.analyticsVer)}&group=${encodeURIComponent(state.analyticsGroup)}`
  );
  state.analytics = data;

  const sel = document.getElementById("analyticsGroupSelect");
  if (!sel.options.length) {
    sel.innerHTML = data.available_groups
      .map((g) => `<option value="${esc(g)}">${g === "overall" ? "Toàn bộ 2021–2026 (7.744)" : g === "2026" ? "Năm 2026* (chưa trọn kỳ)" : "Năm " + g}</option>`)
      .join("");
  }
  sel.value = data.group;

  document.getElementById("analyticsKaTag").textContent = `${data.version} · ${data.group}`;
  document.getElementById("yearlyChartTitle").textContent =
    `Biến động tỷ lệ gợi ý KA theo năm (2021–2026, ${data.version} thăm dò)`;
  document.getElementById("v4v11ChangedDesc").textContent =
    `Tổng cộng ${fmtNum(data.v11_changed_count)}/7.744 bài thay đổi tập KU hoặc cờ OSINT giữa v4 và v11`;

  // KA Bars
  const maxKa = Math.max(...data.ka.map((r) => r.prevalence_all_pct), 1);
  document.getElementById("kaBarChart").innerHTML = data.ka
    .map(
      (r) => `
      <div class="bar-row">
        <div class="bar-name" title="${esc(r.name)}">${esc(r.name)}</div>
        <div class="bar-track">
          <div class="bar-fill" style="width:${((r.prevalence_all_pct / maxKa) * 100).toFixed(1)}%;background:${kaColor(r.name)}"></div>
        </div>
        <div class="bar-num"><strong>${r.prevalence_all_pct.toFixed(2)}%</strong> (${fmtNum(r.articles_with_label)})</div>
      </div>`
    )
    .join("");

  // Top 15 KU Bars
  const top15 = data.ku.slice(0, 15);
  const maxKu = Math.max(...top15.map((r) => r.prevalence_all_pct), 1);
  document.getElementById("kuBarChart").innerHTML = top15
    .map(
      (r) => `
      <div class="bar-row">
        <div class="bar-name" title="${esc(r.name)} (${esc(r.ka)})">${esc(r.name)}</div>
        <div class="bar-track">
          <div class="bar-fill" style="width:${((r.prevalence_all_pct / maxKu) * 100).toFixed(1)}%;background:${kaColor(r.ka)}"></div>
        </div>
        <div class="bar-num"><strong>${r.prevalence_all_pct.toFixed(2)}%</strong> (${fmtNum(r.articles_with_label)})</div>
      </div>`
    )
    .join("");

  // Yearly Multi-line SVG Chart
  renderYearlyLineChart(data.yearly_ka_series);

  // v4 vs v11 highlights table
  document.getElementById("v4v11CompareTable").innerHTML = `
    <thead>
      <tr>
        <th>Chỉ tiêu / Nhãn KU</th>
        <th class="num">v4 (62 luật)</th>
        <th class="num">v11 (122 luật)</th>
        <th class="num">Chênh lệch</th>
        <th>Ghi chú kỹ thuật</th>
      </tr>
    </thead>
    <tbody>
      ${data.v4_vs_v11_highlights
        .map((row) => {
          const d = row.v11 - row.v4;
          const badge = d > 0 ? `<span class="tag tag-emerald">+${d}</span>` : d < 0 ? `<span class="tag tag-rose">${d}</span>` : '<span class="tag tag-slate">0</span>';
          return `
            <tr>
              <td><strong>${esc(row.label)}</strong></td>
              <td class="num">${fmtNum(row.v4)}</td>
              <td class="num"><strong>${fmtNum(row.v11)}</strong></td>
              <td class="num">${badge}</td>
              <td>${esc(row.note)}</td>
            </tr>`;
        })
        .join("")}
    </tbody>
  `;

  // Side-by-side Paper vs Group v11 comparison (strictly separate!)
  const p = data.paper_reference;
  const g = data.group_reference;
  document.getElementById("paperCompareGrid").innerHTML = `
    <div class="compare-box paper">
      <h3>Bài báo gốc — Švábenský et al. (2020)</h3>
      <dl class="compare-kv">
        <dt>Giai đoạn</dt><dd>${esc(p.period)}</dd>
        <dt>Đầu vào</dt><dd><strong>${fmtNum(p.input_count)}</strong> write-up (${fmtNum(p.matched_articles)} có ≥1 từ khóa — 54,43%)</dd>
        <dt>Từ điển</dt><dd>${fmtNum(p.dictionary_size)} từ khóa (không công bố toàn bộ)</dd>
        <dt>Phép đo riêng</dt><dd>${esc(p.metric_description)}</dd>
      </dl>
      <div style="font-size:0.78rem;font-weight:700;color:#475569;margin-bottom:6px">8 KA theo tỷ trọng NTF (Hình 7)</div>
      ${p.top_ka
        .map(
          (item) => `
        <div class="bar-row" style="grid-template-columns:155px 1fr 68px;margin-bottom:5px">
          <div class="bar-name">${esc(item.name)}</div>
          <div class="bar-track"><div class="bar-fill" style="width:${(item.value / 40) * 100}%;background:#64748b"></div></div>
          <div class="bar-num"><strong>${item.value}%</strong></div>
        </div>`
        )
        .join("")}
      <div class="card-foot-note">KU Cryptography: <strong>${p.crypto_ku_pct}%</strong> (tỷ trọng lượt khớp từ khóa chuẩn hóa, Bảng 3).</div>
    </div>

    <div class="compare-box group">
      <h3>Nhóm 9 — Bản chốt v11 (thăm dò)</h3>
      <dl class="compare-kv">
        <dt>Giai đoạn</dt><dd>${esc(g.period)}</dd>
        <dt>Đầu vào</dt><dd><strong>${fmtNum(g.input_count)}</strong> tệp ưu tiên (${fmtNum(g.matched_articles)} có ≥1 KU v11 — 70,56%)</dd>
        <dt>Từ điển + Luật</dt><dd>${g.dictionary_size} từ nền + <strong>${g.context_rules} luật ngữ cảnh</strong> (đa nhãn)</dd>
        <dt>Phép đo riêng</dt><dd>${esc(g.metric_description)}</dd>
      </dl>
      <div style="font-size:0.78rem;font-weight:700;color:#1d4ed8;margin-bottom:6px">8 KA theo % bài mang nhãn v11 / 7.744</div>
      ${g.top_ka
        .map(
          (item) => `
        <div class="bar-row" style="grid-template-columns:155px 1fr 115px;margin-bottom:5px">
          <div class="bar-name">${esc(item.name)}</div>
          <div class="bar-track"><div class="bar-fill" style="width:${(item.value / 40) * 100}%;background:${kaColor(item.name)}"></div></div>
          <div class="bar-num"><strong>${item.value}%</strong> (${fmtNum(item.count)})</div>
        </div>`
        )
        .join("")}
      <div class="card-foot-note">KU Cryptography: <strong>${g.crypto_ku_pct}%</strong> (${fmtNum(g.crypto_ku_count)} bài) · Implementation: <strong>${g.impl_ku_pct}%</strong> (${fmtNum(g.impl_ku_count)} bài) — <em>không trừ với % bài báo!</em></div>
    </div>
  `;
}

function renderYearlyLineChart(seriesMap) {
  const activeKas = [
    "Data Security",
    "Software Security",
    "Component Security",
    "System Security",
    "Human Security",
    "Connection Security",
  ];
  const years = [2021, 2022, 2023, 2024, 2025, 2026];
  const W = 820, H = 260, padL = 46, padR = 24, padT = 18, padB = 34;
  const maxPct = 45;
  const xPos = (y) => padL + ((y - 2021) / 5) * (W - padL - padR);
  const yPos = (p) => H - padB - (p / maxPct) * (H - padT - padB);

  const grid = [0, 10, 20, 30, 40]
    .map((v) => {
      const y = yPos(v);
      return `
        <line x1="${padL}" y1="${y}" x2="${W - padR}" y2="${y}" stroke="#e2e8f0" stroke-width="1"></line>
        <text x="${padL - 8}" y="${y + 4}" text-anchor="end" font-size="11" fill="#64748b">${v}%</text>
      `;
    })
    .join("");

  const xLabels = years
    .map(
      (yr) => `
      <text x="${xPos(yr)}" y="${H - 10}" text-anchor="middle" font-size="11.5" font-weight="${yr === 2026 ? 700 : 600}" fill="${yr === 2026 ? "#b45309" : "#475569"}">
        ${yr}${yr === 2026 ? "*" : ""}
      </text>`
    )
    .join("");

  const x2025 = xPos(2025);
  const x2026 = xPos(2026);
  const incompleteShade = `<rect x="${x2025}" y="${padT}" width="${x2026 - x2025 + 14}" height="${H - padT - padB}" fill="#fef3c7" opacity="0.35"></rect>`;

  const lines = activeKas
    .map((ka) => {
      const pts = seriesMap[ka] || [];
      if (pts.length < 2) return "";
      const col = kaColor(ka);
      const solidPts = pts.filter((p) => p.year <= 2025);
      const lastTwo = pts.filter((p) => p.year >= 2025);
      const solidPath = solidPts
        .map((p, i) => `${i === 0 ? "M" : "L"}${xPos(p.year).toFixed(1)},${yPos(p.pct).toFixed(1)}`)
        .join(" ");
      const dashPath =
        lastTwo.length === 2
          ? `M${xPos(lastTwo[0].year).toFixed(1)},${yPos(lastTwo[0].pct).toFixed(1)} L${xPos(lastTwo[1].year).toFixed(1)},${yPos(lastTwo[1].pct).toFixed(1)}`
          : "";
      const dots = pts
        .map(
          (p) => `
        <circle cx="${xPos(p.year).toFixed(1)}" cy="${yPos(p.pct).toFixed(1)}" r="4" fill="${col}" stroke="#fff" stroke-width="1.5">
          <title>${esc(ka)} (${p.year}): ${p.pct.toFixed(2)}% (${p.count}/${p.total} bài)</title>
        </circle>`
        )
        .join("");
      return `
        <path d="${solidPath}" fill="none" stroke="${col}" stroke-width="2.4"></path>
        ${dashPath ? `<path d="${dashPath}" fill="none" stroke="${col}" stroke-width="2.4" stroke-dasharray="6 4"></path>` : ""}
        ${dots}
      `;
    })
    .join("");

  document.getElementById("yearlyLineChart").innerHTML = `
    <svg viewBox="0 0 ${W} ${H}" width="100%" style="max-height:285px">
      ${incompleteShade}
      ${grid}
      ${xLabels}
      ${lines}
    </svg>
    <div class="line-legend">
      ${activeKas
        .map(
          (ka) =>
            `<span class="legend-item"><span class="legend-swatch" style="background:${kaColor(ka)}"></span>${esc(ka)}</span>`
        )
        .join("")}
      <span class="legend-item" style="color:#b45309">┄┄ 2026* chưa trọn kỳ (di chuột vào điểm để xem số bài)</span>
    </div>
  `;
}

/* ==================== Tab 3: Corpus Explorer ==================== */
async function loadCorpus() {
  const params = new URLSearchParams({
    version: document.getElementById("corpusVersion").value,
    year: document.getElementById("corpusYear").value,
    format: document.getElementById("corpusFormat").value,
    ka: document.getElementById("corpusKa").value,
    status: document.getElementById("corpusStatus").value,
    q: document.getElementById("corpusSearch").value.trim(),
    page: String(state.corpusPage),
    page_size: "20",
  });
  if (document.getElementById("corpusChangedOnly").checked) params.set("changed_only", "1");
  if (document.getElementById("corpusOsintOnly").checked) params.set("osint", "1");

  const data = await fetchJson("/api/corpus?" + params.toString());
  document.getElementById("corpusCountBadge").textContent = `${fmtNum(data.total_filtered)} / ${fmtNum(data.total_corpus)} bài`;

  const ver = data.version;
  const tbody = data.items
    .map((r) => {
      const vd = r[ver];
      return `
        <tr data-id="${esc(r.id)}">
          <td>
            <strong>#${esc(r.id)}</strong>
            ${r.changed_in_v11 ? '<span class="tag tag-amber" style="margin-left:4px">Δ v11</span>' : ""}
          </td>
          <td>${r.year}</td>
          <td><span class="tag ${r.format === "Attack-Defense" ? "tag-violet" : "tag-slate"}">${esc(r.format)}</span></td>
          <td class="num">${fmtNum(r.clean_characters)}</td>
          <td>${vd.ka.map((k) => `<span class="tag" style="background:${kaColor(k)}18;color:${kaColor(k)};margin:1px">${esc(k)}</span>`).join("") || '<span class="tag tag-slate">—</span>'}</td>
          <td>${renderKuBadges(vd.ku)}</td>
          <td>${vd.osint ? '<span class="tag tag-rose">OSINT</span>' : "—"}</td>
        </tr>`;
    })
    .join("");

  document.getElementById("corpusTable").innerHTML = `
    <thead>
      <tr>
        <th>ID</th>
        <th>Năm</th>
        <th>Thể thức</th>
        <th class="num">Ký tự sạch</th>
        <th>KA (${ver})</th>
        <th>KU (${ver})</th>
        <th>OSINT</th>
      </tr>
    </thead>
    <tbody>${tbody || '<tr><td colspan="7" style="text-align:center;padding:24px;color:#64748b">Không có bài nào khớp bộ lọc.</td></tr>'}</tbody>
  `;

  document.querySelectorAll("#corpusTable tbody tr[data-id]").forEach((tr) => {
    tr.addEventListener("click", () => openCorpusDetail(tr.dataset.id));
  });

  document.getElementById("corpusPagination").innerHTML = `
    <div>Trang <strong>${data.page}</strong> / ${data.total_pages} · Hiển thị ${data.items.length} / ${fmtNum(data.total_filtered)} kết quả</div>
    <div style="display:flex;gap:8px">
      <button class="btn btn-ghost btn-sm" id="prevPageBtn" ${data.page <= 1 ? "disabled" : ""}>← Trước</button>
      <button class="btn btn-ghost btn-sm" id="nextPageBtn" ${data.page >= data.total_pages ? "disabled" : ""}>Sau →</button>
    </div>
  `;
  document.getElementById("prevPageBtn").onclick = () => {
    if (state.corpusPage > 1) {
      state.corpusPage--;
      loadCorpus();
    }
  };
  document.getElementById("nextPageBtn").onclick = () => {
    if (state.corpusPage < data.total_pages) {
      state.corpusPage++;
      loadCorpus();
    }
  };
}

async function openCorpusDetail(id) {
  const data = await fetchJson(`/api/corpus/${encodeURIComponent(id)}`);
  const r = data.record;
  document.getElementById("modalTitle").textContent = `Hồ sơ kiểm toán Write-up #${r.id} (${r.year} · ${r.format})`;

  let changeHtml = "";
  if (r.v11_change) {
    const ch = r.v11_change;
    changeHtml = `
      <div class="notice-banner success" style="margin-bottom:14px">
        <div class="notice-icon">Δ</div>
        <div>
          <strong>Thay đổi nhãn từ v4 → v11</strong><br/>
          ${ch.added_ku.length ? `Thêm KU: ${renderKuBadges(ch.added_ku, {}, "added")}<br/>` : ""}
          ${ch.removed_ku.length ? `Loại KU: ${renderKuBadges(ch.removed_ku, {}, "removed")}<br/>` : ""}
          OSINT: ${ch.v4_osint ? "1" : "0"} → ${ch.v11_osint ? "1" : "0"}
        </div>
      </div>`;
  }

  let extraReviewHtml = "";
  if (data.v11_eval) {
    const ev = data.v11_eval;
    extraReviewHtml += `
      <div class="signal-item" style="border-left:4px solid #2563eb;margin-top:14px">
        <strong>100 ID cuối đã khóa (Case #${ev.case} · AI tham chiếu chưa qua người rà chốt)</strong>
        <div style="margin:6px 0"><strong>KU AI:</strong> ${renderKuBadges(ev.ai.ku)}</div>
        <div style="font-size:0.79rem;color:#475569">Chất lượng: <code>${esc(ev.text_quality)}</code> · Khớp trọn KU v11: <strong>${ev.exact_ku ? "Có" : "Không"}</strong></div>
      </div>`;
  }
  if (data.g3_review) {
    const g3 = data.g3_review;
    extraReviewHtml += `
      <div class="signal-item" style="border-left:4px solid #7c3aed;margin-top:14px">
        <strong>G3 — Phiếu AI Full Review (chưa qua người rà chốt)</strong>
        <p style="margin:6px 0">${esc(g3.summary_vi)}</p>
        <div style="margin-bottom:6px"><strong>KU AI:</strong> ${renderKuBadges(g3.ai.ku)}</div>
        <div style="font-size:0.79rem;color:#475569"><strong>Attack:</strong> ${esc(g3.has_attack)} · <strong>Defense/Patch:</strong> ${esc(g3.has_defense_or_patch)} · <strong>Ngôn ngữ:</strong> ${esc(g3.language)}</div>
        ${g3.defense_evidence ? `<div style="margin-top:6px;font-size:0.79rem"><strong>Bằng chứng patch:</strong> <code>${esc(g3.defense_evidence)}</code></div>` : ""}
        ${g3.evidence_brief ? `<div style="margin-top:6px;font-size:0.79rem;color:#334155"><strong>Trích dẫn ngắn:</strong> ${esc(g3.evidence_brief)}</div>` : ""}
      </div>`;
  }

  document.getElementById("modalBody").innerHTML = `
    <div style="display:flex;flex-wrap:wrap;gap:8px;margin-bottom:14px">
      <span class="tag tag-slate">Event ID: ${esc(r.event_id || "—")}</span>
      <span class="tag tag-slate">Task ID: ${esc(r.task_id || "—")}</span>
      <span class="tag tag-slate">Độ dài sạch: ${fmtNum(r.clean_characters)} ký tự</span>
      <a href="${esc(r.ctftime_url)}" target="_blank" rel="noopener" class="tag tag-blue" style="text-decoration:none">Mở link CTFtime ↗</a>
    </div>
    ${changeHtml}
    <div class="grid-2">
      <div class="signal-item">
        <strong>Mốc v4 (62 luật)</strong>
        <div style="margin:8px 0">${renderKuBadges(r.v4.ku)}</div>
        <div style="font-size:0.76rem;color:#64748b;margin-bottom:5px">OSINT: <strong>${r.v4.osint ? "Có" : "Không"}</strong></div>
        <div class="signal-pills">
          ${r.v4.signals.map((s) => `<span class="sig-pill ${s.startsWith("rule:") ? "rule" : "term"}">${esc(s)}</span>`).join("") || '<span class="tag tag-slate">Không có tín hiệu</span>'}
        </div>
      </div>
      <div class="signal-item">
        <strong>Bản chốt v11 (122 luật)</strong>
        <div style="margin:8px 0">${renderKuBadges(r.v11.ku)}</div>
        <div style="font-size:0.76rem;color:#64748b;margin-bottom:5px">OSINT: <strong>${r.v11.osint ? "Có" : "Không"}</strong></div>
        <div class="signal-pills">
          ${r.v11.signals.map((s) => `<span class="sig-pill ${s.startsWith("rule:") ? "rule" : "term"}">${esc(s)}</span>`).join("") || '<span class="tag tag-slate">Không có tín hiệu</span>'}
        </div>
      </div>
    </div>
    ${extraReviewHtml}
    <div class="card-foot-note"><em>Ghi chú liêm chính: Toàn văn write-up gốc được giữ cục bộ ngoài Git và không hiển thị trong công cụ demo.</em></div>
  `;
  document.getElementById("detailModal").classList.remove("hidden");
}

/* ==================== Tab 4: Validation (100 ID Final v11, G2, G3) ==================== */
async function loadV11Final() {
  const data = await fetchJson("/api/validation/v11_final");
  state.v11Final = data;

  document.getElementById("v11FinalNotice").innerHTML = `
    <div class="notice-icon">!</div>
    <div><strong>Kết quả đối chiếu 100 ID cuối đã khóa (v11):</strong> ${esc(data.metadata.status_note)}</div>
  `;

  const mAll = data.all_metrics;
  const mFull = data.full_enough_metrics;
  document.getElementById("v11FinalKpis").innerHTML = `
    <div class="kpi-card accent-blue">
      <div class="kpi-label">Khớp trọn tập KU (100 bài)</div>
      <div class="kpi-value">${mAll.exact_ku}/100</div>
      <div class="kpi-sub">Trên ${mAll.non_empty_ref} bài có KU: <strong>${mAll.non_empty_exact_ku}/${mAll.non_empty_ref} (${mAll.non_empty_exact_ku_pct}%)</strong> · ${mAll.both_empty} cặp rỗng–rỗng</div>
    </div>
    <div class="kpi-card accent-emerald">
      <div class="kpi-label">Chỉ 82 bài full_enough</div>
      <div class="kpi-value">${mFull.exact_ku}/${mFull.n} KU</div>
      <div class="kpi-sub">Khớp trọn KA: ${mFull.exact_ka}/${mFull.n} · Toàn tập KA: ${mAll.exact_ka}/100</div>
    </div>
    <div class="kpi-card accent-violet">
      <div class="kpi-label">TP / FP / FN & Micro F1</div>
      <div class="kpi-value">${(mAll.micro_f1 * 100).toFixed(2)}%</div>
      <div class="kpi-sub">TP/FP/FN: ${mAll.tp}/${mAll.fp}/${mAll.fn} · P: ${mAll.micro_precision} / R: ${mAll.micro_recall}</div>
    </div>
    <div class="kpi-card accent-amber">
      <div class="kpi-label">Độ ổn định v9 / v10 / v11</div>
      <div class="kpi-value">0/100 đổi nhãn</div>
      <div class="kpi-sub">OSINT đồng thuận ${mAll.osint_agree}/100 · ${data.metadata.empty_1ku_misses} bài 1-KU bị bỏ rỗng</div>
    </div>
  `;

  renderV11FinalTable();
}

function renderV11FinalTable() {
  if (!state.v11Final) return;
  const f = document.getElementById("v11FinalFilter").value;
  const rows = state.v11Final.cases.filter((c) => {
    if (f === "match") return c.exact_ku;
    if (f === "mismatch") return !c.exact_ku;
    if (f === "empty1ku") return c.is_empty_1ku_miss;
    if (f === "full_enough") return c.text_quality === "full_enough";
    return true;
  });

  document.getElementById("v11FinalTable").innerHTML = `
    <thead>
      <tr>
        <th>Case</th>
        <th>ID</th>
        <th>Năm</th>
        <th>Chất lượng</th>
        <th>AI tham chiếu (KU)</th>
        <th>v11 dự đoán (KU)</th>
        <th>Đối chiếu</th>
      </tr>
    </thead>
    <tbody>
      ${rows
        .map(
          (c) => `
        <tr class="${c.exact_ku ? "" : c.is_empty_1ku_miss ? "row-highlight" : "row-mismatch"}" data-eval-id="${esc(c.id)}">
          <td>#${c.case}</td>
          <td>
            <strong>${esc(c.id)}</strong>
            ${c.is_empty_1ku_miss ? '<div class="tag tag-amber" style="margin-top:2px">1-KU rỗng</div>' : ""}
          </td>
          <td>${c.year}</td>
          <td><code>${esc(c.text_quality)}</code></td>
          <td>${renderKuBadges(c.ai.ku)}</td>
          <td>${renderKuBadges(c.v11.ku)}</td>
          <td>
            ${
              c.exact_ku
                ? '<span class="tag tag-emerald">Khớp trọn</span>'
                : `<span class="tag tag-rose">Sai khác</span>
                   ${c.fp_ku.length ? `<div style="font-size:0.73rem;color:#be123c">FP: ${esc(c.fp_ku.join(", "))}</div>` : ""}
                   ${c.fn_ku.length ? `<div style="font-size:0.73rem;color:#b45309">FN: ${esc(c.fn_ku.join(", "))}</div>` : ""}`
            }
          </td>
        </tr>`
        )
        .join("")}
    </tbody>
  `;

  document.querySelectorAll("#v11FinalTable tbody tr[data-eval-id]").forEach((tr) => {
    tr.addEventListener("click", () => openCorpusDetail(tr.dataset.evalId));
  });
}

async function loadG2() {
  const data = await fetchJson("/api/validation/g2");
  state.g2 = data;

  document.getElementById("g2Notice").innerHTML = `
    <div class="notice-icon">i</div>
    <div><strong>Lưu ý G2 (In-sample Development Set):</strong> ${esc(data.metadata.status_note)}</div>
  `;

  const m4 = data.v4_metrics;
  const m11 = data.v11_metrics;
  const mFull = data.v11_full_enough_metrics;
  document.getElementById("g2Kpis").innerHTML = `
    <div class="kpi-card accent-blue">
      <div class="kpi-label">Khớp trọn KU (v4 → v11)</div>
      <div class="kpi-value">${m4.exact_ku} → ${m11.exact_ku}/100</div>
      <div class="kpi-sub">Trên ${m11.non_empty_ref} bài có KU: <strong>${m11.non_empty_exact_ku}/${m11.non_empty_ref}</strong> · In-sample</div>
    </div>
    <div class="kpi-card accent-emerald">
      <div class="kpi-label">Chỉ 83 case full_enough (v11)</div>
      <div class="kpi-value">${mFull.exact_ku}/${mFull.n} (${mFull.exact_ku_pct}%)</div>
      <div class="kpi-sub">Khớp trọn KA: ${mFull.exact_ka}/${mFull.n}</div>
    </div>
    <div class="kpi-card accent-violet">
      <div class="kpi-label">TP / FP / FN (v11 in-sample)</div>
      <div class="kpi-value">${m11.tp} / ${m11.fp} / ${m11.fn}</div>
      <div class="kpi-sub">Micro P/R/F1: ${m11.micro_precision} / ${m11.micro_recall} / ${m11.micro_f1}</div>
    </div>
    <div class="kpi-card accent-amber">
      <div class="kpi-label">Đồng thuận cờ OSINT (v11)</div>
      <div class="kpi-value">${m11.osint_agree}/100</div>
      <div class="kpi-sub">Tag: ${esc(data.metadata.review_tag)}</div>
    </div>
  `;

  renderG2Table();
}

function renderG2Table() {
  if (!state.g2) return;
  const qFilter = document.getElementById("g2QualityFilter").value;
  const rows = state.g2.cases.filter((c) => {
    if (state.g2MismatchOnly && c.v11_exact_ku) return false;
    if (qFilter && c.text_quality !== qFilter) return false;
    return true;
  });

  document.getElementById("g2Table").innerHTML = `
    <thead>
      <tr>
        <th>Case</th>
        <th>ID</th>
        <th>Năm</th>
        <th>Chất lượng</th>
        <th>Người rà chốt (KU)</th>
        <th>v11 dự đoán (KU)</th>
        <th>Kết quả v11</th>
      </tr>
    </thead>
    <tbody>
      ${rows
        .map(
          (c) => `
        <tr class="${c.v11_exact_ku ? "" : "row-mismatch"}" data-g2-id="${esc(c.id)}">
          <td>#${c.case}</td>
          <td><strong>${esc(c.id)}</strong></td>
          <td>${c.year}</td>
          <td><code>${esc(c.text_quality)}</code></td>
          <td>${renderKuBadges(c.user.ku)}</td>
          <td>${renderKuBadges(c.v11.ku)}</td>
          <td>
            ${
              c.v11_exact_ku
                ? '<span class="tag tag-emerald">Khớp</span>'
                : `<span class="tag tag-rose">Sai khác</span>
                   ${c.v11_fp_ku.length ? `<div style="font-size:0.73rem;color:#be123c">FP: ${esc(c.v11_fp_ku.join(", "))}</div>` : ""}
                   ${c.v11_fn_ku.length ? `<div style="font-size:0.73rem;color:#b45309">FN: ${esc(c.v11_fn_ku.join(", "))}</div>` : ""}`
            }
          </td>
        </tr>`
        )
        .join("")}
    </tbody>
  `;

  document.querySelectorAll("#g2Table tbody tr[data-g2-id]").forEach((tr) => {
    tr.addEventListener("click", () => openCorpusDetail(tr.dataset.g2Id));
  });
}

async function loadG3() {
  const data = await fetchJson("/api/validation/g3");
  state.g3 = data;

  document.getElementById("g3Notice").innerHTML = `
    <div class="notice-icon">!</div>
    <div><strong>Lưu ý G3 (In-sample):</strong> ${esc(data.metadata.status_note)}</div>
  `;

  const s4 = data.summary.v4;
  const s11 = data.summary.v11;
  document.getElementById("g3Kpis").innerHTML = `
    <div class="kpi-card accent-blue">
      <div class="kpi-label">Khớp trọn tập KU (v4 → v11)</div>
      <div class="kpi-value">${s4.exact_ku} → ${s11.exact_ku}/34</div>
      <div class="kpi-sub">Trên 30 bài có KU: <strong>${s11.non_empty_exact_ku}/${s11.non_empty_ref}</strong> · 4 cặp rỗng–rỗng</div>
    </div>
    <div class="kpi-card accent-emerald">
      <div class="kpi-label">Cặp (ID, KU) chung với AI</div>
      <div class="kpi-value">${s4.tp} → ${s11.tp}</div>
      <div class="kpi-sub">v11 TP/FP/FN: ${s11.tp}/${s11.fp}/${s11.fn} (v4: ${s4.tp}/${s4.fp}/${s4.fn})</div>
    </div>
    <div class="kpi-card accent-violet">
      <div class="kpi-label">Micro P / R / F1 (v11 in-sample)</div>
      <div class="kpi-value">${(s11.micro_f1 * 100).toFixed(2)}%</div>
      <div class="kpi-sub">P: ${s11.micro_precision} · R: ${s11.micro_recall} · Khớp KA: ${s11.exact_ka}/34</div>
    </div>
    <div class="kpi-card accent-amber">
      <div class="kpi-label">Còn sai khác ở v11</div>
      <div class="kpi-value">4 / 34 bài</div>
      <div class="kpi-sub"><code>28789</code>, <code>38238</code>, <code>38625</code>, <code>40107</code></div>
    </div>
  `;

  const maxC = Math.max(...data.ku_breakdown.map((x) => Math.max(x.v4, x.v11, x.ai)), 1);
  document.getElementById("g3KuChart").innerHTML =
    `<div class="line-legend" style="margin:0 0 10px">
      <span class="legend-item"><span class="legend-swatch" style="background:#94a3b8;height:9px"></span>v4 (62 luật)</span>
      <span class="legend-item"><span class="legend-swatch" style="background:#2563eb;height:9px"></span>v11 (122 luật)</span>
      <span class="legend-item"><span class="legend-swatch" style="background:#10b981;height:9px"></span>AI full review (tham chiếu)</span>
    </div>` +
    data.ku_breakdown
      .map(
        (k) => `
      <div class="g3-ku-row">
        <div class="bar-name" title="${esc(k.ku)}">${esc(k.ku)}</div>
        <div class="g3-bars">
          <div class="g3-bar-line"><div class="g3-bar-seg v4" style="width:${(k.v4 / maxC) * 100}%"></div><span>${k.v4}</span></div>
          <div class="g3-bar-line"><div class="g3-bar-seg v5" style="width:${(k.v11 / maxC) * 100}%"></div><span>${k.v11}</span></div>
          <div class="g3-bar-line"><div class="g3-bar-seg ai" style="width:${(k.ai / maxC) * 100}%"></div><span>${k.ai}</span></div>
        </div>
        <div class="bar-num">v4: <b>${k.v4}</b> · v11: <b style="color:#2563eb">${k.v11}</b> · AI: <b style="color:#059669">${k.ai}</b></div>
      </div>`
      )
      .join("");

  renderG3Table();
}

function renderG3Table() {
  if (!state.g3) return;
  const f = document.getElementById("g3Filter").value;
  const rows = state.g3.cases.filter((c) => {
    if (f === "mismatch") return !c.v11_exact_ku;
    if (f === "improved") return c.v11_improved;
    if (f === "defense") return c.has_defense_or_patch !== "no";
    return true;
  });

  document.getElementById("g3Table").innerHTML = `
    <thead>
      <tr>
        <th>ID</th>
        <th>Năm</th>
        <th>Chủ đề & Tóm tắt</th>
        <th>Patch</th>
        <th>v4 (KU)</th>
        <th>v11 (KU)</th>
        <th>AI Review (KU)</th>
      </tr>
    </thead>
    <tbody>
      ${rows
        .map(
          (c) => `
        <tr class="${c.v11_exact_ku ? "" : "row-mismatch"}" data-g3-id="${esc(c.id)}">
          <td>
            <strong>#${esc(c.id)}</strong>
            ${c.v11_exact_ku ? '<div class="tag tag-emerald" style="margin-top:3px">Khớp v11</div>' : '<div class="tag tag-rose" style="margin-top:3px">Sai khác</div>'}
          </td>
          <td>${c.year}</td>
          <td>
            <strong>${esc(c.theme_group)}</strong>
            <div style="font-size:0.76rem;color:#475569;margin-top:2px">${esc(c.summary_vi.slice(0, 145))}${c.summary_vi.length > 145 ? "…" : ""}</div>
          </td>
          <td><span class="tag ${c.has_defense_or_patch === "yes" ? "tag-emerald" : c.has_defense_or_patch === "partial" ? "tag-amber" : "tag-slate"}">${esc(c.has_defense_or_patch)}</span></td>
          <td>${renderKuBadges(c.v4.ku)}</td>
          <td>${renderKuBadges(c.v11.ku)}</td>
          <td>${renderKuBadges(c.ai.ku)}</td>
        </tr>`
        )
        .join("")}
    </tbody>
  `;

  document.querySelectorAll("#g3Table tbody tr[data-g3-id]").forEach((tr) => {
    tr.addEventListener("click", () => openCorpusDetail(tr.dataset.g3Id));
  });
}

/* ==================== Event Wiring ==================== */
document.addEventListener("DOMContentLoaded", () => {
  // Sidebar navigation
  document.querySelectorAll(".nav-item").forEach((btn) => {
    btn.addEventListener("click", () => switchTab(btn.dataset.tab));
  });

  // Classifier controls & File Upload / Drag-and-Drop
  const dropzone = document.getElementById("fileDropzone");
  const fileInput = document.getElementById("fileInput");
  const classifyTa = document.getElementById("classifyInput");

  document.getElementById("browseFileBtn").addEventListener("click", (e) => {
    e.stopPropagation();
    fileInput.click();
  });
  dropzone.addEventListener("click", () => fileInput.click());
  dropzone.addEventListener("keydown", (e) => {
    if (e.key === "Enter" || e.key === " ") {
      e.preventDefault();
      fileInput.click();
    }
  });
  fileInput.addEventListener("change", () => {
    if (fileInput.files && fileInput.files[0]) {
      handleFileUpload(fileInput.files[0]);
    }
  });

  [dropzone, classifyTa].forEach((target) => {
    ["dragenter", "dragover"].forEach((evt) => {
      target.addEventListener(evt, (e) => {
        e.preventDefault();
        e.stopPropagation();
        target.classList.add("drag-over");
      });
    });
    ["dragleave", "drop"].forEach((evt) => {
      target.addEventListener(evt, (e) => {
        e.preventDefault();
        e.stopPropagation();
        target.classList.remove("drag-over");
      });
    });
    target.addEventListener("drop", (e) => {
      const files = e.dataTransfer && e.dataTransfer.files;
      if (files && files[0]) {
        handleFileUpload(files[0]);
      }
    });
  });

  document.getElementById("hideFileTextToggle").addEventListener("change", (e) => {
    classifyTa.classList.toggle("hidden", e.target.checked);
  });
  document.getElementById("removeFileBtn").addEventListener("click", () => {
    clearLoadedFileBadge();
    classifyTa.value = "";
    document.getElementById("classifyResultArea").classList.add("hidden");
    updateCharInfo();
  });

  classifyTa.addEventListener("input", updateCharInfo);
  document.getElementById("runClassifyBtn").addEventListener("click", runLiveClassification);
  document.getElementById("clearClassifyBtn").addEventListener("click", () => {
    clearLoadedFileBadge();
    classifyTa.value = "";
    document.getElementById("classifyResultArea").classList.add("hidden");
    document.querySelectorAll(".sample-chip").forEach((b) => b.classList.remove("active"));
    updateCharInfo();
  });

  // Analytics controls
  document.querySelectorAll("#analyticsVerToggle .seg-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      document.querySelectorAll("#analyticsVerToggle .seg-btn").forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      state.analyticsVer = btn.dataset.ver;
      loadAnalytics();
    });
  });
  document.getElementById("analyticsGroupSelect").addEventListener("change", (e) => {
    state.analyticsGroup = e.target.value;
    loadAnalytics();
  });
  document.getElementById("jumpToChangedBtn").addEventListener("click", () => {
    document.getElementById("corpusChangedOnly").checked = true;
    document.getElementById("corpusVersion").value = "v11";
    state.corpusPage = 1;
    switchTab("corpus");
  });

  // Corpus filters
  let searchTimer = null;
  document.getElementById("corpusSearch").addEventListener("input", () => {
    clearTimeout(searchTimer);
    searchTimer = setTimeout(() => {
      state.corpusPage = 1;
      loadCorpus();
    }, 220);
  });
  ["corpusVersion", "corpusYear", "corpusFormat", "corpusKa", "corpusStatus", "corpusChangedOnly", "corpusOsintOnly"].forEach(
    (id) => {
      document.getElementById(id).addEventListener("change", () => {
        state.corpusPage = 1;
        loadCorpus();
      });
    }
  );

  // Validation subtabs
  document.querySelectorAll(".subtab-btn").forEach((b) => {
    b.addEventListener("click", () => switchSubTab(b.dataset.subtab));
  });
  document.getElementById("v11FinalFilter").addEventListener("change", renderV11FinalTable);
  document.getElementById("g2MismatchToggle").addEventListener("click", (e) => {
    state.g2MismatchOnly = !state.g2MismatchOnly;
    e.currentTarget.classList.toggle("active", state.g2MismatchOnly);
    e.currentTarget.textContent = state.g2MismatchOnly ? "Đang lọc 3 ca sai khác v11 (Bấm để hiện tất cả)" : "Chỉ xem 3 ca sai khác v11";
    renderG2Table();
  });
  document.getElementById("g2QualityFilter").addEventListener("change", renderG2Table);
  document.getElementById("g3Filter").addEventListener("change", renderG3Table);

  // Detail Modal
  const detailModal = document.getElementById("detailModal");
  document.getElementById("modalCloseBtn").addEventListener("click", () => detailModal.classList.add("hidden"));
  detailModal.addEventListener("click", (e) => {
    if (e.target === detailModal) detailModal.classList.add("hidden");
  });

  loadMeta().catch((err) => {
    document.getElementById("apiStatus").innerHTML = `<span class="dot" style="background:#ef4444"></span><span>Lỗi API: ${esc(err.message)}</span>`;
  });
});

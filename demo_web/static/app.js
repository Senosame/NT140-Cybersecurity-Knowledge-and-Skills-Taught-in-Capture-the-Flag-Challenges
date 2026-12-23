/* NT140 Demo Web Frontend — connects to Flask REST APIs */

const state = {
  overview: null,
  analytics: null,
  analyticsVer: "v4",
  analyticsGroup: "overall",
  corpusPage: 1,
  g2: null,
  g2MismatchOnly: false,
  g3: null,
  g3HighlightDemo: false,
  g4: null,
  g4ActiveIdx: 0,
  schema: null,
  kaColors: {},
};

const TAB_TITLES = {
  overview: [
    "Tổng quan & Phễu kiểm toán dữ liệu",
    "Phân tích kiến thức & kỹ năng an ninh mạng trong write-up CTF giai đoạn 2021–2026 theo khung CSEC2017 (8 KA / 55 KU)",
  ],
  classifier: [
    "Demo Phân loại Write-up Trực tiếp (v4 vs v5)",
    "Chạy bộ luật Python trực tiếp qua POST /api/classify — hiển thị đa nhãn KA/KU, tín hiệu giải thích và lọc ctftimecanary",
  ],
  analytics: [
    "Thống kê thăm dò G1 & Đối chiếu mô tả bài báo",
    "Phân bố KA/KU theo năm (2021–2026*), so sánh tác động v4 → v5 và đặt cạnh mốc Švábenský et al. (2020) tách biệt phép đo",
  ],
  corpus: [
    "Tra cứu Corpus v1 (7.744 write-up ưu tiên)",
    "Lọc theo năm, thể thức, KA, trạng thái phân loại, cờ OSINT và 89 bài thay đổi nhãn giữa v4 → v5",
  ],
  validation: [
    "Kiểm định G2 (100 case) & Audit G3 (34 Attack–Defense)",
    "Tách biệt rõ tập phát triển in-sample G2 và chẩn đoán sai khác G3 dùng để phát triển luật v5",
  ],
  skills: [
    "Phiếu kỹ năng G4 & Khung tham chiếu CSEC2017",
    "Phân biệt kiến thức nền (KA/KU) với thao tác/kỹ năng quan sát được, cùng bản đồ 8 KA / 55 KU",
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
    if (!state.g2) loadG2();
    if (!state.g3) loadG3();
    if (subTab) switchSubTab(subTab);
  }
  if (tabId === "skills") {
    if (!state.g4) loadG4();
    if (!state.schema) loadSchema();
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

/* ==================== Tab 1: Overview ==================== */
async function loadOverview() {
  const data = await fetchJson("/api/overview");
  state.overview = data;
  state.kaColors = data.ka_meta || {};

  // Populate corpus KA dropdown
  const kaSelect = document.getElementById("corpusKa");
  kaSelect.innerHTML =
    '<option value="">Tất cả 8 KA</option>' +
    data.ka_order.map((ka) => `<option value="${esc(ka)}">${esc(ka)}</option>`).join("");

  // Disclaimers
  document.getElementById("disclaimerList").innerHTML = data.disclaimers
    .map((d) => `<li>${esc(d)}</li>`)
    .join("");

  // KPI cards
  const cs = data.corpus_summary;
  const f = data.funnel;
  document.getElementById("overviewKpis").innerHTML = `
    <div class="kpi-card accent-blue">
      <div class="kpi-label">Corpus ưu tiên v1</div>
      <div class="kpi-value">${fmtNum(cs.total)}</div>
      <div class="kpi-sub">${fmtNum(cs.jeopardy)} Jeopardy · ${fmtNum(cs.attack_defense)} Attack–Defense · ${fmtNum(f.events_count)} sự kiện</div>
    </div>
    <div class="kpi-card accent-emerald">
      <div class="kpi-label">Độ phủ gợi ý v4 (≠ độ đúng)</div>
      <div class="kpi-value">${cs.v4_coverage_pct}%</div>
      <div class="kpi-sub">${fmtNum(cs.v4_with_ku)} có ≥1 KU · ${fmtNum(cs.v4_without_ku)} chưa có KU · OSINT: ${fmtNum(cs.v4_osint)}</div>
    </div>
    <div class="kpi-card accent-violet">
      <div class="kpi-label">Cải tiến luật v5 sau Audit G3</div>
      <div class="kpi-value">${cs.v5_coverage_pct}%</div>
      <div class="kpi-sub">${fmtNum(cs.v5_changed_count)} bài đổi nhãn/OSINT so với v4 · ${fmtNum(cs.v5_with_ku)} bài có ≥1 KU</div>
    </div>
    <div class="kpi-card accent-amber">
      <div class="kpi-label">Từ điển & Luật ngữ cảnh</div>
      <div class="kpi-value">${data.project.base_dictionary_terms} từ + ${data.project.v4_context_rules} luật</div>
      <div class="kpi-sub">Khung ${esc(data.project.framework)} · V5 có ${data.project.v5_context_rules} luật ngữ cảnh</div>
    </div>
  `;

  // Funnel
  const steps = [
    { label: "1. URL write-up xử lý", sub: "Thu thập CTFtime ID ≥ 25000", val: f.total_urls, color: "#64748b" },
    { label: "2. Tải có văn bản (ok)", sub: `Loại ${fmtNum(f.no_full_text)} no_full_text, ${fmtNum(f.outside_year_range)} ngoài năm, ${fmtNum(f.http_error)} lỗi HTTP`, val: f.downloaded_ok, color: "#3b82f6" },
    { label: "3. Ứng viên thô sau lọc rác", sub: `Bỏ ${fmtNum(f.reject_link_stub)} link stub, ${fmtNum(f.reject_short)} <40 ký tự, ${fmtNum(f.review_short)} ngắn cần duyệt`, val: f.candidate_raw, color: "#0891b2" },
    { label: "4. Corpus ưu tiên v1 (SHA-256)", sub: "Loại thêm 2 mẫu không phải lời giải (33968, 32537)", val: f.priority_corpus_v1, color: "#2563eb" },
    { label: "5. Có ≥1 KU gợi ý (v4)", sub: "Độ phủ gợi ý 67,77% — chưa phải nhãn chuẩn vàng", val: cs.v4_with_ku, color: "#059669" },
  ];
  document.getElementById("funnelChart").innerHTML = steps
    .map((s) => {
      const pct = Math.max(8, (s.val / f.total_urls) * 100);
      return `
        <div class="funnel-row">
          <div class="funnel-label">${esc(s.label)}<small>${esc(s.sub)}</small></div>
          <div class="funnel-bar-bg">
            <div class="funnel-bar-fill" style="width:${pct.toFixed(1)}%;background:${s.color}">
              ${((s.val / f.total_urls) * 100).toFixed(1)}%
            </div>
          </div>
          <div class="funnel-val">${fmtNum(s.val)}</div>
        </div>
      `;
    })
    .join("");

  // Yearly overview mini-chart + table
  renderYearlyOverview(data.yearly_overview);

  // Live classifier sample presets
  renderSampleChips(data.demo_samples);
}

function renderYearlyOverview(rows) {
  const maxVal = Math.max(...rows.map((r) => r.selected_articles), 1);
  const w = 520, h = 165, padL = 38, padB = 26, padT = 16;
  const barW = 46;
  const gap = (w - padL - 20 - barW * rows.length) / Math.max(rows.length - 1, 1);

  const bars = rows
    .map((r, i) => {
      const x = padL + i * (barW + gap);
      const totalH = (r.selected_articles / maxVal) * (h - padT - padB);
      const kuH = (r.selected_with_any_KU / maxVal) * (h - padT - padB);
      const yTotal = h - padB - totalH;
      const yKu = h - padB - kuH;
      const dash = r.incomplete_year ? 'stroke-dasharray="4 3" stroke="#d97706" stroke-width="1.5"' : "";
      return `
        <g>
          <rect x="${x}" y="${yTotal}" width="${barW}" height="${totalH}" rx="4" fill="#cbd5e1" ${dash}></rect>
          <rect x="${x}" y="${yKu}" width="${barW}" height="${kuH}" rx="4" fill="${r.incomplete_year ? "#f59e0b" : "#2563eb"}"></rect>
          <text x="${x + barW / 2}" y="${yTotal - 5}" text-anchor="middle" font-size="10.5" font-weight="700" fill="#334155">${fmtNum(r.selected_articles)}</text>
          <text x="${x + barW / 2}" y="${h - 8}" text-anchor="middle" font-size="11" font-weight="600" fill="#475569">${r.year}${r.incomplete_year ? "*" : ""}</text>
        </g>
      `;
    })
    .join("");

  document.getElementById("yearlyOverviewChart").innerHTML = `
    <svg viewBox="0 0 ${w} ${h}" width="100%" style="max-height:185px">
      ${bars}
    </svg>
    <div class="line-legend">
      <span class="legend-item"><span class="legend-swatch" style="background:#2563eb;height:10px"></span>Có ≥1 KU (v4)</span>
      <span class="legend-item"><span class="legend-swatch" style="background:#cbd5e1;height:10px"></span>Chưa có KU</span>
      <span class="legend-item"><span class="legend-swatch" style="background:#f59e0b;height:10px"></span>2026* chưa trọn kỳ</span>
    </div>
  `;

  document.getElementById("yearlyOverviewTable").innerHTML = `
    <thead>
      <tr>
        <th>Năm</th>
        <th class="num">URL</th>
        <th class="num">Ứng viên</th>
        <th class="num">≥1 KU (v4)</th>
        <th class="num">Độ phủ</th>
      </tr>
    </thead>
    <tbody>
      ${rows
        .map(
          (r) => `
        <tr>
          <td><strong>${r.year}${r.incomplete_year ? "*" : ""}</strong></td>
          <td class="num">${fmtNum(r.known_year_urls)}</td>
          <td class="num">${fmtNum(r.selected_articles)}</td>
          <td class="num">${fmtNum(r.selected_with_any_KU)}</td>
          <td class="num"><strong>${r.selected_with_any_KU_pct.toFixed(2)}%</strong></td>
        </tr>`
        )
        .join("")}
    </tbody>
  `;
}

/* ==================== Tab 2: Live Classifier ==================== */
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

async function runLiveClassification() {
  const text = document.getElementById("classifyInput").value;
  if (!text.trim()) return;
  const btn = document.getElementById("runClassifyBtn");
  btn.disabled = true;
  btn.textContent = "Đang chạy v4 & v5...";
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
    btn.textContent = "▶ Chạy phân loại v4 & v5";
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
    if (diff.added_in_v5.length) parts.push(`<strong>V5 thêm KU:</strong> ${diff.added_in_v5.map(esc).join(", ")}`);
    if (diff.removed_in_v5.length) parts.push(`<strong>V5 loại KU:</strong> ${diff.removed_in_v5.map(esc).join(", ")}`);
    if (diff.osint_changed) parts.push(`<strong>Cờ OSINT:</strong> ${res.v4.osint_signal ? "1" : "0"} → ${res.v5.osint_signal ? "1" : "0"}`);
    diffBox.innerHTML = `
      <div class="notice-banner success">
        <div class="notice-icon">Δ</div>
        <div>
          <strong>Phát hiện khác biệt giữa bộ luật v4 và v5!</strong>
          <div style="margin-top:4px">${parts.join(" &nbsp;·&nbsp; ")}</div>
        </div>
      </div>
    `;
  } else {
    diffBox.innerHTML = `
      <div class="notice-banner info">
        <div class="notice-icon">=</div>
        <div><strong>V4 và V5 cho cùng tập nhãn KU và cờ OSINT trên văn bản này.</strong></div>
      </div>
    `;
  }

  renderVersionCard("v4ResultCard", "Bộ phân loại v4 (mốc hiện hành)", res.v4_version, res.v4, "tag-slate");
  renderVersionCard("v5ResultCard", "Bộ phân loại v5 (cải tiến sau audit G3)", res.v5_version, res.v5, "tag-blue");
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

/* ==================== Tab 3: Analytics G1 ==================== */
async function loadAnalytics() {
  const data = await fetchJson(
    `/api/analytics?version=${encodeURIComponent(state.analyticsVer)}&group=${encodeURIComponent(state.analyticsGroup)}`
  );
  state.analytics = data;

  // Populate group select once
  const sel = document.getElementById("analyticsGroupSelect");
  if (!sel.options.length) {
    sel.innerHTML = data.available_groups
      .map((g) => `<option value="${esc(g)}">${g === "overall" ? "Toàn bộ 2021–2026 (7.744)" : g === "2026" ? "Năm 2026* (chưa trọn kỳ)" : "Năm " + g}</option>`)
      .join("");
  }
  sel.value = data.group;

  document.getElementById("analyticsKaTag").textContent = `${data.version} · ${data.group}`;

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

  // v4 vs v5 highlights table
  document.getElementById("v4v5CompareTable").innerHTML = `
    <thead>
      <tr>
        <th>Chỉ tiêu / Nhãn KU</th>
        <th class="num">v4</th>
        <th class="num">v5</th>
        <th class="num">Chênh lệch</th>
        <th>Ghi chú kỹ thuật</th>
      </tr>
    </thead>
    <tbody>
      ${data.v4_vs_v5_highlights
        .map((row) => {
          const d = row.v5 - row.v4;
          const badge = d > 0 ? `<span class="tag tag-emerald">+${d}</span>` : d < 0 ? `<span class="tag tag-rose">${d}</span>` : '<span class="tag tag-slate">0</span>';
          return `
            <tr>
              <td><strong>${esc(row.label)}</strong></td>
              <td class="num">${fmtNum(row.v4)}</td>
              <td class="num"><strong>${fmtNum(row.v5)}</strong></td>
              <td class="num">${badge}</td>
              <td>${esc(row.note)}</td>
            </tr>`;
        })
        .join("")}
    </tbody>
  `;

  // Side-by-side Paper vs Group comparison (strictly separate!)
  const p = data.paper_reference;
  const g = data.group_reference;
  document.getElementById("paperCompareGrid").innerHTML = `
    <div class="compare-box paper">
      <h3>Bài báo gốc — Švábenský et al. (2020)</h3>
      <dl class="compare-kv">
        <dt>Giai đoạn</dt><dd>${esc(p.period)}</dd>
        <dt>Đầu vào</dt><dd><strong>${fmtNum(p.input_count)}</strong> write-up (${fmtNum(p.matched_articles)} có ≥1 từ khóa)</dd>
        <dt>Từ điển</dt><dd>${fmtNum(p.dictionary_size)} từ khóa (không công bố toàn bộ)</dd>
        <dt>Phép đo riêng</dt><dd>${esc(p.metric_description)}</dd>
      </dl>
      <div style="font-size:0.78rem;font-weight:700;color:#475569;margin-bottom:6px">KA nổi bật (theo tỷ trọng lượt từ khóa — Hình 7)</div>
      ${p.top_ka
        .map(
          (item) => `
        <div class="bar-row" style="grid-template-columns:150px 1fr 70px;margin-bottom:5px">
          <div class="bar-name">${esc(item.name)}</div>
          <div class="bar-track"><div class="bar-fill" style="width:${(item.value / 35) * 100}%;background:#64748b"></div></div>
          <div class="bar-num"><strong>${item.value}%</strong></div>
        </div>`
        )
        .join("")}
      <div class="card-foot-note">KU Cryptography: <strong>${p.crypto_ku_pct}%</strong> (tỷ trọng lượt từ khóa chuẩn hóa, Bảng 3).</div>
    </div>

    <div class="compare-box group">
      <h3>Nhóm 9 — Corpus mới (v4 thăm dò)</h3>
      <dl class="compare-kv">
        <dt>Giai đoạn</dt><dd>${esc(g.period)}</dd>
        <dt>Đầu vào</dt><dd><strong>${fmtNum(g.input_count)}</strong> ứng viên ưu tiên (${fmtNum(g.matched_articles)} có ≥1 KU v4)</dd>
        <dt>Từ điển + Luật</dt><dd>${g.dictionary_size} từ/cụm từ + ${g.context_rules} luật ngữ cảnh (đa nhãn)</dd>
        <dt>Phép đo riêng</dt><dd>${esc(g.metric_description)}</dd>
      </dl>
      <div style="font-size:0.78rem;font-weight:700;color:#1d4ed8;margin-bottom:6px">KA nổi bật (theo % bài mang nhãn v4 / 7.744)</div>
      ${g.top_ka
        .map(
          (item) => `
        <div class="bar-row" style="grid-template-columns:150px 1fr 115px;margin-bottom:5px">
          <div class="bar-name">${esc(item.name)}</div>
          <div class="bar-track"><div class="bar-fill" style="width:${(item.value / 35) * 100}%;background:${kaColor(item.name)}"></div></div>
          <div class="bar-num"><strong>${item.value}%</strong> (${fmtNum(item.count)})</div>
        </div>`
        )
        .join("")}
      <div class="card-foot-note">KU Cryptography: <strong>${g.crypto_ku_pct}%</strong> (${fmtNum(g.crypto_ku_count)}/7.744 bài) — <em>không trừ với 14,9% của bài báo!</em></div>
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

  // Gridlines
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

  // Vertical shaded region for 2026 incomplete year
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

/* ==================== Tab 4: Corpus Explorer ==================== */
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
            ${r.changed_in_v5 ? '<span class="tag tag-amber" style="margin-left:4px">Δ v5</span>' : ""}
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
  if (r.v5_change) {
    const ch = r.v5_change;
    changeHtml = `
      <div class="notice-banner success" style="margin-bottom:14px">
        <div class="notice-icon">Δ</div>
        <div>
          <strong>Thay đổi nhãn từ v4 → v5</strong><br/>
          ${ch.added_ku.length ? `Thêm KU: ${renderKuBadges(ch.added_ku, {}, "added")}<br/>` : ""}
          ${ch.removed_ku.length ? `Loại KU: ${renderKuBadges(ch.removed_ku, {}, "removed")}<br/>` : ""}
          OSINT: ${ch.v4_osint ? "1" : "0"} → ${ch.v5_osint ? "1" : "0"}
        </div>
      </div>`;
  }

  let g3Html = "";
  if (data.g3_review) {
    const g3 = data.g3_review;
    g3Html = `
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
        <strong>Kết quả v4 (mốc)</strong>
        <div style="margin:8px 0">${renderKuBadges(r.v4.ku)}</div>
        <div style="font-size:0.76rem;color:#64748b;margin-bottom:5px">OSINT: <strong>${r.v4.osint ? "Có" : "Không"}</strong></div>
        <div class="signal-pills">
          ${r.v4.signals.map((s) => `<span class="sig-pill ${s.startsWith("rule:") ? "rule" : "term"}">${esc(s)}</span>`).join("") || '<span class="tag tag-slate">Không có tín hiệu</span>'}
        </div>
      </div>
      <div class="signal-item">
        <strong>Kết quả v5 (cải tiến)</strong>
        <div style="margin:8px 0">${renderKuBadges(r.v5.ku)}</div>
        <div style="font-size:0.76rem;color:#64748b;margin-bottom:5px">OSINT: <strong>${r.v5.osint ? "Có" : "Không"}</strong></div>
        <div class="signal-pills">
          ${r.v5.signals.map((s) => `<span class="sig-pill ${s.startsWith("rule:") ? "rule" : "term"}">${esc(s)}</span>`).join("") || '<span class="tag tag-slate">Không có tín hiệu</span>'}
        </div>
      </div>
    </div>
    ${g3Html}
    <div class="card-foot-note"><em>Ghi chú liêm chính: Toàn văn write-up gốc được giữ cục bộ ngoài Git và không hiển thị trong công cụ demo công khai.</em></div>
  `;
  document.getElementById("detailModal").classList.remove("hidden");
}

/* ==================== Tab 5: Validation G2 & G3 ==================== */
async function loadG2() {
  const data = await fetchJson("/api/validation/g2");
  state.g2 = data;

  document.getElementById("g2Notice").innerHTML = `
    <div class="notice-icon">i</div>
    <div><strong>Lưu ý G2 (In-sample Development Set):</strong> ${esc(data.metadata.status_note)}</div>
  `;

  const mAll = data.all_metrics;
  const mFull = data.full_enough_metrics;
  document.getElementById("g2Kpis").innerHTML = `
    <div class="kpi-card accent-blue">
      <div class="kpi-label">Khớp đúng tập KU (100 case)</div>
      <div class="kpi-value">${mAll.exact_ku}/100 (${mAll.exact_ku_pct}%)</div>
      <div class="kpi-sub">Khớp tập KA: ${mAll.exact_ka}/100 · In-sample</div>
    </div>
    <div class="kpi-card accent-emerald">
      <div class="kpi-label">Chỉ 83 case full_enough</div>
      <div class="kpi-value">${mFull.exact_ku}/${mFull.n} (${mFull.exact_ku_pct}%)</div>
      <div class="kpi-sub">Khớp tập KA: ${mFull.exact_ka}/${mFull.n} (${mFull.exact_ka_pct}%)</div>
    </div>
    <div class="kpi-card accent-violet">
      <div class="kpi-label">TP / FP / FN (tham khảo)</div>
      <div class="kpi-value">${mAll.tp} / ${mAll.fp} / ${mAll.fn}</div>
      <div class="kpi-sub">Micro P/R/F1: ${mAll.micro_precision} / ${mAll.micro_recall} / ${mAll.micro_f1}</div>
    </div>
    <div class="kpi-card accent-amber">
      <div class="kpi-label">Đồng thuận cờ OSINT</div>
      <div class="kpi-value">${mAll.osint_agree}/100</div>
      <div class="kpi-sub">Tag: ${esc(data.metadata.review_tag)}</div>
    </div>
  `;

  renderG2Table();
}

function renderG2Table() {
  if (!state.g2) return;
  const qFilter = document.getElementById("g2QualityFilter").value;
  const rows = state.g2.cases.filter((c) => {
    if (state.g2MismatchOnly && c.exact_ku_match) return false;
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
        <th>V4 dự đoán (KU)</th>
        <th>Kết quả</th>
      </tr>
    </thead>
    <tbody>
      ${rows
        .map(
          (c) => `
        <tr class="${c.exact_ku_match ? "" : "row-mismatch"}">
          <td>#${c.case}</td>
          <td><strong>${esc(c.id)}</strong></td>
          <td>${c.year}</td>
          <td><code>${esc(c.text_quality)}</code></td>
          <td>${renderKuBadges(c.user_ku)}</td>
          <td>${renderKuBadges(c.v4_ku)}</td>
          <td>
            ${
              c.exact_ku_match
                ? '<span class="tag tag-emerald">Khớp</span>'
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
}

async function loadG3() {
  const data = await fetchJson("/api/validation/g3");
  state.g3 = data;

  document.getElementById("g3Notice").innerHTML = `
    <div class="notice-icon">!</div>
    <div><strong>Lưu ý Audit G3:</strong> ${esc(data.metadata.status_note)}</div>
  `;

  const s = data.summary;
  document.getElementById("g3Kpis").innerHTML = `
    <div class="kpi-card accent-blue">
      <div class="kpi-label">Cặp (ID, KU) chung với AI</div>
      <div class="kpi-value">${s.v4.shared_pairs} → ${s.v5.shared_pairs}</div>
      <div class="kpi-sub">Chỉ luật: ${s.v4.rule_only_pairs} → ${s.v5.rule_only_pairs} · Chỉ AI: ${s.v4.ai_only_pairs} → ${s.v5.ai_only_pairs}</div>
    </div>
    <div class="kpi-card accent-emerald">
      <div class="kpi-label">Khớp trọn tập KA (34 bài)</div>
      <div class="kpi-value">${s.v4.exact_ka}/34 → ${s.v5.exact_ka}/34</div>
      <div class="kpi-sub">Khớp trọn tập KU giữ ở ${s.v5.exact_ku}/34 (4 cùng trống)</div>
    </div>
    <div class="kpi-card accent-violet">
      <div class="kpi-label">Deployment & Maintenance</div>
      <div class="kpi-value">0 → 15 / 15</div>
      <div class="kpi-sub">V5 nhận diện đủ 15 bài có bản vá / lỗi cấu hình (in-sample)</div>
    </div>
    <div class="kpi-card accent-amber">
      <div class="kpi-label">Đồng thuận cờ OSINT</div>
      <div class="kpi-value">${s.v4.osint_agree}/34 → ${s.v5.osint_agree}/34</div>
      <div class="kpi-sub">V5 phát hiện thêm <code>teams.json</code> trong URL (cần rà ID 28789)</div>
    </div>
  `;

  // KU breakdown bars
  const maxC = Math.max(...data.ku_breakdown.map((x) => Math.max(x.v4, x.v5, x.ai)), 1);
  document.getElementById("g3KuChart").innerHTML =
    `<div class="line-legend" style="margin:0 0 10px">
      <span class="legend-item"><span class="legend-swatch" style="background:#94a3b8;height:9px"></span>v4 tự động</span>
      <span class="legend-item"><span class="legend-swatch" style="background:#2563eb;height:9px"></span>v5 cải tiến</span>
      <span class="legend-item"><span class="legend-swatch" style="background:#10b981;height:9px"></span>AI full review (tham chiếu)</span>
    </div>` +
    data.ku_breakdown
      .map(
        (k) => `
      <div class="g3-ku-row">
        <div class="bar-name" title="${esc(k.ku)}">${esc(k.ku)}</div>
        <div class="g3-bars">
          <div class="g3-bar-line"><div class="g3-bar-seg v4" style="width:${(k.v4 / maxC) * 100}%"></div><span>${k.v4}</span></div>
          <div class="g3-bar-line"><div class="g3-bar-seg v5" style="width:${(k.v5 / maxC) * 100}%"></div><span>${k.v5}</span></div>
          <div class="g3-bar-line"><div class="g3-bar-seg ai" style="width:${(k.ai / maxC) * 100}%"></div><span>${k.ai}</span></div>
        </div>
        <div class="bar-num">v4: <b>${k.v4}</b> · v5: <b style="color:#2563eb">${k.v5}</b> · AI: <b style="color:#059669">${k.ai}</b></div>
      </div>`
      )
      .join("");

  renderG3Table();
}

function renderG3Table() {
  if (!state.g3) return;
  const f = document.getElementById("g3Filter").value;
  const rows = state.g3.cases.filter((c) => {
    if (f === "improved" && !c.v5_improved) return false;
    if (f === "defense" && c.has_defense_or_patch === "no") return false;
    if (f === "osint" && !(c.ai.osint || c.v5.osint)) return false;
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
        <th>v5 (KU)</th>
        <th>AI Review (KU)</th>
      </tr>
    </thead>
    <tbody>
      ${rows
        .map((c) => {
          const isDemoCase = c.id === "39632" || c.id === "28789";
          const hl = state.g3HighlightDemo && isDemoCase ? "row-highlight" : "";
          return `
            <tr class="${hl}" data-g3-id="${esc(c.id)}">
              <td>
                <strong>#${esc(c.id)}</strong>
                ${isDemoCase ? '<div class="tag tag-amber" style="margin-top:3px">Case demo</div>' : ""}
              </td>
              <td>${c.year}</td>
              <td>
                <strong>${esc(c.theme_group)}</strong>
                <div style="font-size:0.76rem;color:#475569;margin-top:2px">${esc(c.summary_vi.slice(0, 145))}${c.summary_vi.length > 145 ? "…" : ""}</div>
              </td>
              <td><span class="tag ${c.has_defense_or_patch === "yes" ? "tag-emerald" : c.has_defense_or_patch === "partial" ? "tag-amber" : "tag-slate"}">${esc(c.has_defense_or_patch)}</span></td>
              <td>${renderKuBadges(c.v4.ku)}</td>
              <td>${renderKuBadges(c.v5.ku)}</td>
              <td>${renderKuBadges(c.ai.ku)}</td>
            </tr>`;
        })
        .join("")}
    </tbody>
  `;

  document.querySelectorAll("#g3Table tbody tr[data-g3-id]").forEach((tr) => {
    tr.addEventListener("click", () => openCorpusDetail(tr.dataset.g3Id));
  });
}

/* ==================== Tab 6: G4 Skills & Schema ==================== */
async function loadG4() {
  const data = await fetchJson("/api/skills/g4");
  state.g4 = data;
  document.getElementById("g4Disclaimer").textContent = data.disclaimer;

  document.getElementById("g4Tabs").innerHTML = data.sheets
    .map(
      (s, i) => `
      <button class="g4-tab-btn ${i === 0 ? "active" : ""}" data-g4-idx="${i}">
        <strong>Phiếu ${i + 1}: #${esc(s.id)} — ${esc(s.title)}</strong>
        <span>${s.year} · Event ${s.event_id} · ${s.skills.length} thao tác/kỹ năng</span>
      </button>`
    )
    .join("");

  document.querySelectorAll(".g4-tab-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.g4ActiveIdx = Number(btn.dataset.g4Idx);
      document.querySelectorAll(".g4-tab-btn").forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      renderG4Sheet();
    });
  });

  renderG4Sheet();
}

function renderG4Sheet() {
  const s = state.g4.sheets[state.g4ActiveIdx];
  document.getElementById("g4Content").innerHTML = `
    <div class="signal-item" style="margin-bottom:14px">
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px">
        <h3 style="margin:0">#${esc(s.id)} — ${esc(s.title)}</h3>
        <span class="tag tag-violet">${s.year} · ${esc(s.format)} · Event ${s.event_id}</span>
      </div>
      <p style="margin:8px 0 10px;color:#334155">${esc(s.summary)}</p>
      <div style="font-size:0.75rem;font-weight:700;color:#64748b;margin-bottom:6px">KIẾN THỨC NỀN LIÊN QUAN (KA → KU)</div>
      <div style="display:flex;flex-wrap:wrap;gap:6px">
        ${s.knowledge_base
          .map(
            (kb) =>
              `<span class="ku-badge" style="border-left-color:${kaColor(kb.ka)}" title="${esc(kb.note)}">${esc(kb.ka)} → <strong>${esc(kb.ku)}</strong></span>`
          )
          .join("")}
      </div>
    </div>

    <div class="table-wrap">
      <table class="data-table">
        <thead>
          <tr>
            <th style="width:26%">Thao tác / Kỹ năng quan sát được</th>
            <th style="width:37%">Bằng chứng ngắn trong write-up</th>
            <th style="width:37%">Tiêu chí quan sát & đánh giá</th>
          </tr>
        </thead>
        <tbody>
          ${s.skills
            .map(
              (sk) => `
            <tr>
              <td><strong>${esc(sk.skill)}</strong></td>
              <td>${esc(sk.evidence)}</td>
              <td>${esc(sk.criteria)}</td>
            </tr>`
            )
            .join("")}
        </tbody>
      </table>
    </div>
    <div class="card-foot-note">
      <strong>Tiêu chí đánh giá tổng hợp:</strong> ${esc(s.assessment)}<br/>
      <strong>Giới hạn:</strong> ${esc(s.limits)}
    </div>
  `;
}

async function loadSchema() {
  const data = await fetchJson("/api/schema");
  state.schema = data;
  document.getElementById("schemaDesc").textContent = `${data.total_ka} KA / ${data.total_ku} KU · ${data.base_terms} từ nền + ${data.v4_rules} luật ngữ cảnh (v4) / ${data.v5_rules} luật (v5). ${data.osint_convention}`;
  renderSchemaGrid("");
}

function renderSchemaGrid(query) {
  if (!state.schema) return;
  const q = query.trim().toLowerCase();
  const html = state.schema.areas
    .map((area) => {
      const kus = area.kus.filter((ku) => {
        if (!q) return true;
        const text = [area.name, area.vi, ku.name, ...ku.base_keywords, ...ku.extra_terms].join(" ").toLowerCase();
        return text.includes(q);
      });
      if (!kus.length) return "";
      return `
        <div class="ka-card" style="border-top:4px solid ${area.color}">
          <div class="ka-card-head">
            <div>
              <strong>${esc(area.name)}</strong>
              <div style="font-size:0.76rem;color:#64748b">${esc(area.vi)} · ${area.ku_count} KU</div>
            </div>
            ${area.rule_gated_ka ? '<span class="tag tag-amber">Rule-gated KA</span>' : '<span class="tag tag-blue">Term + Rule</span>'}
          </div>
          ${kus
            .map(
              (ku) => `
            <div class="ku-row-card">
              <div class="ku-row-head">
                <span>${esc(ku.name)}</span>
                <span class="tag ${ku.v4_articles ? "tag-emerald" : "tag-slate"}">v4: ${fmtNum(ku.v4_articles)} · v5: ${fmtNum(ku.v5_articles)}</span>
              </div>
              <div class="ku-kw-list">
                ${ku.base_keywords.slice(0, 8).map((kw) => `<span class="kw-chip">${esc(kw)}</span>`).join("")}
                ${ku.v5_rules_count ? `<span class="tag tag-violet">${ku.v5_rules_count} luật ngữ cảnh</span>` : ""}
              </div>
            </div>`
            )
            .join("")}
        </div>`;
    })
    .join("");
  document.getElementById("schemaGrid").innerHTML = html || '<div class="card-foot-note">Không tìm thấy KU/từ khóa phù hợp.</div>';
}

/* ==================== Event Wiring ==================== */
document.addEventListener("DOMContentLoaded", () => {
  // Sidebar navigation
  document.querySelectorAll(".nav-item").forEach((btn) => {
    btn.addEventListener("click", () => switchTab(btn.dataset.tab));
  });

  // Topbar quick jump
  document.getElementById("quickClassifyBtn").addEventListener("click", () => {
    switchTab("classifier");
    if (!document.getElementById("classifyInput").value && state.overview?.demo_samples?.length) {
      document.querySelector(".sample-chip")?.click();
    }
  });

  // Overview pipeline cards jump
  document.querySelectorAll(".pipe-step").forEach((card) => {
    card.addEventListener("click", () => switchTab(card.dataset.jump, card.dataset.sub || null));
  });

  // Classifier controls
  document.getElementById("classifyInput").addEventListener("input", updateCharInfo);
  document.getElementById("runClassifyBtn").addEventListener("click", runLiveClassification);
  document.getElementById("clearClassifyBtn").addEventListener("click", () => {
    document.getElementById("classifyInput").value = "";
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
  document.getElementById("jumpTo89Btn").addEventListener("click", () => {
    document.getElementById("corpusChangedOnly").checked = true;
    document.getElementById("corpusVersion").value = "v5";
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
  document.getElementById("g2MismatchToggle").addEventListener("click", (e) => {
    state.g2MismatchOnly = !state.g2MismatchOnly;
    e.currentTarget.classList.toggle("active", state.g2MismatchOnly);
    e.currentTarget.textContent = state.g2MismatchOnly ? "Đang lọc 4 ca sai khác (Bấm để hiện tất cả)" : "Chỉ xem 4 ca sai khác";
    renderG2Table();
  });
  document.getElementById("g2QualityFilter").addEventListener("change", renderG2Table);

  document.getElementById("g3Filter").addEventListener("change", renderG3Table);
  document.getElementById("g3HighlightBtn").addEventListener("click", (e) => {
    state.g3HighlightDemo = !state.g3HighlightDemo;
    e.currentTarget.classList.toggle("active", state.g3HighlightDemo);
    renderG3Table();
  });

  // Schema search
  document.getElementById("schemaSearch").addEventListener("input", (e) => {
    renderSchemaGrid(e.target.value);
  });

  // Modals
  const detailModal = document.getElementById("detailModal");
  document.getElementById("modalCloseBtn").addEventListener("click", () => detailModal.classList.add("hidden"));
  detailModal.addEventListener("click", (e) => {
    if (e.target === detailModal) detailModal.classList.add("hidden");
  });

  const scriptModal = document.getElementById("scriptModal");
  document.getElementById("openScriptBtn").addEventListener("click", () => scriptModal.classList.remove("hidden"));
  document.getElementById("scriptCloseBtn").addEventListener("click", () => scriptModal.classList.add("hidden"));
  scriptModal.addEventListener("click", (e) => {
    if (e.target === scriptModal) scriptModal.classList.add("hidden");
  });
  document.querySelectorAll("[data-script-jump]").forEach((btn) => {
    btn.addEventListener("click", () => {
      scriptModal.classList.add("hidden");
      switchTab(btn.dataset.scriptJump, btn.dataset.scriptSub || null);
    });
  });

  loadOverview().catch((err) => {
    document.getElementById("apiStatus").innerHTML = `<span class="dot" style="background:#ef4444"></span><span>Lỗi API: ${esc(err.message)}</span>`;
  });
});

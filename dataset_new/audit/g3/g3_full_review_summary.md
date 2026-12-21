# G3 — Rà toàn bộ 34 write-up Attack–Defense và so sánh mô tả với Jeopardy

**Ngày rà:** 21/12/2026. **Phạm vi:** toàn bộ **34/34** write-up Attack–Defense trong corpus 7.744 bài (14 sự kiện; không lấy mẫu). **Trạng thái:** **AI full review theo rubric 8 KA/55 KU** (`review_status=ai_full_review_not_human_verified`), chưa qua người rà chốt; không phải nhãn chuẩn vàng, không phải kết quả kiểm định chính thức. Toàn văn chỉ đọc từ bản local `analysis_ready/writeups/`, không chép vào repo.

## 1. Cách rà và dữ liệu

- Đọc **toàn bộ** 34 tệp local (không dùng tag đề làm KU), gán `text_quality`, `language`, tóm tắt, nhóm chủ đề, KA/KU theo `KA_KU_REVIEW_GUIDE.md`, đánh dấu `has_attack` / `has_defense_or_patch`, OSINT và trích bằng chứng ngắn.
- Phân bổ năm: 2021: 10; 2022: 5; 2023: 8; 2024: 7; 2025: 3; 2026: 1. Độ dài sạch: min 216, trung vị 6.444, max 14.820 ký tự.
- Ngôn ngữ: tiếng Anh 30, tiếng Nga 3 (`29098`, `29099`, `29105`), tiếng Trung 1 (`41122`).
- Chất lượng văn bản: **26 `full_enough`**, **7 `summary_or_link`**, **1 `script_only`** (`29108`).
- 4/34 bài không gán KU vì chỉ là dòng giới thiệu/link hoặc tóm tắt quá ngắn: `28950`, `29129`, `29130`, `38256`.
- Lưu ý quy ước: bản vá/fix/cấu hình phòng thủ được mô tả trong write-up → `Software Security → Deployment and Maintenance`; tra cứu nguồn công khai `teams.json` → `Human Security → Social Engineering` + `osint_signal=yes` (theo quy ước v4 của nhóm).

## 2. Kết quả rà toàn bộ 34 bài

### 2.1. Độ phủ nhãn và chất lượng

- Có ≥1 KU: **30/34 (88,2%)**; không có KU: **4/34 (11,8%)**.
- Trung bình **3,0 KU/bài có nhãn** (2,65 KU/bài trên cả 34).
- Phân bố số KU/bài: 0 KU: 4; 1 KU: 3; 2 KU: 8; 3 KU: 9; 4 KU: 7; 5 KU: 2; 6 KU: 1.
- Độ tin cậy gán nhãn: cao 23, trung bình 5, thấp 6 (các bài low chủ yếu là summary/link hoặc thiếu chi tiết thao tác).
- `has_attack`: có 29, một phần 4, không 1. `has_defense_or_patch`: có 12, một phần 3, không 19 → **15/34 (44,1%)** có nội dung bản vá/fix/cấu hình/mitigation và được gán `Deployment and Maintenance`.
- `osint_signal=yes`: **3/34** (`39633`, `40450`, `41122` — tra cứu `teams.json` công khai).

### 2.2. KA và KU theo nhãn rà toàn bộ

**KA (đa nhãn, mẫu số 34):**

| KA | Số bài | % |
|---|---:|---:|
| Software Security | 23 | 67,6% |
| Data Security | 17 | 50,0% |
| Component Security | 10 | 29,4% |
| System Security | 9 | 26,5% |
| Human Security | 3 | 8,8% |

**KU (đa nhãn, mẫu số 34):**

| KU | Số bài | % |
|---|---:|---:|
| Implementation | 22 | 64,7% |
| Deployment and Maintenance | 15 | 44,1% |
| Cryptanalysis | 11 | 32,4% |
| Component Reverse Engineering | 10 | 29,4% |
| Access Control | 7 | 20,6% |
| Cryptography | 6 | 17,6% |
| System Access | 6 | 17,6% |
| Data Integrity and Authentication | 5 | 14,7% |
| System Control | 3 | 8,8% |
| Social Engineering | 3 | 8,8% |
| Common Systems Architecture | 1 | 2,9% |
| Digital Forensics | 1 | 2,9% |

### 2.3. Đối chiếu với nhãn v4 tự động trên cùng 34 bài (chẩn đoán)

- V4 tự động: 25/34 (73,53%) có ≥1 KU; khớp **đúng tập KU** với full review ở **7/34** bài; khớp đúng tập KA ở **11/34**.
- Tính theo KU: TP 35 / FP 16 / FN 55 (v4 so với full review, đa nhãn).
- V4 bỏ sót nhiều: `Deployment and Maintenance` 15, `Implementation` 12, `Cryptanalysis` 7, `Access Control` 6, `Data Integrity and Authentication` 4, `System Access` 4, `System Control` 2, `Component Reverse Engineering` 2.
- V4 gán thừa: `Cryptography` 5, `Network Defense` 4, `Component Reverse Engineering` 2, `Systems Administration` 2, `Common Systems Architecture` 1, `Access Control` 1, `Network Implementations` 1.
- Đây chỉ là chẩn đoán lỗi quy tắc trên 34 bài AD; **không** thay thế v4 và không phải kết quả kiểm định chính thức vì nhãn full review do AI tạo, chưa qua người rà chốt.

## 3. Khác biệt mô tả so với Jeopardy

**Cảnh báo phương pháp:** cột AD là **AI full review 34/34**; cột Jeopardy chính là **G2 100 case Jeopardy assisted review** (nhãn người rà chốt sau gợi ý LLM, mẫu ngẫu nhiên 100 ID). Đây là hai nguồn/ quy trình rà khác nhau, n=34 và n=100, không kiểm định thống kê, không suy rộng cho toàn bộ Jeopardy hay mọi CTF. Cột v4 auto Jeopardy (7.710 bài) chỉ nêu như tham chiếu cùng bộ quy tắc, không dùng để so trực tiếp với nhãn full review.

### 3.1. So sánh KA

| KA | AD full review (n=34) | % AD | Jeopardy G2 assisted (n=100) | % Jeopardy G2 |
|---|---:|---:|---:|---:|
| Software Security | 23 | 67,6% | 47 | 47,0% |
| Data Security | 17 | 50,0% | 37 | 37,0% |
| Component Security | 10 | 29,4% | 10 | 10,0% |
| System Security | 9 | 26,5% | 16 | 16,0% |
| Human Security | 3 | 8,8% | 7 | 7,0% |
| Connection Security | 0 | 0,0% | 1 | 1,0% |
| Organizational Security | 0 | 0,0% | 0 | 0,0% |
| Societal Security | 0 | 0,0% | 0 | 0,0% |

### 3.2. So sánh KU nổi bật

| KU | AD full review (n=34) | Jeopardy G2 assisted (n=100) |
|---|---:|---:|
| Implementation | 22 (64,7%) | 47 (47,0%) |
| Deployment and Maintenance | 15 (44,1%) | 0 (0,0%) |
| Cryptanalysis | 11 (32,4%) | 13 (13,0%) |
| Component Reverse Engineering | 10 (29,4%) | 10 (10,0%) |
| Access Control | 7 (20,6%) | 2 (2,0%) |
| Cryptography | 6 (17,6%) | 21 (21,0%) |
| System Access | 6 (17,6%) | 11 (11,0%) |
| Data Integrity and Authentication | 5 (14,7%) | 4 (4,0%) |
| System Control | 3 (8,8%) | 4 (4,0%) |
| Social Engineering | 3 (8,8%) | 7 (7,0%) |
| Digital Forensics | 1 (2,9%) | 15 (15,0%) |
| Network Implementations | 0 (0,0%) | 1 (1,0%) |

### 3.3. Các khác biệt quan sát được (chỉ mô tả, không kiểm định)

1. **AD có mật độ KU cao hơn trong đợt rà này:** 30/34 bài có ≥1 KU, trung bình 3,0 KU/bài có nhãn; G2 Jeopardy có 88/100 bài có ≥1 KU, trung bình 1,56 KU/bài có nhãn. AD thường mô tả chuỗi nhiều bước (khai thác + kiểm tra + vá), nên chạm nhiều KU hơn; cần thận trọng vì hai quy trình rà khác nhau.
2. **Dấu ấn “vừa tấn công vừa phòng thủ”:** 15/34 (44,1%) bài AD có bàn vá/fix/cấu hình/mitigation → `Deployment and Maintenance`; trong G2 100 Jeopardy không có bài nào mang KU này, và v4 tự động trên 7.710 Jeopardy chỉ có 2 bài (0,03%). Đây là khác biệt rõ nhất giữa hai thể thức trong dữ liệu nhóm: write-up AD thường mô tả **cả khai thác và cách vá/phòng thủ**, còn write-up Jeopardy chủ yếu mô tả các bước giải.
3. **Trọng tâm KU khác:** AD full review nổi bật `Implementation` (64,7%), `Deployment and Maintenance` (44,1%), `Cryptanalysis` (32,4%), `Component Reverse Engineering` (29,4%), `Access Control` (20,6%), `System Access` (17,6%), `Data Integrity and Authentication` (14,7%); G2 Jeopardy dẫn đầu `Implementation` (47,0%), `Cryptography` (21,0%), `Digital Forensics` (15,0%), `Cryptanalysis` (13,0%), `System Access` (11,0%), `Component Reverse Engineering` (10,0%). `Digital Forensics` thấp hơn rõ ở AD (1/34 = 2,9% so với 15/100 = 15,0% ở G2 Jeopardy) — chỉ là quan sát trong hai tập, không đại diện cho mọi AD/Jeopardy.
4. **Chất lượng và ngôn ngữ:** AD có 26/34 `full_enough` (76,5%), 7 `summary_or_link` (20,6%), 1 `script_only` (2,9%); G2 Jeopardy có 83/100 `full_enough`, 8 `summary_or_link`, 7 `unclear`, 2 `unreadable_or_blocked`. AD có 3 bài tiếng Nga và 1 bài tiếng Trung; các bài này không được dịch toàn văn trong repo.
5. **Tham chiếu cùng bộ quy tắc v4 (toàn corpus):** AD 25/34 (73,53%) có ≥1 KU so với Jeopardy 5.223/7.710 (67,74%); nhưng v4 tự động chỉ khớp đúng tập KU với full review ở 7/34 bài AD và bỏ sót hầu hết nhãn `Deployment and Maintenance`, nên không dùng con số tự động để kết luận AD “giàu kiến thức hơn” Jeopardy.

## 4. Giới hạn

- Nhãn full review do **AI rà toàn bộ 34 bài** theo rubric, **chưa qua người rà chốt**; có thể sai khác do chủ quan khi gán các KU như `Deployment and Maintenance`, `Access Control`/`System Access`, OSINT `teams.json`.
- 4/34 bài không gán KU vì chỉ có link/tóm tắt; 7/34 bài chất lượng `summary_or_link`; 1/34 `script_only`; không nên đọc là 34 bài đều có lời giải đầy đủ.
- n=34 quá nhỏ, phân bổ năm không đều, 2026 mới có 1 bài; **không kiểm định thống kê**, không kết luận khác biệt hai thể thức cho toàn bộ CTF, không kết luận xu hướng 2012–2020 vs 2021–2026.
- So sánh với Jeopardy G2 100 case có khác nguồn/nhãn; chỉ là **mô tả thăm dò**. Không dùng 34 bài AD để suy rộng cho 7.744 bài hay cho mọi Attack–Defense.
- Không chép toàn văn vào repo; bằng chứng trong CSV chỉ là trích ngắn ≤25 từ.

## 5. Tệp dẫn chứng

- [`g3_full_review_34.csv`](g3_full_review_34.csv): bảng đầy đủ 34 bài (chất lượng, ngôn ngữ, tóm tắt, theme, KA/KU, OSINT, attack/defense, bằng chứng ngắn, nhãn v4 cũ để đối chiếu).
- [`g3_qualitative_notes.csv`](g3_qualitative_notes.csv): 34/34 dòng đã điền tóm tắt/nhóm chủ đề/chất lượng/ghi chú.
- [`g3_attack_defense_table.csv`](g3_attack_defense_table.csv): bảng v4 tự động gốc (giữ để đối chiếu).
- [`g3_overview.md`](g3_overview.md): bản tóm tắt ngắn.

## Phụ lục — 34 bài đã rà

| ID | Năm | Chất lượng | Ngôn ngữ | KU (full review) | Nhóm chủ đề |
|---:|---:|---|---|---|---|
| 28789 | 2021 | `full_enough` | en | Implementation; Deployment and Maintenance | Game service logic exploitation + defense |
| 28791 | 2021 | `full_enough` | en | Implementation; Component Reverse Engineering; System Control | Binary / VM exploitation + RE |
| 28950 | 2021 | `summary_or_link` | en | — | Game service exploitation (summary/link) |
| 29098 | 2021 | `full_enough` | ru | Cryptography; Implementation; Component Reverse Engineering | Reverse engineering + SQL injection |
| 29099 | 2021 | `full_enough` | ru | Component Reverse Engineering | Reverse engineering (ONNX model) |
| 29105 | 2021 | `full_enough` | ru | Cryptanalysis; Component Reverse Engineering | Reverse engineering + brute force |
| 29106 | 2021 | `full_enough` | en | Implementation; Component Reverse Engineering; System Control; Common Systems Architecture | WebAssembly exploitation / RE |
| 29108 | 2021 | `script_only` | en | Cryptography; Cryptanalysis | Cryptography / Cryptanalysis |
| 29129 | 2021 | `summary_or_link` | en | — | Service exploitation (link only) |
| 29130 | 2021 | `summary_or_link` | en | — | Web service architecture (link only) |
| 32341 | 2022 | `summary_or_link` | en | Data Integrity and Authentication; Cryptanalysis | Auth/Hash – weak authentication secret |
| 34556 | 2022 | `full_enough` | en | Implementation; Deployment and Maintenance | Web/RCE – Emacs Org-mode macro injection |
| 34560 | 2022 | `full_enough` | en | Implementation; Deployment and Maintenance; Component Reverse Engineering | Binary/Backdoor – ELF service backdoor |
| 34561 | 2022 | `full_enough` | en | Implementation; Deployment and Maintenance | Compiler/Code injection – ALGOL60 assembly injection |
| 34565 | 2022 | `full_enough` | en | Cryptanalysis; Implementation; Deployment and Maintenance | Crypto/Protocol – Schnorr predictable PRNG |
| 37943 | 2023 | `full_enough` | en | Cryptography; Access Control; Cryptanalysis; Implementation; Deployment and Maintenance | Web/Crypto – XOR key recovery & arbitrary file read |
| 37944 | 2023 | `summary_or_link` | en | Implementation | RPC/Java – reflection & type confusion (summary) |
| 37971 | 2023 | `full_enough` | en | Implementation; Component Reverse Engineering; System Access | Binary reverse engineering & authentication bypass (pwn/rev) |
| 37974 | 2023 | `full_enough` | en | Cryptography; Cryptanalysis; Implementation; Deployment and Maintenance | RSA key-generation weakness & cryptanalysis (Fermat, Håstad) |
| 38238 | 2023 | `full_enough` | en | Data Integrity and Authentication; Access Control; Implementation | Web exploitation: custom XML parser/request smuggling + predictable post token |
| 38256 | 2023 | `summary_or_link` | en | — | Multi-backend service vulnerabilities (Magenta crypto + parser injection) — summary only |
| 40107 | 2023 | `full_enough` | en | Cryptanalysis; Deployment and Maintenance | Crypto – matrix encryption cryptanalysis |
| 40108 | 2023 | `full_enough` | en | Access Control; Implementation; Deployment and Maintenance | Web/Race condition – DB auto_increment collision |
| 38625 | 2024 | `full_enough` | en | Cryptanalysis; Implementation; Deployment and Maintenance; Component Reverse Engineering; System Access | Reverse engineering & weakened DES cryptanalysis (slide attack) |
| 39483 | 2024 | `summary_or_link` | en | Implementation | Chat service session-check flaw & format string (brief binary exploitation note) |
| 39538 | 2024 | `full_enough` | en | Implementation; Deployment and Maintenance; Component Reverse Engineering; System Control | Type-confusion exploit in custom bytecode VM (arbitrary R/W, GOT leak, function-pointer overwrite) |
| 39632 | 2024 | `full_enough` | en | Implementation; Deployment and Maintenance | Web cache poisoning / session hijacking |
| 39633 | 2024 | `full_enough` | en | Cryptography; Cryptanalysis; Component Reverse Engineering; Social Engineering | Cryptographic key weakness / WASM reverse engineering |
| 39637 | 2024 | `full_enough` | en | Cryptography; Data Integrity and Authentication; Access Control; Cryptanalysis | AES-CBC IV malleability / token forgery |
| 39694 | 2024 | `full_enough` | en | Implementation; Deployment and Maintenance; System Access | Tar argument injection / container registry privilege escalation |
| 40349 | 2025 | `full_enough` | en | Data Integrity and Authentication; Cryptanalysis; System Access | Weak JWT secret / authentication bypass |
| 40445 | 2025 | `full_enough` | en | Access Control; Implementation; Deployment and Maintenance; System Access | COBOL auth logic bypass / predictable tracking code |
| 40450 | 2025 | `full_enough` | en | Digital Forensics; Data Integrity and Authentication; Access Control; Implementation; System Access; Social Engineering | Web JWT/authorization flaws + image steganography |
| 41122 | 2026 | `full_enough` | zh | Access Control; Implementation; Deployment and Maintenance; Social Engineering | SQL/logic flaws in NekoVM service + source review |

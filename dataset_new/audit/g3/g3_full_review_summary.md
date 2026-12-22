# G3 — Audit bộ phân loại v4 trên 34 write-up Attack–Defense

**Ngày rà:** 21/12/2026. **Phạm vi:** toàn bộ **34/34** write-up Attack–Defense trong corpus 7.744 bài (14 sự kiện; không lấy mẫu). **Trạng thái:** **AI full review theo rubric 8 KA/55 KU** (`review_status=ai_full_review_not_human_verified`), chưa qua người rà chốt; không phải nhãn chuẩn vàng, không phải kết quả kiểm định chính thức. Toàn văn chỉ đọc từ bản local `analysis_ready/writeups/`, không chép vào repo.

## 1. Cách rà và dữ liệu

- Đọc **toàn bộ** 34 tệp local (không dùng tag đề làm KU), gán `text_quality`, `language`, tóm tắt, nhóm chủ đề, KA/KU theo `KA_KU_REVIEW_GUIDE.md`, đánh dấu `has_attack` / `has_defense_or_patch`, OSINT và trích bằng chứng ngắn.
- Phân bổ năm: 2021: 10; 2022: 5; 2023: 8; 2024: 7; 2025: 3; 2026: 1. Độ dài sạch: min 216, trung vị 6.444, max 14.820 ký tự.
- Ngôn ngữ: tiếng Anh 30, tiếng Nga 3 (`29098`, `29099`, `29105`), tiếng Trung 1 (`41122`).
- Chất lượng văn bản: **26 `full_enough`**, **7 `summary_or_link`**, **1 `script_only`** (`29108`).
- 4/34 bài không gán KU vì chỉ là dòng giới thiệu/link hoặc tóm tắt quá ngắn: `28950`, `29129`, `29130`, `38256`.
- Gán KU theo ngữ cảnh kiến thức, ghi dấu hiệu phòng thủ riêng. Tra cứu `teams.json` công khai được tính vào `Human Security → Social Engineering` và `osint_signal=yes` theo quy ước nhóm.

## 2. Kết quả rà toàn bộ 34 bài

### 2.1. Độ phủ nhãn và chất lượng

- Có ≥1 KU: **30/34 (88,2%)**; không có KU: **4/34 (11,8%)**.
- Trung bình **3,0 KU/bài có nhãn** (2,65 KU/bài trên cả 34).
- Phân bố số KU/bài: 0 KU: 4; 1 KU: 3; 2 KU: 8; 3 KU: 9; 4 KU: 7; 5 KU: 2; 6 KU: 1.
- Độ tin cậy gán nhãn: cao 23, trung bình 5, thấp 6 (các bài low chủ yếu là summary/link hoặc thiếu chi tiết thao tác).
- `has_attack`: có 29, một phần 4, không 1. `Deployment and Maintenance` có ở 15 bài theo AI, gồm cả lỗi cấu hình. `has_defense_or_patch` ghi nhận 12 có, 3 một phần, 19 không. Hai nhóm 15 bài chỉ trùng 14: `39632` có KU nhưng không có hành động phòng thủ; `29106` có dấu hiệu phòng thủ một phần nhưng không mang KU này.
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

## 3. Đối chiếu v4 với AI theo ID

Ghép 34 ID duy nhất với `g3_attack_defense_table.csv`. Tách nhãn theo dấu `;`, bỏ khoảng trắng và phần tử rỗng, so tập không xét thứ tự. Khớp toàn bộ đòi hỏi hai tập bằng nhau, kể cả khi cả hai rỗng.

| Chỉ số trên 34 bài | v4 tự động | AI full review |
|---|---:|---:|
| Bài có ≥1 KU | 25/34 (73,53%) | 30/34 (88,2%) |
| Tổng lượt KU | 51 | 90 |
| KU trung bình trên bài có nhãn | 2,04 | 3,00 |
| Bài có `Deployment and Maintenance` | 0 | 15 |
| Bài có `Implementation` | 10 | 22 |

Trên cùng 34 bài, v4 và AI khớp toàn bộ tập KU ở **7/34** bài (4 bài cùng trống), tập KA ở **11/34** bài. Trong 30 bài có ít nhất một bên gán KU, chỉ 3 bài khớp trọn tập. Khi giới hạn ở 26 bài `full_enough`, có 1/26 khớp tập KU và 4/26 khớp tập KA. Văn bản ngắn không giải thích hết các sai khác.

### Sai khác theo KU

Theo từng cặp (ID, KU), có **35** nhãn chung, **16** chỉ v4 và **55** chỉ AI. Nếu tạm lấy AI làm mốc thì ba cột cuối tương ứng TP/FP/FN. Mỗi bài chỉ đóng góp một lần cho mỗi KU. Bảng liệt kê 15 KU xuất hiện ở ít nhất một bên; 40 KU còn lại đều bằng 0.

| KU | v4 | AI | Chung | Chỉ v4 | Chỉ AI |
|---|---:|---:|---:|---:|---:|
| Deployment and Maintenance | 0 | 15 | 0 | 0 | 15 |
| Implementation | 10 | 22 | 10 | 0 | 12 |
| Cryptanalysis | 4 | 11 | 4 | 0 | 7 |
| Access Control | 2 | 7 | 1 | 1 | 6 |
| Data Integrity and Authentication | 1 | 5 | 1 | 0 | 4 |
| System Access | 2 | 6 | 2 | 0 | 4 |
| Component Reverse Engineering | 10 | 10 | 8 | 2 | 2 |
| Social Engineering | 1 | 3 | 1 | 0 | 2 |
| System Control | 1 | 3 | 1 | 0 | 2 |
| Cryptography | 10 | 6 | 5 | 5 | 1 |
| Network Defense | 4 | 0 | 0 | 4 | 0 |
| Systems Administration | 2 | 0 | 0 | 2 | 0 |
| Common Systems Architecture | 2 | 1 | 1 | 1 | 0 |
| Network Implementations | 1 | 0 | 0 | 1 | 0 |
| Digital Forensics | 1 | 1 | 1 | 0 | 0 |
| **Tổng** | **51** | **90** | **35** | **16** | **55** |

## 4. Trường hợp cần rà và kết quả v5 sau audit

1. **Triển khai và sửa lỗi.** Ở `28789`, AI ghi nhận lỗi logic và cách sửa, còn v4 chỉ gán `Cryptography`. Kiểm tra các đoạn mô tả trước/sau khi sửa và lỗi cấu hình. Đối chiếu thêm `39632` và `29106` để tránh dùng cờ phòng thủ thay KU.
2. **Nhãn mạng và quản trị.** Ở `40450`, chỉ v4 gán `Network Defense`. Với v5, yêu cầu bằng chứng về biện pháp bảo vệ mạng hoặc tác vụ quản trị tương ứng, thay vì suy từ việc bài nói về một dịch vụ.
3. **OSINT.** V4 và AI cùng bật tín hiệu ở `41122`; chỉ AI bật ở `39633`, `40450`. Xét hành động tra cứu thông tin đội từ nguồn công khai, không gán chỉ vì có tên tệp `teams.json`.

**V5 sau audit:** nhận diện bản vá, sửa lỗi và cấu hình triển khai; siết `Network Defense` và `Systems Administration`; xét tra cứu công khai `teams.json` trước khi lọc URL. Trên 34 bài G3, số cặp (ID, KU) chung với AI từ 35 lên 52, chỉ luật từ 16 xuống 11, chỉ AI từ 55 xuống 38. Khớp tập KA từ 11/34 lên 17/34; khớp trọn tập KU vẫn 7/34 (4 cùng trống). V5 được xây dựng sau khi xem G3 nên đây là đối chiếu in-sample với nhãn AI chưa qua người rà chốt. [Đối chiếu v4/v5](../phan_loai/v5_comparison.md).

**Rà lại ID `28789`:** v5 nhận diện truy xuất URL công khai `teams.json` và đọc dữ liệu đội, nhưng phiếu AI không đánh dấu OSINT. Giữ nguyên phiếu để người rà kiểm tra. Cả 34 phiếu đều không gán `Network Defense` hay `Systems Administration`, nên cần thêm bài có hai KU này để kiểm tra các luật mới.

## 5. Tệp dẫn chứng

- [`g3_full_review_34.csv`](g3_full_review_34.csv): bảng đầy đủ 34 bài (chất lượng, ngôn ngữ, tóm tắt, theme, KA/KU, OSINT, attack/defense, bằng chứng ngắn, nhãn v4 tự động để đối chiếu).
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

# BÁO CÁO DỰ ÁN NT140

## Phân tích kiến thức và kỹ năng an ninh mạng trong write-up Capture the Flag theo CSEC2017

**Nhóm thực hiện:** Nhóm 9 — học phần NT140.R12.ANTT<br>
**Giảng viên hướng dẫn:** Nghi Hoàng Khoa<br>
**Bài báo nền tảng:** Švábenský, Čeleda, Vykopal và Brišáková, *Cybersecurity Knowledge and Skills Taught in Capture the Flag Challenges* (2020), DOI [10.1016/j.cose.2020.102154](https://doi.org/10.1016/j.cose.2020.102154)<br>
**Ngày chốt số liệu:** 21/12/2026<br>
**Phiên bản phân loại hiện hành:** v4 (`team_rules_v4_2026-12-21`; các phiên bản cũ đã lưu trữ ngoài repo).<br>
**Trạng thái:** Đã có dữ liệu 2021–2026, phương pháp phân loại v4, bảng G1 theo năm, đối chiếu v4 với nhãn G2 100 case (in-sample), tập mù mới 100 case với nhãn AI tham chiếu, G3 định tính 7 bài và G4 3 phiếu kỹ năng. Chưa có kiểm định chính thức đầy đủ; kết quả nhãn AI chưa qua người rà chốt; không kết luận xu hướng 2012–2020 so với 2021–2026.

> **Tóm tắt một câu:** Đồ án xây dựng quy trình có thể kiểm toán để thu thập, làm sạch, phân loại write-up CTF 2021–2026 theo **8 Knowledge Areas (KA) / 55 Knowledge Units (KU)** của CSEC2017 bằng bộ quy tắc v4, đồng thời chỉ rõ độ phủ gợi ý, lỗi trên tập phát triển G2 và kết quả thăm dò trên tập mù mới 100 case so với nhãn AI tham chiếu.

---

## 1. Bối cảnh và vấn đề

Capture the Flag (CTF) là hình thức thực hành an ninh mạng phổ biến. Write-up CTF mô tả cách giải thử thách, nhưng tên loại đề *Web, Pwn, Crypto, Rev, Forensics, Misc* **không phải** đơn vị kiến thức trong chương trình đào tạo.

Bài báo nền tảng khảo sát **15.963 write-up** trên CTFtime giai đoạn **01/01/2012–09/10/2020**, ánh xạ nội dung vào **8 KA/55 KU** của CSEC2017 bằng **1.623 từ khóa**, phân tích phân bố chung (RQ1), hai thể thức Jeopardy/Attack–Defense (RQ2) và theo năm (RQ3). Theo công bố của bài báo, *Data Security* và *Connection Security* là các KA nổi bật, *Cryptography* đứng đầu cấp KU; chỉ **8.688/15.963** bài có ít nhất một từ khóa khớp. Việc một chủ đề được nhắc trong write-up **không tự chứng minh người học đã đạt kỹ năng**.

**Vấn đề của đồ án:**

1. Dữ liệu bài báo dừng ở 2020; cần mô tả write-up giai đoạn **2021–2026**.
2. Không có toàn văn và bộ 1.623 từ khóa gốc trong repo nên **không thể chạy lại đúng pipeline bài báo**.
3. Đếm từ khóa rời rạc dễ sai do từ đa nghĩa, phủ định, văn bản thiếu hoặc quy ước mở rộng: **độ phủ gợi ý không phải độ đúng**.
4. Cần quy trình phân loại + đối chiếu có thể giải thích, ghi rõ giới hạn và không suy diễn quá dữ liệu.

## 2. Khoảng trống và câu hỏi nghiên cứu

| Mã | Khoảng trống / câu hỏi | Trạng thái hiện nay |
|---|---|---|
| **G1** | Phân bố KA/KU trong write-up 2021–2026 ra sao? Có thay đổi so với 2012–2020 không? | Đã có bảng/biểu đồ **v4 thăm dò** theo năm; chưa kết luận tăng/giảm hai giai đoạn vì thiếu toàn văn/từ điển cũ để chạy cùng pipeline và nhãn chưa kiểm định chính thức. |
| **G2** | Nhãn KA/KU có đúng nghĩa không; sai kiểu gì? | Đã có v4, G2 100 case **tập phát triển** (in-sample 96/100 khớp đúng tập KU) và **tập mù mới 100 case** đối chiếu nhãn AI tham chiếu (**36/100 = 36,0%** khớp đúng tập KU; 75/100 = 75,0% nếu chấp nhận lệch 1 KU). Nhãn AI chưa được người rà chốt; chưa phải kiểm định chính thức. |
| **G3** | Jeopardy và Attack–Defense khác nhau thế nào? | Tập 7.744 chỉ có **34 Attack–Defense**; đã có thống kê tự động v4 và **7 ghi chú định tính** minh họa (không đại diện). Chỉ mô tả, không khẳng định khác biệt thống kê. |
| **G4** | Có thể quan sát thao tác/kỹ năng nào từ write-up? | Đã có **3 phiếu kỹ năng** minh họa (`37971`, `38238`, `40450`) phân biệt kiến thức nền với thao tác/kỹ năng quan sát được, kèm bằng chứng ngắn, tiêu chí và giới hạn. |

## 3. Phương pháp và kết quả theo ba giai đoạn

### 3.1. Giai đoạn 1 — Tái hiện bài báo 2012–2020

- Có log `dataset_new/audit/tai_hien/analysis_output_64bit.txt` và báo cáo chi tiết `BAO_CAO_TAI_HIEN_2012_2020.md`: **14.383 write-up** (14.301 Jeopardy / 82 Attack–Defense), bộ từ khóa tái hiện **1.162 từ**, **143.504 lượt khớp**, **9.590 bài (66,68%)** có ≥1 từ khóa, **466/1.162 từ** xuất hiện ít nhất một lần.
- Đối chiếu bài báo: ít hơn 1.580 bài và 461 từ khóa; RQ1/RQ3 tương đồng định tính, RQ2 khác (p = 0,0534 so với p = 0,02 của bài báo).
- **Giới hạn kiểm chứng:** chưa có danh sách ID 14.383, snapshot bộ 1.162 từ, mã tải/làm sạch và môi trường chạy trong repo; không gọi là chạy lại đúng pipeline gốc và **không trộn** số liệu này với tập 2021–2026.

### 3.2. Giai đoạn 2 — Dataset 2021–2026, kiểm toán và bộ phân loại v4

#### a) Dữ liệu mới 2021–2026

- Thu thập theo CTFtime, ngưỡng ID ≥25000 (ID không phải năm; năm/thể thức lấy từ metadata sự kiện); tải văn bản bằng `download_full_text.py`, lưu metadata + hash, không ghi đè bản gốc.
- `audit_corpus.py` phát hiện và loại đoạn rác `ctftimecanary` **trong bản dẫn xuất**, giữ nguyên bản tải về; không thực thi nội dung.

| Chỉ tiêu | Số lượng | Ý nghĩa / giới hạn |
|---|---:|---|
| URL đã xử lý | **14.713** | Không phải toàn bộ write-up CTFtime có thể có |
| Có tệp văn bản (`ok`) | **11.836** | Có chữ lưu về; có thể còn tóm tắt/script-only/liên dẫn |
| `no_full_text` / ngoài khoảng năm / HTTP 404 | **2.004 / 832 / 41** | Trạng thái tải/metadata |
| Tệp `ok` chứa `ctftimecanary` đã nhận biết | **11.782/11.836** | Bỏ ở bản dẫn xuất; bản gốc giữ nguyên |
| Ứng viên thô sau kiểm toán | **7.746** | Đã đọc mẫu loại thêm 2 ID không phải lời giải |
| **Đầu vào corpus v1 đã chốt** | **7.744** | **7.710 Jeopardy / 34 Attack–Defense / 624 sự kiện** |

Phân bố theo năm của 7.744 tệp ưu tiên: 2021: **3.450**; 2022: **1.450**; 2023: **1.413**; 2024: **794**; 2025: **419**; 2026: **218** (2026 chưa trọn kỳ).

- **Khóa phiên bản:** `audit/du_lieu/corpus_sha256_manifest_v1.csv` ghi SHA-256 từng tệp trong 7.744 bản dẫn xuất (7.603 hash khác nhau → **141 tệp trùng nội dung**). Toàn văn chỉ lưu cục bộ, **không push lên GitHub**.

#### b) Phương pháp phân loại v4

- **Khung CSEC2017:** 8 KA/55 KU; `KA_KU_DEFINITIONS.md` định nghĩa tham khảo, `KA_KU_REVIEW_GUIDE.md` hướng dẫn nhận diện và các cặp dễ nhầm.
- **v0:** từ điển nhóm **254 từ/cụm từ**; kết quả 2.906/7.744 bài khớp ≥1 từ (37,53%) — chỉ là độ phủ từ khóa.
- **v4 hiện hành (`classify_all_v4.py`, `team_rules_v4_2026-12-21`):** giữ từ điển v0 + **62 luật ngữ cảnh** (bộ lọc trang HTML rỗng; OSINT theo ngữ cảnh; luật Implementation web/pwn, Component Reverse Engineering bảng cấu trúc/gadget, System Access, Access Control, Cryptography/Cryptanalysis, Digital Forensics, Data Integrity and Authentication, System Control/Stack pivot, Information Storage Security, System Thinking; siết các luật từ khóa thô dễ gây dương tính giả). Cho phép **đa KU**; KA suy từ KU; **OSINT → Human Security / Social Engineering** + `osint_signal` (không tạo KU thứ 56).
- **Quy ước mở rộng của nhóm:** đọc PCAP/artifact để tìm chứng cứ → `Digital Forensics`; giải Base64/hex/đổi cơ số/ROT13 để lấy flag → `Cryptography` (nghĩa CTF nhập môn); khám phá đường dẫn/nội dung web → `Implementation` (nghĩa mở rộng). Đây không phải định nghĩa gốc CSEC2017.
- **Vai trò AI:** không dùng AI gán nhãn hàng loạt 7.744 bài. AI hỗ trợ thảo luận/soạn mã/tài liệu; trong G2 100 case, LLM gợi ý theo rubric và người rà chốt (`assisted_review_2026-12-20`); trên tập mù mới 100 case, AI được dùng làm **nguồn nhãn tham chiếu** (chưa có người rà chốt).

#### c) Kết quả phân loại v4 trên 7.744 bài (thăm dò, chưa kiểm định)

- Có ≥1 KU: **5.248/7.744 (67,77%)**; không KU: **2.496 (32,23%)**; OSINT: **417 bài (5,38%)**.
- Theo thể thức: Jeopardy **5.223/7.710 (67,74%)**; Attack–Defense **25/34 (73,53%)**.
- Theo năm: xem mục 3.3.

**8 KA (đa nhãn, mẫu số 7.744):**

| KA | Số bài có nhãn | Tỷ lệ |
|---|---:|---:|
| Data Security | 2.551 | 32,94% |
| Software Security | 2.104 | 27,17% |
| Component Security | 1.218 | 15,73% |
| System Security | 726 | 9,38% |
| Human Security | 463 | 5,98% |
| Connection Security | 142 | 1,83% |
| Organizational Security | 49 | 0,63% |
| Societal Security | 1 | 0,01% |

**Các KU có nhiều bài nhất (đa nhãn):** Implementation **2.101 (27,13%)**; Cryptography **1.648 (21,28%)**; Component Reverse Engineering **1.215 (15,69%)**; Digital Forensics **935 (12,07%)**; Cryptanalysis **553 (7,14%)**; System Control **434 (5,60%)**; Social Engineering **430 (5,55%)**; System Access **264 (3,41%)**.

Các tỷ lệ trên có mẫu số 7.744, có thể đa nhãn nên không cộng thành 100%; phản ánh từ điển/quy tắc của nhóm, **không chứng minh** tần suất thực hay độ đúng. Trên tập tái hiện 2012–2020 (14.383 bài), v4 có ≥1 KU cho **8.455 bài (58,78%)**, OSINT 570 bài — chỉ là mô tả phân bố nhãn tự động, không dùng để kết luận xu hướng hai giai đoạn.

### 3.3. G1 — Bảng thăm dò v4 theo năm sự kiện

| Năm | Bài ưu tiên | Có ≥1 KU v4 | Tỷ lệ có KU / ưu tiên | Không KU | OSINT |
|---|---:|---:|---:|---:|---:|
| 2021 | 3.450 | 2.323 | 67,33% | 1.127 | 209 |
| 2022 | 1.450 | 991 | 68,34% | 459 | 66 |
| 2023 | 1.413 | 961 | 68,01% | 452 | 57 |
| 2024 | 794 | 522 | 65,74% | 272 | 60 |
| 2025 | 419 | 287 | 68,50% | 132 | 15 |
| 2026* | 218 | 164 | 75,23% | 54 | 10 |

\* 2026 chưa trọn kỳ. Mỗi điểm là số bài ưu tiên của năm có nhãn v4 / tổng bài ưu tiên cùng năm; biến động có thể do độ phủ/lỗi quy tắc, **không phải xu hướng chủ đề đã được chứng minh**. Tỷ lệ này **không cùng phép đo** với tỷ trọng lượt khớp từ khóa chuẩn hóa của bài báo. Chi tiết: `dataset_new/audit/g1/g1_exploratory_v4.md` và `.svg`.

### 3.4. Đối chiếu G2 — tập phát triển 100 case mới (assisted review)

- **Mẫu:** 100 ID mới, seed `14020261221`, từ 7.370 ID đủ điều kiện trong corpus 7.744 (loại 374 ID đã dùng trước đó), phân bổ năm **45/19/18/10/5/3**, cả 100 Jeopardy.
- **Nhãn:** LLM gợi ý theo rubric, người rà kiểm tra/chốt, gắn `assisted_review_2026-12-20`; khóa SHA-256 `bca873e8...14f0d`.
- **Kết quả v4 in-sample (tập phát triển — v4 đã được điều chỉnh sau khi xem các case này):**

| Tập so sánh | n | Khớp đúng tập KU | Khớp đúng tập KA | TP / FP / FN | Micro P / R / F1 | OSINT đồng thuận |
|---|---:|---:|---:|---:|---:|---:|
| Tất cả 100 case | 100 | **96 (96,0%)** | 97 (97,0%) | 136 / 3 / 1 | 0,978 / 0,993 / 0,986 | 100/100 |
| 83 case `full_enough` | 83 | **80 (96,4%)** | 81 (97,6%) | 128 / 2 / 1 | 0,985 / 0,992 / 0,988 | 83/83 |

Chất lượng văn bản: 83 `full_enough`, 8 `summary_or_link`, 7 `unclear`, 2 `unreadable_or_blocked`. Người rà chốt có ≥1 KU 88/100; v4 gợi ý ≥1 KU 89/100. Bốn sai khác còn lại: `25752` (FP Implementation), `27052` (FP System Access), `36883` (FP Cryptography), `26517` (FN Access Control). Chi tiết: `dataset_new/audit/kiem_dinh/g2_assisted_100_summary.md` và `g2_assisted_100_comparison.csv`.

**Lưu ý:** 96/100 là kết quả **in-sample** trên tập đã dùng để phát triển quy tắc; không phải kết quả chính thức và không chứng minh v4 tổng quát tốt.

### 3.5. Tập mù mới 100 case — v4 so với nhãn AI tham chiếu

- **Khóa quy tắc trước khi rút mẫu:** v4 khóa tại `team_rules_v4_2026-12-21`, SHA-256 `0b3fca43...c6ecd`; thông tin khóa `dataset_new/audit/kiem_dinh/v4_blind_100/v4_blind_100_lock.txt` (bản khóa 21/12 dùng tên/version hiện hành; logic luật tương đương bản thử đã khóa 20/12, mã dự đoán không đổi).
- **Mẫu:** seed `14120261221`; rút từ **7.239 ID đủ điều kiện** sau khi loại **505 ID** đã xuất hiện trong các mẫu/phiếu trước; phân bổ năm **45/19/18/10/5/3**; **100/100 Jeopardy**; không dùng dự đoán classifier để chọn mẫu.
- **Nhãn AI:** 100 case được AI rà theo rubric trong 10 batch riêng, **không xem trước dự đoán v4**; nhãn AI **chưa qua người rà kiểm tra/chốt**, lưu tại `v4_blind_100_ai_labels.csv`. Chất lượng theo AI: 83 `full_enough`, 15 `summary_or_link`, 1 `unclear`, 1 `unreadable_or_blocked`. AI gán ≥1 KU cho 88/100 case; v4 gợi ý ≥1 KU cho 58/100 case.

| Tập so sánh | n | Khớp đúng tập KU | Khớp đúng tập KA | TP / FP / FN | Micro P / R / F1 | OSINT đồng thuận |
|---|---:|---:|---:|---:|---:|---:|
| Tất cả 100 case | 100 | **36 (36,0%)** | 44 (44,0%) | **55 / 29 / 71** | **0,655 / 0,437 / 0,524** | 94/100 |
| 83 case AI đánh `full_enough` | 83 | **26 (31,3%)** | 33 (39,8%) | **51 / 27 / 64** | **0,654 / 0,443 / 0,528** | 77/83 |

- **Mức “gần đúng”:** 39/100 case lệch đúng 1 KU; cộng với 36 case khớp tuyệt đối → **75/100 (75,0%)** khớp hoặc lệch 1 KU. Có ít nhất một KU trùng (TP≥1): **48/100 (48,0%)**; Jaccard trung bình 0,463.
- **Lỗi nổi bật (v4 thiếu so với AI):** Cryptanalysis 15, Implementation 15, Digital Forensics 7, Cryptography 6, System Control 6, Social Engineering 6, Component Reverse Engineering 5, System Access 5. **V4 gán thừa:** Cryptography 10, Component Reverse Engineering 4, Digital Forensics 4, System Control 3.
- **Ý nghĩa:** v4 đã khóa đạt 36,0% khớp tuyệt đối trên tập mù mới (so với 96,0% in-sample ở G2), cho thấy mức 96% không tổng quát hóa ra ngoài tập phát triển và v4 cần cải thiện độ phủ/độ chính xác nếu có thời gian. Đây là **nhãn AI tham chiếu**, không phải kết quả chính thức; không tiếp tục tinh chỉnh v4 trên chính tập này rồi vẫn gọi là tập mù. Chi tiết: `dataset_new/audit/kiem_dinh/v4_blind_100/v4_blind_100_ai_vs_v4_summary.md`.

## 4. G3 — Attack–Defense định tính

- Tập 7.744 có **34 bài Attack–Defense** thuộc 14 sự kiện; thống kê tự động v4: **25/34 (73,53%)** có ≥1 KU, OSINT 1; phân bố năm 2021–2026: 10/5/8/7/3/1.
- Đã điền **7/34 dòng** `dataset_new/audit/g3/g3_qualitative_notes.csv` cho 7 bài `solution_like` minh họa: `29098` (2021), `34556` (2022), `37971` (2023), `38238` (2023), `39483` (2024), `40450` (2025), `41122` (2026) — trải 6 năm và 7 sự kiện; 5 bài tiếng Anh, 1 bài tiếng Nga (`29098`), 1 bài tiếng Trung (`41122`).
- Mỗi ghi chú gồm tóm tắt 1 câu, nhóm chủ đề thao tác, chất lượng văn bản, ghi chú; **chỉ minh họa định tính**, không đại diện cho 34 bài Attack–Defense, không suy rộng và không kết luận khác biệt thống kê Jeopardy vs Attack–Defense.

## 5. G4 — Phiếu kỹ năng thực hành (3 ca minh họa)

Đã tạo `dataset_new/audit/g4/g4_skill_sheets.md` cho 3 write-up Attack–Defense:

- `37971` (2023, tic-tac-toe): sửa ELF header/hex, đọc binary bằng Ghidra, patch anti-debug `ptrace`, đọc bug so sánh mật khẩu, viết script brute-force 2 ký tự + lệnh ẩn `trollolo`.
- `38238` (2023, Django Bells): đọc source Python/Django, phân tích custom XML parser, smuggling request qua `/read`, phát hiện lỗi thứ tự tham số sinh token, viết script khai thác web.
- `40450` (2025, Birthdaygram): đọc source Flask, nhận diện JWT secret mặc định, tạo JWT giả danh, khai thác lỗi phân quyền ảnh/bình luận/profile, base64 decode + `zsteg` lấy flag, viết script tự động.

Mỗi phiếu phân biệt **kiến thức nền (KA/KU gợi ý)** với **thao tác/kỹ năng quan sát được**, ghi bằng chứng ngắn, tiêu chí đánh giá và giới hạn. Đây là minh họa từ 3 write-up tự thuật; **không đo hiệu quả học tập** và không suy rộng cho toàn corpus.

## 6. Hạn chế và liêm chính học thuật

1. **Không có nhãn chuẩn vàng cho toàn tập:** v4 là bộ quy tắc thăm dò, chưa kiểm định chính thức; 67,77% là **độ phủ gợi ý**, không phải độ đúng.
2. **G2 100 case là tập phát triển:** 96/100 là in-sample; không suy rộng. Tập mù mới 100 case có nhãn **AI tham chiếu**, chưa qua người rà chốt, nên 36,0%/75,0% chỉ là đối chiếu thăm dò v4 ↔ AI, không phải kết quả chính thức.
3. **Không kết luận xu hướng 2012–2020 vs 2021–2026:** khác corpus, từ điển, đơn vị đo và thiếu dữ liệu cũ cùng pipeline.
4. **Mẫu nhỏ, lệch thể thức:** 100 case mù mới đều Jeopardy; Attack–Defense chỉ 34 bài và 7 ghi chú G3 không đại diện.
5. **Dữ liệu và bản quyền:** toàn văn write-up bên thứ ba chỉ lưu cục bộ, không đưa lên repo; không thực thi mã/lệnh trong văn bản không tin cậy.
6. **Tái hiện còn thiếu artifact gốc:** chưa có danh sách ID 14.383, snapshot từ điển 1.162 từ, mã làm sạch/môi trường; các phiên bản phân loại cũ đã lưu trữ ngoài repo.

## 7. Kết luận và việc tiếp theo

**Kết luận:** Nhóm đã có hạ tầng dữ liệu 2021–2026 được kiểm toán, bộ phân loại v4 giải thích được, kết quả G1 thăm dò, đối chiếu G2 in-sample, đối chiếu tập mù mới so với nhãn AI tham chiếu, G3 định tính 7 bài và G4 3 phiếu kỹ năng. Kết quả phân loại v4 hiện là **thước đo độ phủ và đối chiếu thăm dò**, chưa phải kết luận khoa học cuối cùng; trên tập mù mới, v4 còn bỏ sót nhiều KU (`Implementation`, `Cryptanalysis`, `Digital Forensics`, `System Control`, `Social Engineering`) và còn gán thừa `Cryptography`.

**Việc tiếp theo:** (1) nếu có thời gian, cải thiện v4 trên **tập phát triển riêng** (không tối ưu trên tập mù mới), bổ sung luật cho các KU bị bỏ sót và giảm FP Cryptography; (2) nhờ người rà chốt nhãn AI trên tập mù mới nếu muốn kết quả chắc hơn; (3) hoàn thiện hồ sơ tái hiện 2012–2020; (4) dựng slide/diễn tập demo và đồng bộ số liệu v4.

## 8. Nguồn và tệp dẫn chứng

- Báo cáo chi tiết: [`NT140.md`](NT140.md); luồng đồ án: [`dataset_new/FLOW_DO_AN.md`](dataset_new/FLOW_DO_AN.md); kế hoạch: [`dataset_new/KE_HOACH_DU_AN.md`](dataset_new/KE_HOACH_DU_AN.md); hướng dẫn demo: [`dataset_new/HUONG_DAN_DEMO.md`](dataset_new/HUONG_DAN_DEMO.md); bản đồ tệp: [`PROJECT_FILES.md`](PROJECT_FILES.md).
- Định nghĩa/ranh giới KA/KU: [`dataset_new/KA_KU_DEFINITIONS.md`](dataset_new/KA_KU_DEFINITIONS.md), [`dataset_new/KA_KU_REVIEW_GUIDE.md`](dataset_new/KA_KU_REVIEW_GUIDE.md).
- Dữ liệu: `dataset_new/audit/du_lieu/quality_report.md`, `corpus_sha256_manifest_v1.csv`, `manifest.csv`, `priority_ids.csv`.
- Phân loại v4: `dataset_new/classify_all_v4.py`, `dataset_new/audit/phan_loai/classified_all_v4.csv`, `.md`, `v4_percentages.csv`; tập cũ `dataset_new/audit/phan_loai_old/classified_old_v4.csv`.
- G1: `dataset_new/audit/g1/g1_exploratory_v4.md`, `.svg`, `g1_yearly_overview_v4.csv`, `g1_yearly_labels_v4.csv`, `g1_doi_chieu_mo_ta_bai_bao.md`, `.svg`.
- G2/tập mù: `dataset_new/audit/kiem_dinh/g2_assisted_100_locked.csv`, `g2_assisted_100_summary.md`, `g2_assisted_100_comparison.csv`, `v4_blind_100/`.
- G3/G4: `dataset_new/audit/g3/`, `dataset_new/audit/g4/g4_skill_sheets.md`.
- Tái hiện: `BAO_CAO_TAI_HIEN_2012_2020.md`, `dataset_new/audit/tai_hien/analysis_output_64bit.txt`.

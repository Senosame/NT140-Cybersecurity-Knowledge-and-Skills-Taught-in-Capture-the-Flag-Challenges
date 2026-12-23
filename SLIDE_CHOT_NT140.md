# NỘI DUNG SLIDE — TOÀN BỘ ĐỒ ÁN NT140

**Đề tài:** Phân tích kiến thức và kỹ năng an ninh mạng trong write-up Capture the Flag theo CSEC2017  
**Phiên bản chốt:** v11 (`team_rules_v11_2026-12-22`, 122 luật ngữ cảnh)  
**Ngày chốt:** 22/12/2026  
**Tài liệu nguồn:** `BAO_CAO_DU_AN.md`, `NT140.md`, `BAO_CAO_TAI_HIEN_2012_2020.md`, `dataset_new/audit/CHOT_DU_AN.md`, `dataset_new/audit/g1/`, `g3/`

---

## 0. Hướng dẫn bắt buộc cho người làm slide

### Cách trình bày đúng

- Dùng các cụm: **“khớp trọn tập KU/KA”**, **“độ phủ gợi ý”**, **“đối chiếu thăm dò với nhãn AI chưa qua người rà chốt”**.
- Mỗi slide có số liệu kết quả phải có footnote trạng thái nhãn tham chiếu.
- Ghi rõ **0/100 ID đổi nhãn giữa v9, v10, v11** khi nói về kết quả chốt.
- Ghi rõ **không suy rộng cho 7.744 bài** và **không kết luận xu hướng 2012–2020 so với 2021–2026**.
- Không hiển thị toàn văn write-up bên thứ ba; chỉ dùng bảng, biểu đồ, metadata, trích đoạn ngắn nếu được phép.

### Không được ghi trên slide

- Không gọi 34/100 hay 59,41% là “độ chính xác”.
- Không gọi 100 ID cuối là tập kiểm định chính thức.
- Không ghi “v11 cải thiện so với v9/v10 trên 100 ID cuối”.
- Không ghi 76/100 hoặc 84/100 như tỷ lệ đúng; chỉ là thống kê mô tả độ lệch ≤1 nhãn.
- Không khẳng định chủ đề tăng/giảm giữa hai giai đoạn hoặc suy rộng từ 100 case cho 7.744 bài.

### Footnote chuẩn cho slide kết quả

> Nhãn tham chiếu do AI rà soát toàn bộ, chưa qua người rà chốt (`ai_full_review_not_human_verified`). Đây là đối chiếu thăm dò, không phải độ chính xác chính thức; không suy rộng cho 7.744 bài và không kết luận xu hướng 2012–2020 so với 2021–2026.

---

# PHẦN I — MỞ ĐẦU VÀ BỐI CẢNH

## Slide 1 — Trang bìa

**Tiêu đề:** Phân tích kiến thức và kỹ năng an ninh mạng trong write-up Capture the Flag theo CSEC2017

**Nội dung:**

- Học phần NT140.R12.ANTT — Nhóm 9
- Giảng viên hướng dẫn: Nghi Hoàng Khoa
- Bài báo nền tảng: Švábenský, Čeleda, Vykopal, Brišáková (2020), *Cybersecurity Knowledge and Skills Taught in Capture the Flag Challenges*, DOI 10.1016/j.cose.2020.102154
- Ngày chốt: 22/12/2026
- Phiên bản phân loại chốt: **v11**

**Gợi ý hình:** nền tối giản về CTF/an ninh mạng; không dùng ảnh chụp write-up.

---

## Slide 2 — Tóm tắt điều hành

**Tiêu đề:** Đồ án làm gì và đạt được gì?

- Xây dựng corpus write-up CTF **2021–2026** gồm **7.744 tệp dẫn xuất** ưu tiên, từ **14.713 URL** đã xử lý.
- Ánh xạ nội dung vào **8 KA / 55 KU của CSEC2017** bằng từ điển thử nghiệm **254 từ/cụm từ** + **122 luật ngữ cảnh** ở bản chốt v11.
- Các mạch kết quả: **G1** phân bố theo năm, **G2** 100 case phát triển, **G3** audit 34 bài Attack–Defense, **tái hiện 2012–2020** từ log.
- Kết quả chốt v11 trên **100 ID cuối đã khóa**:
  - Khớp trọn tập KU: **34/100**
  - Trên 93 bài có ≥1 nhãn KU: **28/93 (30,1%)**
  - Trên 82 bài `full_enough`: **25/82**
  - TP/FP/FN: **71 / 28 / 69**; micro F1 **59,41%**
  - **0/100 ID đổi nhãn** so với v9/v10.

**Footnote:** Nhãn tham chiếu là nhãn AI chưa qua người rà chốt; kết quả chỉ là đối chiếu thăm dò.

---

## Slide 3 — Bài toán và 3 câu hỏi nghiên cứu

**Tiêu đề:** Từ write-up CTF đến khung kiến thức CSEC2017

- Write-up CTF mô tả cách giải thử thách, nhưng nhãn thể loại như *Web, Pwn, Crypto, Rev, Forensics* **không phải** đơn vị kiến thức trong chương trình đào tạo.
- Khung CSEC2017 có **8 Knowledge Area (KA)** và **55 Knowledge Unit (KU)**.
- Dữ liệu bài báo gốc dừng ở 2020; nhóm mở rộng sang write-up **2021–2026**.
- Ba câu hỏi:

| Mã | Câu hỏi |
|---|---|
| **G1** | Write-up 2021–2026 thể hiện những KA/KU nào? Có thay đổi so với 2012–2020 không? |
| **G2** | Nhãn KA/KU có đúng nghĩa không; sai kiểu gì? |
| **G3** | Bộ phân loại và nhãn tham chiếu khác nhau ở đâu trên 34 bài Attack–Defense? |

**Câu nhấn:** Phân loại chủ đề trong văn bản **không chứng minh** người học đã đạt kỹ năng.

---

## Slide 4 — Bài báo nền tảng và CSEC2017

**Tiêu đề:** Mốc tham khảo từ bài báo 2020

- Švábenský và cộng sự (2020) khảo sát **15.963 write-up** trên CTFtime, giai đoạn **01/01/2012–09/10/2020**.
- Từ bộ từ khóa **1.623 từ** thủ công theo 8 KA/55 KU, bài báo ghi nhận **8.688/15.963 bài (54,43%)** có ≥1 từ khóa.
- Bài báo dùng **tỷ trọng lượt khớp từ khóa đã chuẩn hóa (NTF)** trong từng bài, không phải tỷ lệ bài mang nhãn.
- Bộ **1.623 từ khóa gốc không được phát hành**; repo của bài báo chỉ có mã phân tích, URL và ví dụ 1 KA/1 KU.
- Nhóm không chạy lại đúng pipeline bài báo; chỉ dùng số liệu công bố làm **mốc mô tả**.

**Gợi ý hình:** sơ đồ 8 KA / 55 KU; dòng thời gian 2012–2020 và 2021–2026.

---

# PHẦN II — DỮ LIỆU VÀ PHƯƠNG PHÁP

## Slide 5 — Quy trình tổng thể của đồ án

**Tiêu đề:** Bốn giai đoạn thực hiện

1. **Tái hiện 2012–2020:** đọc log tái hiện, đối chiếu mô tả với bài báo; ghi rõ phần không kiểm chứng lại được.
2. **Thu thập & kiểm toán 2021–2026:** 14.713 URL → 11.836 tệp có chữ → kiểm toán, làm sạch → **7.744 tệp dẫn xuất ưu tiên**.
3. **Phân loại:** xây dựng từ điển v0 → v4 → v7 → v9 → v10 → **v11**; gán đa KU, KA suy từ KU, OSINT → Human Security / Social Engineering.
4. **Đánh giá & chốt:** G1 thăm dò; G2/G3; khóa v11 → đối chiếu một lần trên **100 ID cuối** → chốt hồ sơ.

**Nguyên tắc xuyên suốt:**

- Không sửa corpus đã chốt; mọi thay đổi phải tạo phiên bản mới.
- Không đánh đồng độ phủ với độ đúng.
- Không đưa toàn văn write-up lên GitHub; không thực thi mã trong write-up không tin cậy.

**Gợi ý hình:** sơ đồ 4 khối ngang, mũi tên từ dữ liệu → phương pháp → kết quả → giới hạn.

---

## Slide 6 — Giai đoạn 1: Tái hiện 2012–2020

**Tiêu đề:** Tái hiện bài báo từ log 2012–2020

**Nguồn:** file log `analysis_output_64bit.txt` (UTF-16 LE, 1.045 dòng, SHA-256 `c05f07b3...a66d2`); mã tham chiếu `dataset/src/writeup_analyzer.py`.

| Chỉ tiêu | Bài báo gốc | Bản tái hiện (theo log) |
|---|---:|---:|
| Giai đoạn | 01/2012–09/10/2020 | 2012–2020 |
| Số write-up | **15.963** (15.879 J / 84 AD) | **14.383** (14.301 J / 82 AD) |
| Số từ khóa | **1.623** | **1.162** |
| Từ khóa xuất hiện | 611 (37,65%) | 466 (40,10%) |
| Tổng lượt khớp | 232.160 (~14,5/bài) | 143.504 (9,98/bài) |
| Bài có ≥1 từ khóa | 8.688 (54,43%) | **9.590 (66,68%)** |

**Giới hạn kiểm chứng:** log không có danh sách 14.383 ID, không có snapshot bộ 1.162 từ khóa, không có mã tải/làm sạch/môi trường chạy → chỉ gọi là **“theo log tái hiện”**, không gọi là chạy lại đúng pipeline gốc.

**Gợi ý hình:** bảng so sánh hai cột; ghi chú “thiếu artifact kiểm chứng” bằng màu cảnh báo.

---

## Slide 7 — Kết quả tái hiện và đối chiếu bài báo

**Tiêu đề:** Ba câu hỏi RQ của bài báo trong log tái hiện

**RQ1 — Phân bố KA/KU toàn tập (NTF):**

- Data Security **34,00%** (hạng 1); Connection Security **23,35%** (hạng 2).
- Cryptography **20,83%** là KU đứng đầu; Implementation 13,21%.
- 55/55 KU có giá trị NTF dương.

**RQ2 — Jeopardy vs Attack–Defense:**

- Attack–Defense có mật độ khớp/bài cao hơn: **15,55 so với 9,95**.
- Mann–Whitney U = 1.243,0; **p = 0,0534** — không đạt ngưỡng 0,05 trong lần chạy này.
- Attack–Defense chỉ có **82 bài** (60 bài có từ khóa) → mẫu nhỏ.

**RQ3 — Theo năm:**

- KU: χ² = **37,61**; p = **8,88×10⁻⁶** (khác biệt theo năm trong log).
- KA: χ² = 0,134; p ≈ 0,999999 (không khác biệt theo năm trong log).

**Giới hạn:** corpus ít hơn 1.580 bài, bộ từ khóa ít hơn 461 từ so với bài báo → **không trừ hai bên để kết luận xu hướng chủ đề**, không trộn với dataset 2021–2026.

---

## Slide 8 — Giai đoạn 2: Thu thập dữ liệu 2021–2026

**Tiêu đề:** Từ 14.713 URL đến 7.744 tệp dẫn xuất

| Chỉ tiêu | Số lượng |
|---|---:|
| URL write-up đã xử lý | **14.713** |
| Tệp có văn bản tải về (`ok`) | **11.836** |
| Không lấy được toàn văn (`no_full_text`) | 2.004 |
| Ngoài khoảng năm / HTTP 404 | 832 / 41 |
| Ứng viên thô sau kiểm toán | 7.746 |
| Loại thêm sau đọc mẫu | 2 |
| **Corpus dẫn xuất chốt** | **7.744** |
| — Jeopardy / Attack–Defense | **7.710 / 34** |
| — Số sự kiện | 624 |
| — Tệp trùng nội dung (SHA-256) | 141 (7.603 hash khác nhau) |

**Phân bố theo năm:** 2021: 3.450 · 2022: 1.450 · 2023: 1.413 · 2024: 794 · 2025: 419 · 2026: 218 (2026 chưa trọn kỳ).

**Ghi chú:** `ok` chỉ xác nhận có văn bản lưu trên đĩa, không chứng minh bài có lời giải đầy đủ; corpus vẫn là **tập ứng viên ưu tiên**.

**Gợi ý hình:** biểu đồ phễu 14.713 → 11.836 → 7.744; cột phân bố theo năm.

---

## Slide 9 — Kiểm toán chất lượng & an toàn dữ liệu

**Tiêu đề:** Đã làm sạch và kiểm toán những gì?

- Phát hiện **11.782/11.836** tệp chứa đoạn rác `ctftimecanary`; loại **trong bộ nhớ** khi tạo bản dẫn xuất, giữ nguyên bản gốc; **không thực thi** nội dung.
- Phân nhóm sau khi bỏ đoạn rác:

| Nhóm | Số lượng |
|---|---:|
| Dưới 40 ký tự (gồm 280 bài trống) | 840 |
| Liên kết/lời dẫn ngắn | 2.485 |
| Ngắn 40–199 ký tự cần duyệt | 765 |
| Ứng viên lời giải | 7.746 |
| Sau khi loại thêm 2 bài không phải lời giải | **7.744** |

- Kiểm tra mẫu thủ công 41 bài (phân tầng theo năm): 27/41 có bước giải rõ, 14/41 là link/tóm tắt/đề bài; **mẫu nhỏ, không suy rộng**.
- Đã tạo manifest **SHA-256 từng tệp** trong 7.744 bản dẫn xuất; bản gốc và bản dẫn xuất nằm ngoài Git.
- Bản quyền: **không push toàn văn write-up lên GitHub**; chỉ công bố mã, metadata, bảng tổng hợp.

**Gợi ý hình:** bảng phân nhóm; biểu tượng ổ khóa cho manifest/bản quyền.

---

## Slide 10 — Giai đoạn 3: Phương pháp phân loại

**Tiêu đề:** Ánh xạ write-up vào 8 KA / 55 KU

- **Từ điển v0:** 254 từ/cụm từ thử nghiệm do nhóm xây dựng theo 8 KA/55 KU.
- **Bộ phân loại v11:** từ điển v0 + từ khóa bổ sung + **122 luật ngữ cảnh** bằng regex; **32 test** hồi quy đạt.
- **Đơn vị nhãn:** mỗi bài có thể có nhiều KU; KA được suy ra từ tập KU; bài không đủ bằng chứng có thể để trống KU.
- **OSINT:** gộp vào **Human Security / Social Engineering**, không tạo KU thứ 56; vẫn lưu cờ `osint_signal`.
- **Quy ước mở rộng của nhóm:**
  - Đọc PCAP/artifact để tìm chứng cứ → `Digital Forensics`.
  - Giải Base64/hex/đổi cơ số/ROT13 để lấy flag → `Cryptography` (nghĩa CTF nhập môn).
  - Khám phá đường dẫn/nội dung web → `Implementation` (nghĩa mở rộng).
- **Không dùng AI để tự gán nhãn hàng loạt 7.744 bài**; AI hỗ trợ thảo luận/soạn mã/tài liệu; nhãn tham chiếu của bài đánh giá là nhãn AI được ghi trạng thái riêng.

**Gợi ý hình:** sơ đồ pipeline văn bản → token/regex → tập KU → tập KA; hộp riêng cho quy ước mở rộng.

---

## Slide 11 — Tiến hóa bộ phân loại và khóa phiên bản

**Tiêu đề:** Từ v0 đến bản chốt v11

| Phiên bản | Thay đổi chính | Kết quả thăm dò toàn corpus / ghi chú |
|---|---|---|
| **v0** | Từ điển 254 từ/cụm từ | 2.906/7.744 bài (37,53%) khớp ≥1 từ |
| **v4** | 62 luật ngữ cảnh; đa KU; OSINT → Human Security / Social Engineering | **5.248/7.744 (67,77% độ phủ)**; mốc mô tả G1 |
| **v7** | Bộ lọc dương tính giả + luật ngữ cảnh | 5.202/7.744 (67,17% độ phủ); mốc in-sample G2/G3 |
| **v9** | +24 luật ngữ cảnh (tổng 111) | 5.425/7.744 (70,05%); đổi 484 ID so với v7 |
| **v10** | +5 luật (tổng 116) | Trung gian; trên 100 ID cuối giống v9 |
| **v11** | +6 luật (tổng 122) | **Bản chốt**; quét mô tả toàn corpus **5.464/7.744 (70,56%)**; trên 100 ID cuối giống v9/v10 |

**Nguyên tắc khóa:**

- v11 được khóa bằng SHA-256 (`v11_lock.txt`) trước khi rút/đánh giá 100 ID cuối.
- Kết quả ghi khóa tại `v11_eval_result_lock.txt`.
- **Không sửa v11 sau khi xem kết quả 100 ID cuối.**

**Gợi ý hình:** timeline v0 → v4 → v7 → v9 → v10 → v11; đánh dấu v4 = mốc mô tả, v11 = bản chốt.

---

# PHẦN III — KẾT QUẢ THEO TỪNG MẠCH

## Slide 12 — G1: Phân bố theo năm (v11 thăm dò)

**Tiêu đề:** Phân bố KA/KU 2021–2026 — quét mô tả v11

- Trên 7.744 bài, v11 gợi ý ≥1 KU cho **5.464 bài (70,56% độ phủ)**; 2.280 bài không KU; **444 bài** có OSINT.
- Đây là **độ phủ gợi ý**, không phải độ đúng.

| Năm | Tổng bài ưu tiên | Có ≥1 KU (v11) | Tỷ lệ | OSINT |
|---|---:|---:|---:|---:|
| 2021 | 3.450 | 2.407 | 69,77% | 217 |
| 2022 | 1.450 | 1.027 | 70,83% | 71 |
| 2023 | 1.413 | 1.015 | 71,83% | 63 |
| 2024 | 794 | 552 | 69,52% | 67 |
| 2025 | 419 | 299 | 71,36% | 16 |
| 2026* | 218 | 164 | 75,23% | 10 |

\* 2026 chưa trọn kỳ. Nguồn: `dataset_new/audit/g1/g1_exploratory_v11.md`, `g1_yearly_overview_v11.csv`.

**Một số nhãn nổi bật (v11, đa nhãn):**

- KA: Data Security 2.748 bài (35,49%); Software Security 2.307 (29,79%); Component Security 1.143 (14,76%).
- KU: Implementation 2.302 (29,73%); Cryptography 1.596 (20,61%); Component Reverse Engineering 1.140 (14,72%); Digital Forensics 1.087 (14,04%).

**Không được làm:** không vẽ đường nối hai giai đoạn; không kết luận tăng/giảm từ bảng này.

---

## Slide 13 — G1: So sánh mô tả với bài báo

**Tiêu đề:** Hai khung mô tả — không phải cùng phép đo

| Nội dung | Bài báo gốc | Nhóm 9 (v11 thăm dò) |
|---|---|---|
| Thời gian | 2012–09/10/2020 | 2021–2026* |
| Đầu vào | 15.963 write-up | 7.744 tệp dẫn xuất ưu tiên |
| Phép đo | Tỷ trọng lượt khớp từ khóa chuẩn hóa (NTF), 1.623 từ khóa | Tỷ lệ bài ưu tiên mang nhãn v11, 254 từ nền + 122 luật, đa nhãn |
| Bài có tín hiệu chủ đề | 8.688/15.963 (54,43%) | 5.464/7.744 (70,56%) |

**KA nổi bật theo từng phép đo riêng:**

- Bài báo: Data Security 27,56%; Connection Security 19,72%; System Security 12,71%.
- Nhóm v11: Data Security 35,49%; Software Security 29,79%; Component Security 14,76%.
- Cryptography: bài báo 14,9% (NTF) — nhóm 20,61% (bài có nhãn v11).

**Câu chốt:** Khác corpus, khác từ điển/quy tắc, khác đơn vị đo → **chỉ đặt cạnh nhau để tham khảo mô tả**, không trừ hai tỷ lệ, không kết luận chủ đề tăng/giảm.

**Nguồn:** bài báo §4.1–4.3, §5.1, Hình 7, Bảng 3; `dataset_new/audit/g1/g1_doi_chieu_mo_ta_bai_bao.md`.

---

## Slide 14 — G2: Tập phát triển 100 case

**Tiêu đề:** G2 — 100 case assisted review (in-sample)

**Thiết kế:**

- 100 ID mới, seed `14020261221`, từ 7.370 ID đủ điều kiện; phân bổ năm **45/19/18/10/5/3**; cả 100 Jeopardy.
- Nhãn: LLM gợi ý theo rubric → **người rà chốt**; gắn `assisted_review_2026-12-20`.
- Chất lượng: 83 `full_enough`, 8 `summary_or_link`, 7 `unclear`, 2 `unreadable_or_blocked`.

**Kết quả v11 (và v7) trên G2:**

| Chỉ tiêu | Giá trị |
|---|---:|
| Khớp trọn tập KU | **97/100** (85/88 bài có nhãn KU) |
| Khớp trọn tập KA | 98/100 |
| TP / FP / FN | 137 / 3 / 0 |
| Micro P / R / F1 | 0,9786 / 1,0000 / 0,9892 |

**3 sai khác còn lại:**

- `26520`: gán thừa Access Control (nội dung trùng `26517` nhưng phiếu chỉ gán Access Control cho `26517` → xung đột nhãn, không thể khớp cả hai).
- `27052`: gán thừa System Access.
- `36883`: gán thừa Cryptography.

**Giới hạn:** G2 đã được dùng để điều chỉnh luật v4–v11 → **in-sample**, không phải kết quả chính thức.

---

## Slide 15 — G3: Audit 34 bài Attack–Defense

**Tiêu đề:** G3 — Đối chiếu bộ phân loại trên toàn bộ 34 bài AD

- 34/34 bài Attack–Defense (14 sự kiện); nhãn tham chiếu: **AI full review**, chưa qua người rà chốt (`ai_full_review_not_human_verified`).
- Chất lượng: 26 `full_enough`, 7 `summary_or_link`, 1 `script_only`.

**Tiến bộ của bộ phân loại (in-sample):**

| Phiên bản | Khớp trọn tập KU | Ghi chú |
|---|---:|---|
| v4 | 7/34 | 4 bài cùng trống |
| v6 | 8/34 | 4 bài cùng trống |
| **v7/v11** | **30/34** | 26/30 bài có nhãn; khớp KA 33/34 |

- v11: TP/FP/FN = 89 / 3 / 1; micro P/R/F1 = 0,9674 / 0,9889 / 0,9780.
- 4 sai khác còn lại: `28789` (thừa Social Engineering), `38238` (thiếu Access Control), `40107` và `38625` (thừa Cryptography).

**Giới hạn:** G3 đã dùng để điều chỉnh v5–v11 → **in-sample**; nhãn AI chưa qua người rà chốt; n=34, không kiểm định thống kê.

---

## Slide 16 — Ba tập phát triển: tổng hợp và bài học

**Tiêu đề:** Điều rút ra từ G2, G3 và tập chẩn đoán cũ

| Tập phát triển | Nhãn tham chiếu | n | Khớp trọn KU (tổng / có nhãn) | TP / FP / FN |
|---|---|---:|---:|---:|
| G2 | Assisted review, người rà chốt | 100 | 97/100; 85/88 | 137 / 3 / 0 |
| G3 | AI full review, chưa người rà chốt | 34 | 30/34; 26/30 | 89 / 3 / 1 |
| Tập chẩn đoán cũ | AI labels, chưa người rà chốt | 100 | 74/100; 62/88 | 110 / 30 / 16 |

**Bài học chính:**

1. Cả 3 tập đều đã tham gia điều chỉnh luật → **in-sample**; tập chẩn đoán cũ từng được gọi là tập mù ở v4 nhưng sau khi lấy lỗi để phát triển v9–v11 thì chỉ còn là dữ liệu phát triển.
2. Nhãn tham chiếu không đồng nhất: G2 có người rà chốt; G3/tập cũ/100 ID cuối là nhãn AI chưa qua người rà chốt.
3. G2 có xung đột nhãn ở cặp trùng nội dung `26517`/`26520`.
4. Khớp trọn bị cộng cả cặp rỗng–rỗng: G2 12, G3 4, tập cũ 12 → phải báo riêng “bài có ≥1 KU”.
5. Tập chẩn đoán cũ: gán thừa Cryptography 11, Digital Forensics 4, CRE 3, System Control 3; bỏ sót Social Engineering 4, Implementation 3.
6. v10–v11 thêm 11 luật nhưng **0/100 ID đổi nhãn trên 100 ID cuối** so với v9 → dừng tinh chỉnh để tránh quá khớp.

---

## Slide 17 — Từ phát triển đến bản chốt v11

**Tiêu đề:** Vì sao chọn v11 làm bản chốt?

- v11 = v9 + 5 luật v10 + 6 luật v11 = **122 luật ngữ cảnh**; giữ từ điển v0 + từ khóa bổ sung.
- Phát triển **chỉ từ G2, G3 và tập chẩn đoán cũ**; không dùng lỗi/chi tiết của 100 ID cuối để sửa luật.
- v11 được khóa bằng SHA-256 trước khi đánh giá; chỉ chạy một lần trên 100 ID cuối.
- Trên 100 ID cuối: **0/100 ID đổi nhãn** so với v9/v10 → các cải tiến trên tập phát triển không tạo thay đổi trên dữ liệu mới.
- Quyết định: **đóng băng v11**, mọi phân tích lỗi 100 ID cuối chỉ để mô tả/giới hạn, không dùng để tinh chỉnh.

**Ghi chú cho slide:** đây là bài học về **giới hạn của luật viết tay hẹp** và **quá khớp cách diễn đạt tập phát triển**, không phải câu chuyện “thêm luật là tốt hơn”.

---

# PHẦN IV — ĐÁNH GIÁ CHỐT TRÊN 100 ID CUỐI

## Slide 18 — Thiết kế đánh giá 100 ID cuối

**Tiêu đề:** Tập đánh giá cuối đã khóa

- **Mẫu:** 100 ID mới, seed `22120261222`.
- Loại 605 ID đã dùng trước đó; còn **7.139 ID đủ điều kiện** trong corpus 7.744.
- Phân bổ năm 2021–2026: **45 / 19 / 18 / 10 / 5 / 3**; cả 100 Jeopardy (34 bài AD đã nằm trong G3).
- Quy trình: khóa v11 → rút mẫu → AI rà soát toàn bộ → đối chiếu một lần.
- **Nhãn tham chiếu:** AI rà soát toàn bộ, chưa qua người rà chốt (`ai_full_review_not_human_verified`).
- Chất lượng theo phiếu AI: **82 `full_enough`, 10 `summary_or_link`, 7 `script_only`, 1 `unreadable_or_blocked`**.
- Số bài có ≥1 nhãn KU: **93/100**; 7 bài nhãn rỗng.
- Muốn có nhãn người: điền `dataset_new/audit/v9_eval/v9_eval_human_check.csv` (hiện chưa điền).

---

## Slide 19 — Kết quả chốt v11 trên 100 ID cuối

**Tiêu đề:** Kết quả đối chiếu thăm dò với nhãn AI

| Tập | n | Khớp trọn KU | Khớp trọn KA | TP / FP / FN | Micro P / R / F1 | OSINT đồng thuận |
|---|---:|---:|---:|---:|---:|---:|
| Tất cả 100 bài | 100 | **34/100** | **46/100** | 71 / 28 / 69 | 0,7172 / 0,5071 / 0,5941 | 92/100 |
| Chỉ 82 bài `full_enough` | 82 | **25/82** | **37/82** | 61 / 25 / 61 | 0,7093 / 0,5000 / 0,5865 | 75/82 |

**Nhấn mạnh:**

- Đơn vị so sánh: **tập KU/KA cấp bài** (đa nhãn).
- **0/100 ID đổi nhãn** giữa v9, v10 và v11.
- 34/100 là **khớp trọn tập KU**, không gọi là độ chính xác.

**Footnote bắt buộc:** xem mục 0.

---

## Slide 20 — Đọc kết quả cho đúng

**Tiêu đề:** 34/100 gồm những gì?

- 7 bài nhãn AI rỗng; v11 dự đoán rỗng đúng **6 bài** (6 cặp rỗng–rỗng).
- Trên **93 bài có ≥1 nhãn KU**:
  - Khớp trọn KU: **28/93 (30,1%)**
  - Khớp trọn KA: **40/93 (43,0%)**
- Theo số nhãn KU tham chiếu:

| Số KU tham chiếu | Số bài | Khớp trọn KU |
|---|---:|---:|
| 1 KU | 54 | **22 (40,7%)** |
| 2 KU | 31 | 6 |
| 3 KU | 8 | 0 |

- **Lệch đúng 1 KU:** 42/100 (thiếu 33, thừa 9); **lệch đúng 1 KA:** 38/100 (thiếu 31, thừa 7) — chỉ mô tả độ lệch, không phải tiêu chí đạt.
- Nếu chỉ mô tả “lệch ≤1 nhãn”: KU 76/100, KA 84/100 (không dùng làm tỷ lệ đúng).

**Câu nhấn:** Khớp trọn thấp chủ yếu do khó tái tạo **đầy đủ tập nhiều KU** trên một bài.

---

## Slide 21 — Phân tích lỗi còn lại

**Tiêu đề:** Lỗi nằm ở đâu?

**Trên tập chẩn đoán cũ (100 bài):**

- Gán thừa: **Cryptography 11**, Digital Forensics 4, Component Reverse Engineering 3, System Control 3, Network Implementations 2, Cryptanalysis 2.
- Bỏ sót: **Social Engineering 4**, Implementation 3, Cryptography 2, System Control 2.

**Trên 54 bài có đúng 1 KU tham chiếu ở 100 ID cuối:**

- 22 bài khớp trọn; 23 bài bỏ sót hoàn toàn (18 bài dự đoán rỗng + 5 bài dự đoán 1 KU khác); 9 bài thêm KU.
- **18 bài dự đoán rỗng** có 0 từ khóa từ điển và 0 luật regex khớp; 15/18 là `full_enough`.
- Theo KU AI: Implementation 7, Social Engineering 3, Digital Forensics 3, CRE 3, Cryptography 1, System Control 1.
- Nguyên nhân: cách diễn đạt/công cụ (`inspect`, console, route, `curl`, Python gadget, IEEE-754; GDB/ILSpy/Game Boy/Z3; audio/WAV/Logic2 `.sal`; Java reflection); 3 bài OSINT bỏ cả KU lẫn cờ OSINT; có bài tiếng Hàn/Nhật.

**Gợi ý hình:** biểu đồ thanh lỗi gán thừa/bỏ sót; có thể để danh sách 18 ID ở phụ lục, không đưa lên slide chính.

---

## Slide 22 — Hạn chế và liêm chính học thuật

**Tiêu đề:** Những gì không được suy diễn

- **Nhãn tham chiếu chưa phải chuẩn vàng:** 100 ID cuối và G3 dùng nhãn AI chưa qua người rà chốt; G2 có xung đột nhãn ở cặp trùng nội dung.
- **Cả 3 tập phát triển là in-sample:** không dùng 97/100, 30/34 hay 74/100 làm kết quả tổng quát.
- **Không suy rộng 34/100 cho 7.744 bài.**
- **Không kết luận xu hướng 2012–2020 so với 2021–2026:** khác corpus, từ điển, đơn vị đo; thiếu toàn văn/từ điển cũ cùng pipeline.
- **Hạn chế mẫu:** G2, tập chẩn đoán cũ và 100 ID cuối đều Jeopardy; chỉ G3 có 34 Attack–Defense; 2026 chưa trọn kỳ.
- **Chất lượng dữ liệu:** 141 tệp trùng nội dung; nhiều bài chỉ là tóm tắt/liên kết/script; `ok` không đồng nghĩa có lời giải đầy đủ.
- **Bản quyền/an toàn:** không push toàn văn write-up lên GitHub; không thực thi mã/lệnh trong write-up không tin cậy.
- **Quy trình:** G2 100 case dùng assisted review (LLM gợi ý + người rà chốt); G3/100 ID cuối khác nguồn nhãn và không thể gộp thành một “độ chính xác” duy nhất.

---

# PHẦN V — KẾT LUẬN & PHỤ LỤC

## Slide 23 — Kết luận và khuyến nghị

**Tiêu đề:** Kết luận

1. Đã xây dựng corpus write-up CTF 2021–2026 có thể kiểm toán: **7.744 bài dẫn xuất** từ 14.713 URL, có manifest SHA-256 và quy trình làm sạch.
2. Đã xây dựng và khóa bộ phân loại **v11** theo 8 KA/55 KU: từ điển v0 + **122 luật ngữ cảnh**, đa KU, OSINT → Human Security / Social Engineering.
3. Đã đối chiếu v11 trên **100 ID cuối đã khóa**: khớp trọn tập KU **34/100** (28/93 bài có nhãn KU; 25/82 `full_enough`), TP/FP/FN 71/28/69, micro F1 59,41%; **0/100 ID đổi nhãn so với v9/v10**.
4. Đã chỉ ra giới hạn cốt lõi: nhãn AI chưa qua người rà chốt; lỗi biên KU, ngữ nghĩa/ngôn ngữ và độ phủ từ vựng còn lớn; không suy rộng hay kết luận xu hướng.
5. **Bước tiếp theo:** người rà điền `v9_eval_human_check.csv` để chốt nhãn tham chiếu; giữ nguyên v11 làm bản chốt, không tinh chỉnh từ lỗi 100 ID cuối; có thể mở rộng mẫu người rà cho G3/G2.

**Câu chốt:** Giá trị của đồ án nằm ở **quy trình có thể kiểm toán và giới hạn được ghi rõ**, không nằm ở một con số “độ chính xác” chưa được kiểm chứng.

---

## Slide 24 — Phụ lục A: Tệp, khóa và tái lập

**Tiêu đề:** Tệp dẫn chứng và khóa phiên bản

- Hồ sơ chốt: `dataset_new/audit/CHOT_DU_AN.md`
- Khóa hồ sơ: `dataset_new/audit/CHOT_DU_AN_LOCK.txt`
- Mã v11: `dataset_new/classify_all_v11.py` — SHA-256 `4ddcf3ec7bd29efd8d6a0505225ef2cc5a8a778072eadf86bd705f513770d463`
- Khóa v11: `dataset_new/audit/v11_eval/v11_lock.txt`
- Kết quả 100 ID cuối: `dataset_new/audit/v11_eval/v11_eval_predictions.csv`, `v11_eval_comparison.csv`, `v11_eval_summary.md`, `v11_eval_result_lock.txt`
- Mẫu và nhãn AI: `dataset_new/audit/v9_eval/v9_eval_sample.csv`, `v9_eval_ai_review.csv`; phiếu người rà: `v9_eval_human_check.csv`
- G1: `dataset_new/audit/g1/`; G2: `dataset_new/audit/kiem_dinh/`; G3: `dataset_new/audit/g3/`
- Tái hiện 2012–2020: `BAO_CAO_TAI_HIEN_2012_2020.md`, `dataset_new/audit/tai_hien/analysis_output_64bit.txt`
- Kiểm thử: 32 test đạt (v5/v6/v7/v9/v10/v11 + downloader)

**Lưu ý:** không chạy lại 100 ID cuối để tinh chỉnh; không sửa v11 sau khóa; không push văn bản write-up.

---

## Slide 25 — Phụ lục B: Q&A bảo vệ

**Hỏi:** Vì sao ghi 34/100 mà không gọi là độ chính xác?  
**Đáp:** Vì nhãn tham chiếu là nhãn AI chưa qua người rà chốt; đây là tỷ lệ khớp tập KU trong một lần đối chiếu thăm dò có khóa.

**Hỏi:** Vì sao v11 không cải thiện so với v9/v10?  
**Đáp:** v10–v11 sửa một số ca trên tập chẩn đoán cũ (v9 67 → v10 71 → v11 74/100) nhưng **0/100 ID đổi nhãn** trên 100 ID cuối. Các luật hẹp bám cách diễn đạt tập phát triển; nhóm dừng tinh chỉnh để tránh quá khớp.

**Hỏi:** Vì sao không kết luận chủ đề tăng/giảm so với 2012–2020?  
**Đáp:** Khác corpus, khác từ điển/quy tắc và khác đơn vị đo (tỷ lệ bài có nhãn so với tỷ trọng lượt khớp từ khóa chuẩn hóa); chưa có toàn văn và từ điển gốc để chạy cùng pipeline.

**Hỏi:** Vì sao khớp trọn KU thấp hơn nhiều so với TP/FP?  
**Đáp:** Một bài thường có nhiều KU; chỉ cần thiếu hoặc thừa 1 KU là không “khớp trọn tập”. Trên 100 ID cuối, nhóm 3 KU đạt 0/8 khớp trọn dù nhiều KU thành phần vẫn được bắt đúng.

**Hỏi:** Vì sao G3 30/34 cao hơn 100 ID cuối 34/100?  
**Đáp:** G3 là tập phát triển in-sample (đã dùng điều chỉnh v5–v11), chỉ 34 bài; còn 100 ID cuối không dùng để sửa luật và có nhiều bài nhiều KU hơn. Không so trực tiếp hai tỷ lệ này như hai phép đo tương đương.

**Hỏi:** Có thể dùng bộ phân loại cho toàn bộ 7.744 bài không?  
**Đáp:** Có thể dùng như công cụ sàng lọc thăm dò, nhưng không được công bố tỷ lệ khớp của 100 ID như độ chính xác toàn corpus; muốn kết luận chắc cần người rà nhãn trên mẫu đủ lớn và tách tập đánh giá.

---

## Slide 26 — Phụ lục C: Checklist trước khi nộp slide

- [ ] Mọi slide kết quả có footnote trạng thái nhãn AI chưa qua người rà chốt.
- [ ] Không có câu gọi 34/100 hay 59,41% là độ chính xác.
- [ ] Không có câu “v11 cải thiện so với v9/v10 trên 100 ID cuối”.
- [ ] Ghi rõ 34/100 gồm cặp rỗng–rỗng; có nêu 28/93 khi bàn về bài có nhãn.
- [ ] Trình bày G1 bằng v11 và ghi rõ là độ phủ gợi ý, không phải độ đúng.
- [ ] Tách rõ G2 (assisted review, người rà chốt) và G3/100 ID cuối (nhãn AI chưa qua người rà chốt).
- [ ] Không có hình ảnh/toàn văn write-up bên thứ ba.
- [ ] Có slide giới hạn và không kết luận xu hướng 2012–2020 so với 2021–2026.
- [ ] Số liệu khớp với `dataset_new/audit/CHOT_DU_AN.md` và các báo cáo gốc.
- [ ] Nếu trình bày tái hiện 2012–2020: ghi rõ nguồn là log và phần chưa kiểm chứng lại được.

---

## Slide 27 — Phụ lục D: Nguồn tham khảo nhanh

- **Bài báo nền tảng:** Švábenský, Čeleda, Vykopal, Brišáková (2020), *Cybersecurity Knowledge and Skills Taught in Capture the Flag Challenges*, Computers & Security, DOI 10.1016/j.cose.2020.102154.
- **Báo cáo tổng hợp:** `BAO_CAO_DU_AN.md`, `NT140.md`, `BAO_CAO_TONG_HOP_DU_AN.md`.
- **Tái hiện 2012–2020:** `BAO_CAO_TAI_HIEN_2012_2020.md`; log `dataset_new/audit/tai_hien/analysis_output_64bit.txt`.
- **Dữ liệu & kiểm toán:** `dataset_new/audit/du_lieu/quality_report.md`, `manifest.csv`, `priority_ids.csv`, `corpus_sha256_manifest_v1.csv`.
- **Phương pháp & mã:** `dataset_new/KA_KU_DEFINITIONS.md`, `dataset_new/classify_all_v4.py` … `classify_all_v11.py`.
- **G1:** `dataset_new/audit/g1/`; **G2:** `dataset_new/audit/kiem_dinh/`; **G3:** `dataset_new/audit/g3/`.
- **Chốt v11:** `dataset_new/audit/CHOT_DU_AN.md`, `dataset_new/audit/v11_eval/`.
- **G1 v11:** `dataset_new/audit/g1/g1_exploratory_v11.md`, `g1_ka_theo_nam_v11.md`.
- **G2/G3:** `dataset_new/audit/kiem_dinh/g2_assisted_100_summary.md`, `dataset_new/audit/g3/g3_full_review_summary.md`.

---

## Slide 28 — Những gì đã làm được

**Tiêu đề:** Tổng kết — điều đã làm được

- **Dữ liệu có thể kiểm toán:** 14.713 URL → 11.836 tệp có văn bản → **7.744 tệp dẫn xuất ưu tiên** (7.710 Jeopardy · 34 Attack–Defense · 624 sự kiện); manifest SHA-256; 141 tệp trùng nội dung; không đưa toàn văn lên Git.
- **Phương pháp có phiên bản:** 8 KA/55 KU, đa nhãn; 254 từ/cụm từ nền + **122 luật ngữ cảnh v11**; OSINT gộp vào Human Security / Social Engineering; **32 test** đạt; v11 khóa SHA-256 trước đánh giá.
- **Kết quả chính:**
  - 100 ID cuối đã khóa: **34/100** khớp trọn KU (28/93 bài có nhãn KU; 25/82 `full_enough`), KA 46/100, TP/FP/FN **71/28/69**, micro F1 **59,41%**; **0/100 ID đổi nhãn** giữa v9, v10, v11.
  - Tập phát triển in-sample: G2 97/100, G3 30/34, tập chẩn đoán cũ 74/100.
  - Quét mô tả v11 toàn corpus: **5.464/7.744 (70,56%)** có ≥1 KU; 444 bài OSINT.
- **Hồ sơ:** G1, G2, G3, tái hiện 2012–2020, `CHOT_DU_AN.md`, benchmark, báo cáo và slide.

**Lời nói ngắn:** “Nhóm đã làm được quy trình khép kín từ dữ liệu → phương pháp → đối chiếu → giới hạn, mọi số liệu có nguồn và khóa truy vết.”

---

## Slide 29 — Những gì chưa làm được và giới hạn

**Tiêu đề:** Tổng kết — điều chưa làm được

- **Nhãn tham chiếu:** 100 ID cuối, G3 và tập chẩn đoán cũ vẫn là **nhãn AI chưa qua người rà chốt**; phiếu human-check chưa điền; chưa có nhãn vàng/đồng thuận hai người rà; G2 còn xung đột `26517`/`26520`.
- **Tổng quát hóa:** không suy rộng 34/100 cho 7.744 bài hay kết luận xu hướng 2012–2020 so với 2021–2026; mẫu lệch Jeopardy; G3 chỉ 34 Attack–Defense; 2026 chưa trọn kỳ; 141 tệp trùng; 7.744 vẫn là tập ưu tiên, chưa xác nhận thủ công toàn bộ.
- **Dữ liệu & bộ phân loại:** còn 765 bài ngắn, 2.485 link-stub và 840 bài dưới 40 ký tự chưa xử lý; 122 luật thủ công chưa hiểu ngữ nghĩa; 18/54 bài một KU dự đoán rỗng; nhóm 3 KU khớp trọn 0/8; thêm luật v10–v11 không đổi nhãn trên 100 ID cuối.
- **Chưa có nhãn vàng/độ chính xác chính thức.**

**Ưu tiên tiếp:** người rà chốt nhãn 100 ID cuối; xử lý xung đột G2; giữ nguyên v11 làm bản chốt.

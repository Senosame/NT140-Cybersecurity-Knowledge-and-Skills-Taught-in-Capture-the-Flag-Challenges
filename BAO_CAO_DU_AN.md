# BÁO CÁO DỰ ÁN NT140

## Phân tích kiến thức và kỹ năng an ninh mạng trong write-up Capture the Flag theo CSEC2017

**Nhóm thực hiện:** Nhóm 9 — học phần NT140.R12.ANTT  
**Giảng viên hướng dẫn:** Nghi Hoàng Khoa  
**Bài báo nền tảng:** Švábenský, Čeleda, Vykopal và Brišáková, *Cybersecurity Knowledge and Skills Taught in Capture the Flag Challenges* (2020), DOI [10.1016/j.cose.2020.102154](https://doi.org/10.1016/j.cose.2020.102154)  
**Ngày chốt số liệu:** 23/12/2026  
**Phiên bản phân loại chốt:** **v11** (`team_rules_v11_2026-12-22`, 122 luật ngữ cảnh)  
**Trạng thái:** kết quả phân loại là **đối chiếu thăm dò có kiểm toán**, chưa phải kiểm định chính thức; nhãn tham chiếu hiện là nhãn AI rà soát toàn bộ, chưa qua người rà chốt (`ai_full_review_not_human_verified`).

> **Tóm tắt:** Nhóm xây dựng corpus dẫn xuất 7.744 tệp từ 14.713 URL write-up CTF 2021–2026, ánh xạ theo 8 KA/55 KU CSEC2017 bằng bộ quy tắc chốt v11 (254 từ/cụm từ nền + 122 luật ngữ cảnh), đánh giá trên 100 ID cuối đã khóa và ghi rõ giới hạn. Kết quả chốt: khớp trọn tập KU **34/100** (28/93 bài có nhãn KU), TP/FP/FN **71/28/69**, micro F1 **59,41%**; nhãn tham chiếu chưa qua người rà chốt.

---

## 1. Bối cảnh và câu hỏi nghiên cứu

Write-up CTF mô tả cách người giải tiếp cận và vượt qua thử thách, nhưng tên loại đề như *Web, Pwn, Crypto, Rev, Forensics* **không phải Knowledge Unit (KU)**. Khoảng trống mà nhóm giải quyết là thiếu một quy trình có thể kiểm toán để ánh xạ nội dung write-up 2021–2026 vào **8 Knowledge Area (KA) / 55 Knowledge Unit (KU)** của CSEC2017 và đánh giá độ tin cậy của việc ánh xạ đó.

| Mã | Câu hỏi | Trạng thái hiện tại |
|---|---|---|
| **G1** | Write-up CTF 2021–2026 thể hiện những KA/KU nào? Có thay đổi so với 2012–2020 không? | Đã có bảng quét mô tả v11 theo năm và bảng đối chiếu mô tả với bài báo. Không kết luận xu hướng 2012–2020 so với 2021–2026. |
| **G2** | Nhãn KA/KU có đúng nghĩa không; sai kiểu gì? | G2 100 case assisted review (người rà chốt): v11 khớp trọn KU 97/100, in-sample. |
| **G3** | Bộ phân loại và nhãn AI tham chiếu khác nhau ở đâu trên 34 bài Attack–Defense? | G3 34 bài, nhãn AI full review chưa qua người rà chốt: v11 khớp trọn KU 30/34 (tập KA 33/34), còn 4 bất đồng. |

---

## 2. Dữ liệu và kiểm toán

### 2.1. Thu thập, lọc và chốt corpus

| Bước | Số lượng | Ghi chú |
|---|---:|---|
| URL write-up đã xử lý | **14.713** | Nguồn CTFtime và một số tệp GitHub trực tiếp |
| Tệp có văn bản (`ok`) | **11.836** | Chỉ xác nhận có chữ lưu trên đĩa, không chứng nhận lời giải đầy đủ |
| Không lấy được toàn văn (`no_full_text`) | 2.004 | Trạng thái tải |
| URL ngoài giai đoạn 2021–2026 | 832 | Theo metadata sự kiện |
| HTTP 404 | 41 | Lỗi tải |
| Ứng viên thô sau kiểm toán | 7.746 | Lọc từ 11.836 tệp `ok` |
| Loại thủ công sau đọc mẫu | 2 | `33968`, `32537` |
| **Corpus dẫn xuất ưu tiên chốt** | **7.744** | **7.710 Jeopardy · 34 Attack–Defense · 624 sự kiện** |

- Phân bố theo năm của 7.744 bài: 2021: **3.450**; 2022: **1.450**; 2023: **1.413**; 2024: **794**; 2025: **419**; 2026: **218** (2026 chưa trọn kỳ).
- Độ dài sau làm sạch: trung vị **2.021 ký tự** (p10/p90: 413 / 10.340).
- **Manifest SHA-256** cho từng tệp: 7.603 hash khác nhau, phát hiện **141 tệp trùng nội dung**.
- Bản gốc và bản dẫn xuất chỉ lưu local (`dataset_new/downloaded/`, `dataset_new/analysis_ready/`), **không đưa lên Git**.

### 2.2. Làm sạch và quy tắc sàng lọc

- Phát hiện **11.782/11.836** tệp chứa đoạn `ctftimecanary`; loại đoạn này **trong bộ nhớ** khi tạo bản dẫn xuất, giữ nguyên bản gốc và không thực thi nội dung.
- Sau khi bỏ đoạn rác, phân loại 11.836 tệp:

| Nhóm sàng lọc | Tiêu chí | Số tệp | Xử lý |
|---|---|---:|---|
| `reject_short` | Dưới 40 ký tự (gồm 280 bài trống) | 840 | Loại khỏi tập ưu tiên |
| `reject_link_stub` | Có URL; còn ≤ 70 ký tự chữ/số ngoài URL và không có từ khóa bước giải quen thuộc | 2.485 | Loại khỏi tập ưu tiên |
| `review_short` | Còn 40–199 ký tự, cần duyệt riêng | 765 | Để riêng, chưa đưa vào 7.744 |
| `candidate` | Còn lại, từ 200 ký tự trở lên | **7.746** | Giữ làm ứng viên; loại thủ công 2 bài → **7.744** |

- Đọc mẫu 41 bài (phân tầng theo năm): 27/41 có bước giải rõ, 14/41 là liên kết/tóm tắt/đề bài. Mẫu nhỏ, không suy rộng.
- **7.744 là tập tệp dẫn xuất ưu tiên**, chưa xác nhận thủ công toàn bộ là lời giải đầy đủ; `ok` không đồng nghĩa có lời giải hoàn chỉnh.

---

## 3. Phương pháp và phiên bản phân loại

### 3.1. Khung CSEC2017 và quy ước của nhóm

- Khung **8 KA/55 KU**; một bài có thể nhận nhiều KU, KA được suy từ các KU có bằng chứng; không ép gán KU khi thiếu căn cứ.
- Không dùng tag loại đề làm KU; nhãn phải bám thao tác thực tế trong lời giải.
- **OSINT** được gộp vào **Human Security / Social Engineering**, không tạo KU thứ 56; lưu cờ `osint_signal` để truy vết.
- Quy ước mở rộng của nhóm (ghi rõ khi báo cáo):
  - Đọc PCAP/artifact để tìm chứng cứ → `Digital Forensics`.
  - Giải Base64/hex/đổi cơ số/ROT13 để lấy flag → `Cryptography` (nghĩa CTF nhập môn).
  - Khám phá đường dẫn/nội dung web → `Implementation` (nghĩa mở rộng).

### 3.2. Tiến hóa bộ phân loại

| Phiên bản | Tổng luật ngữ cảnh | Tăng thêm | Nội dung chính |
|---|---:|---:|---|
| **v4** | **62** | — | Mốc ban đầu: đa KU, OSINT → Human Security / Social Engineering |
| v5 | 65 | +3 | Bản vá, sửa lỗi, cấu hình triển khai, tra cứu `teams.json` |
| v6 | 74 | +9 | Phân biệt lỗi ứng dụng, quyền tài nguyên, xác thực dữ liệu, quyền hệ thống |
| v7 | 87 | +13 | Lọc dương tính giả do từ khóa chung; bổ sung ngữ cảnh Cryptanalysis, Implementation, Access Control, System Access, System Control, CRE tiếng Nga |
| v9 | 111 | +24 | Mở rộng Digital Forensics, Implementation, Cryptanalysis, System Access/Control, network/OSINT |
| v10 | 116 | +5 | Bổ sung luật cookie/Solidity/same-origin/bearer token |
| **v11 (chốt)** | **122** | **+6** | Mobile AES, WPA decrypt, Wiener plural, RE shorthand, buffer/checksec redirect, SSH keys access; bỏ CRE chỉ từ tín hiệu yếu trên văn bản ngắn |

- Từ điển nền `keywords_team_pilot_v0.json` có **254 từ/cụm từ**; các từ bổ sung nằm trong `V4_EXTRA_TERMS` của mã.
- **v11** được khóa SHA-256 trước đánh giá (`dataset_new/audit/v11_eval/v11_lock.txt`); kết quả khóa tại `v11_eval_result_lock.txt`.
- **32 test** hồi quy đạt (v5, v6, v7, v9, v10, v11 và downloader).
- v11 phát triển chỉ từ G2, G3 và tập chẩn đoán cũ; không dùng lỗi của 100 ID cuối để sửa luật.

---

## 4. Kết quả

### 4.1. Tái hiện 2012–2020 từ log

Theo log `dataset_new/audit/tai_hien/analysis_output_64bit.txt` (`BAO_CAO_TAI_HIEN_2012_2020.md`):

- **14.383 write-up** (14.301 Jeopardy / 82 Attack–Defense), **1.162 từ khóa**, **143.504 lượt khớp**; **9.590 bài (66,68%)** có ≥1 từ khóa; 466/1.162 từ khóa xuất hiện ít nhất một lần.
- RQ1: Data Security **34,00%**, Connection Security **23,35%**, Cryptography **20,83%** là KU đứng đầu.
- RQ2: Attack–Defense có mật độ khớp/bài cao hơn (15,55 so với 9,95), Mann–Whitney U = 1.243,0; p = 0,0534.
- RQ3: KU khác biệt theo năm (χ² = 37,61; p = 8,88×10⁻⁶); KA không khác biệt (χ² = 0,134; p ≈ 0,999999).
- **Giới hạn:** thiếu danh sách ID 14.383, snapshot bộ 1.162 từ, mã làm sạch/môi trường chạy; không gọi là chạy lại đúng pipeline gốc và không trộn với corpus 2021–2026.

### 4.2. G1 — Phân bố 2021–2026 (quét mô tả v11)

- v11 gợi ý ≥1 KU cho **5.464/7.744 bài (70,56%)**; **2.280 bài** không KU; **444 bài (5,73%)** có tín hiệu OSINT.
- Theo thể thức: Jeopardy **5.434/7.710 (70,48%)**; Attack–Defense **30/34 (88,24%)**.
- Theo năm:

| Năm | Tổng bài ưu tiên | Có ≥1 KU v11 | Tỷ lệ | OSINT |
|---|---:|---:|---:|---:|
| 2021 | 3.450 | 2.407 | 69,77% | 217 |
| 2022 | 1.450 | 1.027 | 70,83% | 71 |
| 2023 | 1.413 | 1.015 | 71,83% | 63 |
| 2024 | 794 | 552 | 69,52% | 67 |
| 2025 | 419 | 299 | 71,36% | 16 |
| 2026* | 218 | 164 | 75,23% | 10 |

\* 2026 chưa trọn kỳ. Đây là **tỷ lệ bài ưu tiên được v11 gợi ý nhãn**, không phải độ đúng.

- 8 KA theo v11 (toàn tập 7.744): Data Security **2.748 (35,49%)**; Software Security **2.307 (29,79%)**; Component Security **1.143 (14,76%)**; Connection Security **124 (1,60%)**; System Security **799 (10,32%)**; Human Security **490 (6,33%)**; Organizational Security **47 (0,61%)**; Societal Security **1 (0,01%)**.
- KU nổi bật: Implementation **2.302**; Cryptography **1.596**; Component Reverse Engineering **1.140**; Digital Forensics **1.087**; Cryptanalysis **684**; System Control **510**; Social Engineering **457**; System Access **269**.
- Không kết luận xu hướng 2012–2020 so với 2021–2026 vì khác corpus, từ điển/quy tắc và đơn vị đo (tỷ lệ bài có nhãn so với tỷ trọng lượt khớp từ khóa chuẩn hóa).

### 4.3. G2 — 100 case assisted review

- 100 ID Jeopardy, seed `14020261221`, từ 7.370 ID đủ điều kiện, phân bổ năm 45/19/18/10/5/3.
- Nhãn: LLM gợi ý theo rubric, **người rà chốt** (`assisted_review_2026-12-20`). Chất lượng: 83 `full_enough`, 8 `summary_or_link`, 7 `unclear`, 2 `unreadable_or_blocked`.
- Kết quả v11 (in-sample):

| Tập | n | Khớp trọn KU | Khớp trọn KA | TP / FP / FN | Micro P / R / F1 |
|---|---:|---:|---:|---:|---:|
| Tất cả G2 | 100 | **97/100** | **98/100** | 137 / 3 / 0 | 0,9786 / 1,0000 / 0,9892 |
| 83 bài `full_enough` | 83 | **80/83** | **81/83** | 129 / 3 / 0 | 0,9773 / 1,0000 / 0,9885 |

- Trên 88 bài có ≥1 nhãn KU: **85/88** khớp trọn.
- 3 sai khác còn lại đều là gán thừa: `26520` (Access Control), `27052` (System Access), `36883` (Cryptography).
- **Xung đột nhãn:** `26517` và `26520` có nội dung giống hệt nhau nhưng phiếu G2 chỉ gán Access Control cho `26517`; một bộ quy tắc theo văn bản không thể khớp cả hai. Cần người rà lại phiếu.
- v4 trước đó 96/100 → v11 97/100; G2 đã được dùng điều chỉnh luật nên kết quả là in-sample.

### 4.4. G3 — 34 bài Attack–Defense

- 34/34 bài Attack–Defense thuộc 14 sự kiện; nhãn tham chiếu là **AI full review**, chưa qua người rà chốt.
- Chất lượng: 26 `full_enough`, 7 `summary_or_link`, 1 `script_only`.
- Kết quả v11 (in-sample):

| Tập | n | Khớp trọn KU | Khớp trọn KA | TP / FP / FN | Micro P / R / F1 |
|---|---:|---:|---:|---:|---:|
| Toàn bộ G3 | 34 | **30/34** | **33/34** | 89 / 3 / 1 | 0,9674 / 0,9889 / 0,9780 |
| 30 bài có ≥1 nhãn KU | 30 | **26/30** | — | — | — |

- 4 bất đồng còn lại: `28789` gán thừa Social Engineering; `38238` bỏ sót Access Control; `40107` và `38625` gán thừa Cryptography.
- Tiến bộ in-sample từ v4 7/34 → v7/v11 30/34; v5–v11 đã dùng G2/G3 nên không phải kiểm định độc lập.

### 4.5. 100 ID cuối đã khóa — kết quả chốt v11

- Mẫu: 100 ID mới, seed `22120261222`; loại 605 ID đã dùng, còn 7.139 ID đủ điều kiện; phân bổ năm 45/19/18/10/5/3; cả 100 Jeopardy.
- Nhãn tham chiếu: AI rà soát toàn bộ, **chưa qua người rà chốt**; 93 bài có ≥1 KU, 7 bài rỗng; chất lượng 82 `full_enough`, 10 `summary_or_link`, 7 `script_only`, 1 `unreadable_or_blocked`.
- v11 khóa trước đánh giá và chạy một lần; **0/100 ID đổi nhãn** giữa v9, v10 và v11.

| Tập | n | Khớp trọn KU | Khớp trọn KA | TP / FP / FN | Micro P / R / F1 | OSINT đồng thuận |
|---|---:|---:|---:|---:|---:|---:|
| Tất cả 100 bài | 100 | **34/100** | **46/100** | 71 / 28 / 69 | 0,7172 / 0,5071 / 0,5941 | 92/100 |
| Chỉ 82 bài `full_enough` | 82 | **25/82** | **37/82** | 61 / 25 / 61 | 0,7093 / 0,5000 / 0,5865 | 75/82 |

- 7 bài nhãn AI rỗng; v11 dự đoán rỗng đúng 6 bài (6 cặp rỗng–rỗng).
- Trên 93 bài có ≥1 nhãn KU: **28/93 (30,1%)**; trên 93 bài có ≥1 nhãn KA: **40/93 (43,0%)**.
- Theo số nhãn KU tham chiếu: 1 KU **22/54**; 2 KU **6/31**; 3 KU **0/8**.
- Lệch đúng 1 KU: 42/100 (thiếu 33, thừa 9); lệch đúng 1 KA: 38/100 (thiếu 31, thừa 7) — chỉ mô tả, không phải tiêu chí đạt.
- Nhóm 18 bài dự đoán rỗng trong 54 bài có đúng 1 KU: Implementation 7, Social Engineering 3, Digital Forensics 3, Component Reverse Engineering 3, Cryptography 1, System Control 1; tất cả không khớp từ khóa/luật nào.

---

## 5. Những gì đã làm được, chưa làm được và việc tiếp theo

### 5.1. Đã làm được

- Corpus 7.744 tệp dẫn xuất ưu tiên có manifest SHA-256, quy trình làm sạch và kiểm toán; không đưa toàn văn lên Git.
- Bộ phân loại có phiên bản, kiểm thử, khóa hash; bản chốt v11 gồm 254 từ/cụm từ nền + 122 luật ngữ cảnh.
- Hồ sơ G1, G2, G3, tái hiện 2012–2020, hồ sơ chốt và báo cáo/slide.
- Kết quả chốt trên 100 ID cuối được ghi rõ nguồn, khóa hash và giới hạn thăm dò.

### 5.2. Chưa làm được / hạn chế

- Chưa có nhãn người rà chốt cho 100 ID cuối và G3; phiếu `v9_eval_human_check.csv` chưa được điền. Chưa có nhãn vàng, chưa có đồng thuận hai người rà/Cohen's κ, chưa kiểm định thống kê.
- Không suy rộng 34/100 cho 7.744 bài; không kết luận xu hướng 2012–2020 so với 2021–2026; mẫu lệch Jeopardy, G3 chỉ 34 Attack–Defense, 2026 chưa trọn kỳ.
- Còn 765 bài 40–199 ký tự, 2.485 link-stub, 840 bài dưới 40 ký tự chưa đưa vào phân tích; 7.744 vẫn chưa xác nhận thủ công toàn bộ là lời giải đầy đủ.
- Bộ phân loại dựa trên luật thủ công chưa hiểu ngữ nghĩa như người đọc; còn bỏ sót web/OSINT/reverse/forensic và văn bản tiếng Hàn/Nhật; lỗi tập trung ở biên KU và độ phủ từ vựng.
- Chưa tái lập đủ danh sách ID, snapshot từ khóa và môi trường của bài báo 2012–2020.

### 5.3. Việc tiếp theo

1. Người rà điền `dataset_new/audit/v9_eval/v9_eval_human_check.csv` để chốt nhãn tham chiếu cho 100 ID cuối.
2. Xử lý xung đột nhãn G2 `26517`/`26520`; mở rộng mẫu người rà nếu muốn suy rộng.
3. Giữ nguyên v11 làm bản chốt; không tinh chỉnh từ lỗi của 100 ID cuối.
4. Hoàn thiện hồ sơ tái hiện 2012–2020 nếu có artifact gốc; duyệt nhóm 765 bài `review_short`.

---

## 6. Tệp dẫn chứng

- Tổng hợp: [`BAO_CAO_TONG_HOP_DU_AN.md`](BAO_CAO_TONG_HOP_DU_AN.md); chi tiết phương pháp: [`NT140.md`](NT140.md); tái hiện: [`BAO_CAO_TAI_HIEN_2012_2020.md`](BAO_CAO_TAI_HIEN_2012_2020.md).
- Hồ sơ chốt: [`dataset_new/audit/CHOT_DU_AN.md`](dataset_new/audit/CHOT_DU_AN.md); kết quả 100 ID cuối: [`dataset_new/audit/KET_QUA_BENCHMARK_100_ID_CUOI.md`](dataset_new/audit/KET_QUA_BENCHMARK_100_ID_CUOI.md).
- G1: [`dataset_new/audit/g1/g1_exploratory_v11.md`](dataset_new/audit/g1/g1_exploratory_v11.md), [`g1_ka_theo_nam_v11.md`](dataset_new/audit/g1/g1_ka_theo_nam_v11.md), [`g1_doi_chieu_mo_ta_bai_bao.md`](dataset_new/audit/g1/g1_doi_chieu_mo_ta_bai_bao.md).
- G2: [`dataset_new/audit/kiem_dinh/g2_assisted_100_summary.md`](dataset_new/audit/kiem_dinh/g2_assisted_100_summary.md).
- G3: [`dataset_new/audit/g3/g3_overview.md`](dataset_new/audit/g3/g3_overview.md), [`g3_full_review_summary.md`](dataset_new/audit/g3/g3_full_review_summary.md).
- Kiểm toán dữ liệu: [`dataset_new/audit/du_lieu/quality_report.md`](dataset_new/audit/du_lieu/quality_report.md).
- Phân loại v11 toàn corpus: [`dataset_new/audit/phan_loai/classified_all_v11.md`](dataset_new/audit/phan_loai/classified_all_v11.md).
- Đánh giá 100 ID cuối: [`dataset_new/audit/v11_eval/v11_eval_summary.md`](dataset_new/audit/v11_eval/v11_eval_summary.md).
- Định nghĩa KA/KU: [`dataset_new/KA_KU_DEFINITIONS.md`](dataset_new/KA_KU_DEFINITIONS.md); nội dung slide: [`SLIDE_CHOT_NT140.md`](SLIDE_CHOT_NT140.md).

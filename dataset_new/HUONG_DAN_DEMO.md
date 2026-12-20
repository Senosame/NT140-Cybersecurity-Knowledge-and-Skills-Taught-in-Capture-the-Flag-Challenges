# Hướng dẫn demo đồ án NT140

**Mục tiêu:** trong 5–7 phút cho giảng viên/hội đồng thấy rõ: bài toán → dữ liệu → phương pháp → kết quả thăm dò → kiểm định → giới hạn. **Không** biến phần demo thành “AI phân loại đúng 7.744 bài”.

## 0. Nguyên tắc an toàn & liêm chính

- **Không chiếu toàn văn write-up bên thứ ba** trong buổi demo công khai; chỉ chiếu metadata, thống kê, bảng tổng hợp, hoặc vài dòng trích ngắn nếu được phép. Tệp văn bản/`analysis_ready/` nằm ngoài Git.
- **Không phân tích/gán nhãn thử các ca mù còn trống trên màn hình** (nếu không sẽ làm mất tính mù). Muốn minh họa cách điền phiếu, dùng một ca mẫu ngoài mẫu hoặc chỉ mô tả cột.
- **Không trình bày số liệu như đã kiểm định:** nói “thăm dò”, “độ phủ gợi ý”, “giới hạn 50 case”, “không kết luận 2012–2020 vs 2021–2026”.
- Chuẩn bị sẵn phương án offline: ảnh chụp biểu đồ/CSV phòng khi mạng lỗi hoặc thiếu dữ liệu cục bộ.

## 1. Chuẩn bị trước 10 phút

```sh
cd /home/seno/NT140/NT140-Cybersecurity-Knowledge-and-Skills-Taught-in-Capture-the-Flag-Challenges
python -B dataset_new/summarize_classifications.py v3
python -B dataset_new/test_download_full_text.py
python -B dataset_new/compare_reviewed_cases.py
python -B dataset_new/make_blind_validation_sample_100.py
```

- Mở sẵn các tab: `BAO_CAO_DU_AN.md`, `dataset_new/KA_KU_DEFINITIONS.md`, `dataset_new/audit/g1/g1_exploratory_v3.svg`, `dataset_new/audit/kiem_dinh/validation_50_filled_summary.md`, `dataset_new/audit/kiem_dinh/blind_validation_100.csv`.
- Nếu demo trên máy có corpus cục bộ: kiểm tra trước `ls dataset_new/analysis_ready/writeups/2021/Jeopardy | head` (không mở toàn văn lên màn hình).
- Nếu demo chỉ bằng GitHub: chuẩn bị sẵn link tới repo; lưu ý repo không chứa văn bản tải về, nên các lệnh cần corpus chỉ mô tả/không chạy.

## 2. Kịch bản demo (6 phút)

### Phút 0:00–0:40 — Mở đầu

- “Đồ án hỏi: write-up CTF 2021–2026 thể hiện KA/KU nào theo CSEC2017, và nhãn từ văn bản có đáng tin không?”
- Chỉ file `README.md` và mô hình 3 giai đoạn trong `KE_HOACH_DU_AN.md` (tái hiện → nâng cấp dữ liệu/quét/phương pháp → so sánh phân tích).

### Phút 0:40–2:00 — Dữ liệu & phễu kiểm toán

- Mở `dataset_new/audit/du_lieu/quality_report.md` hoặc slide số liệu:
  **14.713 URL → 11.836 tệp có văn bản (`ok`) → 7.744 tệp dẫn xuất ứng viên**.
- Nhấn mạnh:
  - `ok` không chứng minh bài có lời giải đầy đủ.
  - Phát hiện `ctftimecanary` ở 11.782/11.836 tệp; chỉ xử lý **trong bản dẫn xuất**, giữ nguyên bản gốc; không thực thi nội dung.
  - 7.744: 7.710 Jeopardy / 34 Attack-Defense, 624 sự kiện; 141 tệp trùng SHA-256; năm 2026 chưa trọn kỳ.
- Chỉ file `dataset_new/audit/du_lieu/corpus_sha256_manifest_v1.csv` (dòng đầu) để thấy khóa phiên bản v1 bằng SHA-256.

### Phút 2:00–3:10 — Phương pháp phân loại

- Mở `KA_KU_DEFINITIONS.md` (bảng 8 KA/55 KU) và `audit/phuong_phap/keywords_reference.md`:
  - Từ điển thử nghiệm **254 từ/cụm từ** + quy tắc ngữ cảnh trong mã; cho phép **đa KU**; OSINT được gộp vào **Human Security / Social Engineering** từ v3, **không phải KU thứ 56**.
  - **AI không gán nhãn cả tập**; chỉ hỗ trợ thảo luận một số ca, được đánh dấu riêng (`group_reviewed_not_independent`), không dùng làm nhãn kiểm định độc lập.
  - Phân biệt rõ **độ phủ gợi ý ≠ độ đúng**.

### Phút 3:10–4:20 — Kết quả thăm dò & biểu đồ G1

- Chạy terminal:

```sh
python -B dataset_new/summarize_classifications.py v3
```

- Nói các số chính: **4.594/7.744 bài có ≥1 KU gợi ý (59,32%)**; v0 chỉ khớp từ 2.906/7.744 (37,53%); **3.150 bài chưa có KU; tín hiệu OSINT 166 bài đã gộp vào Human Security / Social Engineering**.
- Mở `audit/g1/g1_exploratory_v3.svg`: giải thích mỗi điểm là tỷ lệ bài ưu tiên cùng năm mang nhãn v3; **chưa phải xu hướng đã kiểm định**; năm 2026 nét đứt; tỷ lệ này **không cùng phép đo** với tỷ trọng lượt từ khóa của bài báo.
- Tuyệt đối không nói “Data Security tăng so với 2020”.

### Phút 4:20–5:30 — Kiểm định mù & kết quả 50 case

- Mở `audit/kiem_dinh/blind_validation_100_guide.md`, `blind_validation_100.csv` (50 case đã điền) và `validation_50_filled_summary.md`:
  - Mẫu 100 ID chọn ngẫu nhiên, seed `14020261217`, phân bổ năm **45/19/18/10/5/3**, từ 7.520 ID đủ điều kiện; loại 239 ID đã dùng/thảo luận trước; toàn bộ Jeopardy.
  - **50 case đã điền** (2021: 23, 2022: 9, 2023: 12, 2024: 2, 2025: 4, 2026: 0; tạm chia 37 `full_enough`, 10 `summary_or_link`, 3 `script/unclear`).
  - Đối chiếu thăm dò v3: tất cả 50 case khớp đúng tập KU **15/50 (30,0%)**; trên 37 `full_enough`: **12/37 (32,4%)**, micro P/R/F1 **0,471 / 0,390 / 0,427**; OSINT đồng thuận 44/50.
  - Lỗi nổi bật: v3 bỏ sót `Implementation` (11 case), `Cryptanalysis` (8), `Digital Forensics` (7); gán thừa `Cryptography` (8), `Identity Management` (3), `Distributed Systems Architecture` (2), `Component Reverse Engineering` còn 1.
- Nói rõ giới hạn: hiện có 50 case, mẫu 50 không cân theo năm (2026: 0), chưa điền `evidence`/`notes`, `text_quality` còn văn bản tự do; **không** gọi đây là precision/recall chính thức, **không** suy rộng cho 7.744 bài hay kết luận xu hướng.

### Phút 5:20–6:00 — Tái lập & đóng gói

- Chạy terminal kiểm thử:

```sh
python -B dataset_new/test_download_full_text.py
python -B dataset_new/compare_reviewed_cases.py
python -B dataset_new/make_blind_validation_sample_100.py
```

- Nói repo có mã, URL, metadata, bảng kết quả, từ điển/định nghĩa; **không chứa toàn văn**; bản tải về/tập sạch cục bộ ngoài Git.
- Nếu còn giây: nhắc kế hoạch tiếp theo trong `ROADMAP_SAU_KIEM_DINH.md`: khóa phiếu 100 → quality/FP-FN → kiểm định độc lập v3 trên mẫu mù mới → báo cáo G1/G3/G4 có giới hạn.

## 3. Demo trên GitHub (không có mã nguồn cục bộ)

1. Mở repo → `README.md` (trạng thái, số liệu, cấu trúc).
2. Mở `dataset_new/KA_KU_DEFINITIONS.md` và `KA_KU_REVIEW_GUIDE.md`.
3. Mở `dataset_new/audit/du_lieu/quality_report.md`, `corpus_sha256_manifest_v1.csv`.
4. Mở `dataset_new/audit/phan_loai/classified_all_v3_exploratory.md` và `v3_percentages.csv` (chỉ xem sau khi nói rõ đây là gợi ý chưa kiểm định).
5. Mở `dataset_new/audit/g1/g1_exploratory_v3.svg` và `g1_doi_chieu_mo_ta_bai_bao.svg`.
6. Mở `dataset_new/audit/kiem_dinh/blind_validation_100_guide.md`, `dataset_new/audit/kiem_dinh/validation_50_filled_summary.md`, `validation_50_filled_comparison.csv` (không phân tích các case còn trống).

## 4. Câu hỏi hội đồng dễ hỏi & trả lời ngắn

| Câu hỏi | Trả lời gợi ý |
|---|---|
| Tại sao không AI gán nhãn cả 7.744 bài? | Chưa có nhãn chuẩn để đo, AI không tái lập/kiểm toán tốt, rủi ro nội dung không tin cậy/bản quyền; AI chỉ hỗ trợ ca khó và được ghi dấu. |
| 59,32% nghĩa là gì? | Độ phủ gợi ý của quy tắc v3; không phải tỷ lệ đúng. |
| Tại sao mẫu 100, không 25? | 100 cho sai số lấy mẫu worst-case ~±10 điểm % nếu dùng được toàn bộ; 25 chỉ ±~20 điểm %, dùng làm pilot. Thực tế mới điền 50 case nên chỉ gọi là đối chiếu thăm dò. |
| 50 case đã đủ kết luận chưa? | Chưa. Mới 50 case, không cân năm (2026: 0 case), chưa điền evidence/notes; chỉ diễn giải lỗi gợi ý, không suy rộng toàn corpus. |
| Có kết luận chủ đề tăng/giảm từ 2020 không? | Không. Khác corpus, khác từ điển, khác phép đo (tỷ lệ bài mang nhãn vs tỷ trọng lượt từ khóa); chỉ đối chiếu mô tả có giới hạn. |
| OSINT có phải KU thứ 56 không? | Không; từ v3 OSINT được gộp vào Human Security / Social Engineering. |
| Có thể tái tạo hay không? | Có manifest SHA-256, script chọn mẫu, hướng dẫn tái chạy bảng không cần corpus; lệnh cần văn bản chỉ chạy khi có dữ liệu cục bộ. |

## 5. Không làm trong demo

- Không chiếu toàn bộ văn bản write-up tải về hoặc thư mục `analysis_ready/`.
- Không đọc/gán nhãn thử ca mù 100.
- Không nói “đã phân loại đúng 7.744 bài”, “AI chính xác hơn v3”, “KA/KU tăng/giảm so với bài báo”.
- Không chạy crawler toàn tập chỉ để chứng minh.

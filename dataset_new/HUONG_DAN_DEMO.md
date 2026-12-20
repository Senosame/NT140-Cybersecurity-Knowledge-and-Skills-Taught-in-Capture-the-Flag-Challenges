# Hướng dẫn demo đồ án NT140

**Mục tiêu:** trong 5–7 phút cho giảng viên/hội đồng thấy rõ: bài toán → dữ liệu → phương pháp → kết quả thăm dò → kiểm định → giới hạn. **Không** biến phần demo thành “AI phân loại đúng 7.744 bài”.

## 0. Nguyên tắc an toàn & liêm chính

- **Không chiếu toàn văn write-up bên thứ ba** trong buổi demo công khai; chỉ chiếu metadata, thống kê, bảng tổng hợp, hoặc vài dòng trích ngắn nếu được phép. Tệp văn bản/`analysis_ready/` nằm ngoài Git.
- **Không phân tích/gán nhãn thử 100 ca mù trên màn hình** (nếu không sẽ làm mất tính mù). Muốn minh họa cách điền phiếu, dùng một ca mẫu ngoài mẫu hoặc chỉ mô tả cột.
- **Không trình bày số liệu như đã kiểm định:** nói “thăm dò”, “độ phủ gợi ý”, “giới hạn n=100”, “không kết luận 2012–2020 vs 2021–2026”.
- Chuẩn bị sẵn phương án offline: ảnh chụp biểu đồ/CSV phòng khi mạng lỗi hoặc thiếu dữ liệu cục bộ.

## 1. Chuẩn bị trước 10 phút

```sh
cd /home/seno/NT140/NT140-Cybersecurity-Knowledge-and-Skills-Taught-in-Capture-the-Flag-Challenges
python -B dataset_new/summarize_classifications.py v1
python -B dataset_new/test_download_full_text.py
python -B dataset_new/compare_reviewed_cases.py
```

- Mở sẵn các tab: `README.md`, `dataset_new/KE_HOACH_DU_AN.md`, `dataset_new/KA_KU_DEFINITIONS.md`, `dataset_new/audit/g1/g1_exploratory_v1.svg`, `dataset_new/audit/kiem_dinh/blind_validation_100_guide.md`.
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
  - Từ điển thử nghiệm **254 từ/cụm từ** + quy tắc ngữ cảnh trong mã; cho phép **đa KU**; OSINT riêng ở `CTF_skill`, **không phải KU thứ 56**.
  - **AI không gán nhãn cả tập**; chỉ hỗ trợ thảo luận một số ca, được đánh dấu riêng (`group_reviewed_not_independent` / `assisted_review`), không dùng làm nhãn kiểm định độc lập.
  - Phân biệt rõ **độ phủ gợi ý ≠ độ đúng**.

### Phút 3:10–4:20 — Kết quả thăm dò & biểu đồ G1

- Chạy terminal:

```sh
python -B dataset_new/summarize_classifications.py v1
```

- Nói các số chính: **4.254/7.744 bài có ≥1 KU gợi ý (54,93%)**; v0 chỉ khớp từ 2.906/7.744 (37,53%); **3.490 bài chưa có KU v1, gồm 109 chỉ OSINT**.
- Mở `audit/g1/g1_exploratory_v1.svg`: giải thích mỗi điểm là tỷ lệ bài ưu tiên cùng năm mang nhãn v1; **chưa phải xu hướng đã kiểm định**; năm 2026 nét đứt; tỷ lệ này **không cùng phép đo** với tỷ trọng lượt từ khóa của bài báo.
- Tuyệt đối không nói “Data Security tăng so với 2020”.

### Phút 4:20–5:20 — Kiểm định mù 100 case

- Mở `audit/kiem_dinh/blind_validation_100_guide.md` và `blind_validation_100.csv` (chỉ tiêu đề + vài dòng đầu):
  - Mẫu 100 ID chọn ngẫu nhiên, seed `14020261217`, phân bổ năm **45/19/18/10/5/3**, từ 7.520 ID đủ điều kiện; loại 239 ID đã dùng/thảo luận trước; toàn bộ Jeopardy; cột chú giải trống.
  - Người rà không xem dự đoán v1/v2/phiếu người khác; nếu hỏi AI phải ghi `assisted_review` và ca đó không còn mù.
- Nói rõ giới hạn: n=100 chỉ cho **ước lượng tổng thể thăm dò (~±10 điểm % worst-case nếu dùng được toàn bộ)**; **không đủ precision/recall/F1 theo từng KU**, không suy rộng cho 239 ID đã loại hay 7.744 bài.

### Phút 5:20–6:00 — Tái lập & đóng gói

- Chạy terminal kiểm thử:

```sh
python -B dataset_new/test_download_full_text.py
python -B dataset_new/compare_reviewed_cases.py
```

- Nói repo có mã, URL, metadata, bảng kết quả, từ điển/định nghĩa; **không chứa toàn văn**; bản tải về/tập sạch cục bộ ngoài Git.
- Nếu còn giây: nhắc kế hoạch tiếp theo trong `ROADMAP_SAU_KIEM_DINH.md`: khóa phiếu 100 → quality/FP-FN → v3 trên tập phát triển riêng → báo cáo G1/G3/G4 có giới hạn.

## 3. Demo trên GitHub (không có mã nguồn cục bộ)

1. Mở repo → `README.md` (trạng thái, số liệu, cấu trúc).
2. Mở `dataset_new/KA_KU_DEFINITIONS.md` và `KA_KU_REVIEW_GUIDE.md`.
3. Mở `dataset_new/audit/du_lieu/quality_report.md`, `corpus_sha256_manifest_v1.csv`.
4. Mở `dataset_new/audit/phan_loai/classified_all_v1_exploratory.md` và `v1_percentages.csv` (chỉ xem sau khi nói rõ đây là gợi ý chưa kiểm định).
5. Mở `dataset_new/audit/g1/g1_exploratory_v1.svg` và `g1_doi_chieu_mo_ta_bai_bao.svg`.
6. Mở `dataset_new/audit/kiem_dinh/blind_validation_100_guide.md` (không mở phiếu đã/đang rà nếu có).

## 4. Câu hỏi hội đồng dễ hỏi & trả lời ngắn

| Câu hỏi | Trả lời gợi ý |
|---|---|
| Tại sao không AI gán nhãn cả 7.744 bài? | Chưa có nhãn chuẩn để đo, AI không tái lập/kiểm toán tốt, rủi ro nội dung không tin cậy/bản quyền; AI chỉ hỗ trợ ca khó và được ghi dấu. |
| 54,93% nghĩa là gì? | Độ phủ gợi ý của quy tắc v1; không phải tỷ lệ đúng. |
| Tại sao mẫu 100, không 25? | 100 cho sai số lấy mẫu worst-case ~±10 điểm % nếu dùng được toàn bộ; 25 chỉ ±~20 điểm %, dùng làm pilot. |
| Có kết luận chủ đề tăng/giảm từ 2020 không? | Không. Khác corpus, khác từ điển, khác phép đo (tỷ lệ bài mang nhãn vs tỷ trọng lượt từ khóa); chỉ đối chiếu mô tả có giới hạn. |
| OSINT có phải KU thứ 56 không? | Không; OSINT là kỹ năng CTF ở cột `CTF_skill` riêng. |
| Có thể tái tạo hay không? | Có manifest SHA-256, script chọn mẫu, hướng dẫn tái chạy bảng không cần corpus; lệnh cần văn bản chỉ chạy khi có dữ liệu cục bộ. |

## 5. Không làm trong demo

- Không chiếu toàn bộ văn bản write-up tải về hoặc thư mục `analysis_ready/`.
- Không đọc/gán nhãn thử ca mù 100.
- Không nói “đã phân loại đúng 7.744 bài”, “AI chính xác hơn v1”, “KA/KU tăng/giảm so với bài báo”.
- Không chạy crawler toàn tập chỉ để chứng minh.

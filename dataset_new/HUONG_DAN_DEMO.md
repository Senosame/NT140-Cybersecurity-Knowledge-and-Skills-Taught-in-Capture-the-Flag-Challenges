# Hướng dẫn demo đồ án NT140

**Mục tiêu:** trong 5–7 phút cho giảng viên/hội đồng thấy rõ: bài toán → dữ liệu → phương pháp → kết quả thăm dò → G2 assisted review → giới hạn. **Không** biến phần demo thành “AI phân loại đúng 7.744 bài”.

## 0. Nguyên tắc an toàn & liêm chính

- **Không chiếu toàn văn write-up bên thứ ba** trong buổi demo công khai; chỉ chiếu metadata, thống kê, bảng tổng hợp, hoặc vài dòng trích ngắn nếu được phép. Tệp văn bản/`analysis_ready/` nằm ngoài Git.
- **Không phân tích/gán nhãn thử các ca mới trên màn hình** (nếu không sẽ làm mất tính mù của quy trình). Muốn minh họa cách điền phiếu, dùng một ca mẫu ngoài mẫu hoặc chỉ mô tả cột.
- **Không trình bày số liệu như đã kiểm định:** nói “thăm dò”, “độ phủ gợi ý”, “assisted review — LLM gợi ý, người rà chốt”, “không kết luận 2012–2020 vs 2021–2026”. Không gọi P/R/F1 là chính thức.
- Chuẩn bị sẵn phương án offline: ảnh chụp biểu đồ/CSV phòng khi mạng lỗi hoặc thiếu dữ liệu cục bộ.

## 1. Chuẩn bị trước 10 phút

```sh
cd /home/seno/NT140/NT140-Cybersecurity-Knowledge-and-Skills-Taught-in-Capture-the-Flag-Challenges
python -B dataset_new/summarize_classifications.py v3
python -B dataset_new/test_download_full_text.py
python -B dataset_new/compare_reviewed_cases.py
python -B dataset_new/make_blind_validation_sample_100.py
python -B dataset_new/make_blind_validation_v3_holdout_50.py
```

- Mở sẵn các tab: `BAO_CAO_DU_AN.md`, `dataset_new/KA_KU_DEFINITIONS.md`, `dataset_new/audit/g1/g1_exploratory_v3.svg`, `dataset_new/audit/kiem_dinh/g2_assisted_100_summary.md`, `g2_assisted_100_locked.csv`, `g2_assisted_100_comparison.csv`.
- Nếu muốn chiếu thêm bộ 50 case chẩn đoán cũ: mở `dataset_new/audit/kiem_dinh/validation_50_filled_summary.md`, nhưng nói rõ đó chỉ là **chẩn đoán nội bộ khi phát triển v3**.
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
  - Từ điển thử nghiệm **254 từ/cụm từ** + quy tắc ngữ cảnh trong mã; cho phép **đa KU**; OSINT được gộp vào **Human Security / Social Engineering** từ v3, **không phải KU thứ 56**; vẫn lưu `osint_signal`.
  - **AI không gán nhãn cả tập 7.744 bài**; chỉ hỗ trợ thảo luận một số ca hoặc gợi ý nhãn theo rubric cho phần G2 assisted review, luôn được ghi dấu `assisted_review`.
  - Phân biệt rõ **độ phủ gợi ý ≠ độ đúng**.

### Phút 3:10–4:20 — Kết quả thăm dò & biểu đồ G1

- Chạy terminal:

```sh
python -B dataset_new/summarize_classifications.py v3
```

- Nói các số chính: **4.594/7.744 bài có ≥1 KU gợi ý (59,32%)**; v0 chỉ khớp từ 2.906/7.744 (37,53%); **3.150 bài chưa có KU; tín hiệu OSINT 166 bài đã gộp vào Human Security / Social Engineering**.
- Mở `audit/g1/g1_exploratory_v3.svg`: giải thích mỗi điểm là tỷ lệ bài ưu tiên cùng năm mang nhãn v3; **chưa phải xu hướng đã kiểm định**; năm 2026 nét đứt; tỷ lệ này **không cùng phép đo** với tỷ trọng lượt từ khóa của bài báo.
- Tuyệt đối không nói “Data Security tăng so với 2020”.

### Phút 4:20–5:30 — G2: 100 case mới (assisted review)

- Mở `audit/kiem_dinh/g2_assisted_100_summary.md`, `g2_assisted_100_locked.csv` (dòng đầu) và `g2_assisted_100_comparison.csv`:
  - **Mẫu:** 100 ID mới rút ngẫu nhiên bằng seed `14020261221` từ **7.370 ID đủ điều kiện** trong corpus 7.744 (loại 374 ID trong corpus đã dùng trước đó); phân bổ năm **45/19/18/10/5/3**; cả 100 là Jeopardy; phiếu đã khóa, SHA-256 `bca873e8...14f0d`.
  - **Cách làm:** LLM đọc văn bản + rubric và gợi ý `text_quality`, `KA`, `KU`, `osint_signal`, `notes`, `evidence`; người rà kiểm tra và chốt nhãn cuối; mọi case gắn `assisted_review_2026-12-20`.
  - **Kết quả chính (thăm dò):**
    - Tất cả 100 case: khớp đúng tập KU **27/100 (27,0%)**; TP/FP/FN **55/39/82**; micro P/R/F1 **0,585 / 0,401 / 0,476**; KA khớp đúng 38/100; OSINT signal đồng thuận 93/100.
    - Chỉ 83 case `full_enough`: khớp đúng **21/83 (25,3%)**; TP/FP/FN **54/32/75**; micro P/R/F1 **0,628 / 0,419 / 0,502**; KA 31/83.
    - Chất lượng: 83 `full_enough`, 8 `summary_or_link`, 7 `unclear`, 2 `unreadable_or_blocked`; người rà chốt có ≥1 KU 88/100, v3 có ≥1 KU 60/100.
  - **Lỗi nổi bật:** v3 bỏ sót `Implementation` (FN 36), `System Access` (11), `Cryptanalysis` (9), `Social Engineering` (6), `Digital Forensics` (5); gán thừa `Cryptography` (FP 10), `Data Integrity and Authentication` (7), `Network Services` (5), `Component Reverse Engineering` (3), `Analysis and Testing` (3), `Network Defense` (3).
  - Nói rõ giới hạn: đây là **đối chiếu thăm dò có hỗ trợ AI (assisted review)**, **không phải precision/recall/F1 chính thức**; `n=100` chỉ cho ước lượng thăm dò (sai số worst-case 95% khoảng ±10 điểm % cho một tỷ lệ chung); không suy rộng cho 7.744 bài; không so trực tiếp với 50 case chẩn đoán cũ.
- Nếu muốn minh họa nhanh 2 case: dùng `39957` (2025, v3 khớp `Cryptanalysis; Cryptography`) và `38449` (2024, v3 bỏ sót `Implementation`); chỉ chiếu metadata + trích ngắn, không chiếu toàn văn.

### Phút 5:20–6:00 — Tái lập & đóng gói

- Chạy terminal kiểm thử:

```sh
python -B dataset_new/test_download_full_text.py
python -B dataset_new/compare_reviewed_cases.py
python -B dataset_new/make_blind_validation_sample_100.py
python -B dataset_new/make_blind_validation_v3_holdout_50.py
```

- Nói repo có mã, URL, metadata, bảng kết quả, từ điển/định nghĩa; **không chứa toàn văn**; bản tải về/tập sạch cục bộ ngoài Git.
- Nếu còn giây: nhắc việc tiếp theo trong `ROADMAP_SAU_KIEM_DINH.md` và báo cáo: hoàn thiện **G4** (2–3 phiếu kỹ năng), chốt hồ sơ tái hiện, nghiên cứu cải tiến quy tắc v3 trên **tập phát triển riêng** (không tối ưu trên 100 case đã khóa), viết báo cáo G1/G3/G4 có giới hạn.

## 3. Demo trên GitHub (không có mã nguồn cục bộ)

1. Mở repo → `README.md` (trạng thái, số liệu, cấu trúc).
2. Mở `dataset_new/KA_KU_DEFINITIONS.md` và `KA_KU_REVIEW_GUIDE.md`.
3. Mở `dataset_new/audit/du_lieu/quality_report.md`, `corpus_sha256_manifest_v1.csv`.
4. Mở `dataset_new/audit/phan_loai/classified_all_v3_exploratory.md` và `v3_percentages.csv` (chỉ xem sau khi nói rõ đây là gợi ý chưa kiểm định).
5. Mở `dataset_new/audit/g1/g1_exploratory_v3.svg` và `g1_doi_chieu_mo_ta_bai_bao.svg`.
6. Mở `dataset_new/audit/kiem_dinh/g2_assisted_100_summary.md`, `g2_assisted_100_locked.csv`, `g2_assisted_100_comparison.csv`; nếu cần lịch sử, mở thêm `validation_50_filled_summary.md` và nói rõ đó là chẩn đoán nội bộ 50 case cũ.

## 4. Câu hỏi hội đồng dễ hỏi & trả lời ngắn

| Câu hỏi | Trả lời gợi ý |
|---|---|
| Tại sao không AI gán nhãn cả 7.744 bài? | Chưa có nhãn chuẩn để đo, AI không tái lập/kiểm toán tốt, rủi ro nội dung không tin cậy/bản quyền; AI chỉ hỗ trợ thảo luận ca khó hoặc gợi ý nhãn cho phần G2 assisted review và luôn được ghi dấu. |
| 59,32% nghĩa là gì? | Độ phủ gợi ý của quy tắc v3 (4.594/7.744 bài có ≥1 KU); không phải tỷ lệ đúng. |
| Vì sao gọi là assisted review? | LLM gợi ý nhãn theo rubric, người rà kiểm tra và chốt nhãn cuối; mọi case gắn `assisted_review_2026-12-20`. Kết quả chỉ là thăm dò, không phải precision/recall/F1 chính thức. |
| Vì sao dùng 100 case mới? | 100 case mới (seed `14020261221`, 7.370 ID đủ điều kiện, phân bổ 45/19/18/10/5/3) cho kết quả thăm dò rộng hơn; 50 case cũ chỉ là chẩn đoán nội bộ khi phát triển v3. |
| 100 case đã đủ kết luận chưa? | Chưa. n=100 chỉ là thăm dò (sai số worst-case ~±10 điểm %), không đủ metric theo từng KU, không kết luận theo năm (2025–2026 chỉ 5/3 case); nhãn cuối có thể chịu ảnh hưởng của gợi ý LLM. |
| Có kết luận chủ đề tăng/giảm từ 2020 không? | Không. Khác corpus, khác từ điển, khác phép đo (tỷ lệ bài mang nhãn vs tỷ trọng lượt từ khóa); chỉ đối chiếu mô tả có giới hạn. |
| OSINT có phải KU thứ 56 không? | Không; từ v3 OSINT được gộp vào Human Security / Social Engineering, vẫn lưu `osint_signal`. |
| Có thể tái tạo hay không? | Có manifest SHA-256, script chọn mẫu, hướng dẫn tái chạy bảng không cần corpus; lệnh cần văn bản chỉ chạy khi có dữ liệu cục bộ. |

## 5. Không làm trong demo

- Không chiếu toàn bộ văn bản write-up tải về hoặc thư mục `analysis_ready/`.
- Không đọc/gán nhãn thử các ca mới trên màn hình.
- Không nói “đã phân loại đúng 7.744 bài”, “AI chính xác hơn v3”, “KA/KU tăng/giảm so với bài báo”, “v3 chính xác 27%”.
- Không gọi các chỉ số P/R/F1 trên 100 case là precision/recall/F1 chính thức.
- Không chạy crawler toàn tập chỉ để chứng minh.

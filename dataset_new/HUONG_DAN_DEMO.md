# Hướng dẫn demo đồ án NT140 (v4 hiện hành, 21/12/2026)

**Mục tiêu:** trong 5–7 phút cho giảng viên/hội đồng thấy rõ: bài toán → dữ liệu → phương pháp v4 → kết quả thăm dò → G2 tập phát triển → G3 audit v4 trên 34 bài Attack–Defense → G4 → giới hạn. **Không** biến phần demo thành “phân loại đúng 7.744 bài”.

## 0. Nguyên tắc an toàn & liêm chính

- **Không chiếu toàn văn write-up bên thứ ba** trong buổi demo công khai; chỉ chiếu metadata, thống kê, bảng tổng hợp, hoặc vài dòng trích ngắn nếu được phép. `analysis_ready/` và `downloaded/` nằm ngoài Git.
- **Không nói số liệu như đã kiểm định chính thức:** dùng “thăm dò”, “độ phủ gợi ý”, “assisted review — LLM gợi ý, người rà chốt”, “nhãn AI tham chiếu chưa qua người rà chốt”, “không kết luận 2012–2020 vs 2021–2026”. Không gọi P/R/F1 là chính thức.
- Chuẩn bị phương án offline: ảnh chụp biểu đồ/CSV phòng khi mạng lỗi hoặc thiếu dữ liệu cục bộ.

## 1. Chuẩn bị trước 10 phút

```sh
cd /home/seno/NT140/NT140-Cybersecurity-Knowledge-and-Skills-Taught-in-Capture-the-Flag-Challenges
python3 -B dataset_new/summarize_classifications.py v4
python3 -B dataset_new/test_download_full_text.py
python3 -B dataset_new/compare_reviewed_cases.py
```

- Mở sẵn các tab: `BAO_CAO_DU_AN.md`, `dataset_new/KA_KU_DEFINITIONS.md`, `dataset_new/audit/g1/g1_exploratory_v4.svg`, `dataset_new/audit/kiem_dinh/g2_assisted_100_summary.md`, `dataset_new/audit/g3/g3_full_review_summary.md`, `dataset_new/audit/g4/g4_skill_sheets.md`.
- Kiểm tra trước corpus local nếu demo trên máy: `ls dataset_new/analysis_ready/writeups/2021/Jeopardy | head` (không mở toàn văn lên màn hình).

## 2. Kịch bản demo (6 phút)

### Phút 0:00–0:40 — Mở đầu

- “Đồ án hỏi: write-up CTF 2021–2026 thể hiện KA/KU nào theo CSEC2017, và nhãn từ văn bản có đáng tin không?”
- Chỉ `README.md` và mô hình 3 giai đoạn trong `KE_HOACH_DU_AN.md`.

### Phút 0:40–2:00 — Dữ liệu & phễu kiểm toán

- Mở `dataset_new/audit/du_lieu/quality_report.md` hoặc slide số liệu:
  **14.713 URL → 11.836 tệp có văn bản (`ok`) → 7.744 tệp dẫn xuất ứng viên**.
- Nhấn mạnh: `ok` không chứng minh lời giải đầy đủ; `ctftimecanary` ở 11.782/11.836 tệp được xử lý trong bản dẫn xuất; 7.744 = 7.710 Jeopardy / 34 Attack–Defense / 624 sự kiện; 141 tệp trùng SHA-256; năm 2026 chưa trọn kỳ.
- Chỉ `dataset_new/audit/du_lieu/corpus_sha256_manifest_v1.csv` để thấy khóa phiên bản v1 bằng SHA-256.

### Phút 2:00–3:00 — Phương pháp phân loại v4

- Mở `KA_KU_DEFINITIONS.md` và `audit/phuong_phap/keywords_reference.md`:
  - Từ điển nền **254 từ/cụm từ** + **62 luật ngữ cảnh** trong `classify_all_v4.py`; cho phép **đa KU**; OSINT → **Human Security / Social Engineering** + `osint_signal` (không phải KU thứ 56).
  - **AI không gán nhãn cả tập 7.744 bài**; trong G2 100 case, LLM gợi ý theo rubric và người rà chốt; G3 audit v4 trên 34 bài Attack–Defense bằng AI-assisted review, chưa qua người rà chốt.
  - Phân biệt rõ **độ phủ gợi ý ≠ độ đúng**.

### Phút 3:00–4:05 — Kết quả thăm dò v4 & G1

- Chạy terminal:

```sh
python3 -B dataset_new/summarize_classifications.py v4
```

- Nói số chính: **5.248/7.744 bài có ≥1 KU gợi ý (67,77%)**; 2.496 bài chưa có KU; OSINT 417 bài; top KU: Implementation 2.101, Cryptography 1.648, Component Reverse Engineering 1.215, Digital Forensics 935.
- Mở `audit/g1/g1_exploratory_v4.svg`: mỗi điểm là tỷ lệ bài ưu tiên cùng năm mang nhãn v4; **chưa phải xu hướng đã kiểm định**; 2026 nét đứt; tỷ lệ này **không cùng phép đo** với bài báo.
- Tuyệt đối không nói “Data Security tăng so với 2020”.

### Phút 4:05–5:25 — G2 tập phát triển & G3 audit v4

- Mở `audit/kiem_dinh/g2_assisted_100_summary.md`: mẫu 100 ID seed `14020261221` từ 7.370 ID đủ điều kiện (loại 374 ID), phân bổ 45/19/18/10/5/3, cả 100 Jeopardy; LLM gợi ý + người rà chốt; khóa SHA-256 `bca873e8...14f0d`. V4 **in-sample** 96/100 khớp đúng tập KU; 83 `full_enough`: 80/83 (96,4%); TP/FP/FN 136/3/1; P/R/F1 0,978/0,993/0,986. Nói rõ đây là **tập phát triển**, không phải kết quả chính thức.
- Mở `audit/g3/g3_full_review_summary.md`, mục 3. V4 gán ít nhất một KU cho **25/34** bài (51 lượt KU); AI gán cho **30/34** bài (90 lượt KU). Trên cùng 34 bài, v4 và AI khớp toàn bộ tập KU ở **7/34** bài (4 bài cùng trống), tập KA ở **11/34** bài. Nhãn AI chưa qua người rà chốt; chỉ dùng để chẩn đoán sai khác, không đo độ chính xác chính thức.
- Trỏ vào dòng `Deployment and Maintenance`: 0 bài ở v4, 15 ở AI. Mở ID `39632` trong `g3_full_review_34.csv`: AI ghi nhận lỗi cấu hình dù `has_defense_or_patch=no`. V5 nhận diện trường hợp này.
- Mở `audit/phan_loai/v5_comparison.md`. Trên 34 bài G3, số cặp (ID, KU) chung với AI từ 35 lên 52, chỉ luật từ 16 xuống 11, chỉ AI từ 55 xuống 38. Khớp tập KA từ 11/34 lên 17/34; khớp trọn tập KU vẫn 7/34 (4 cùng trống). V5 được xây dựng sau khi xem G3 nên đây là đối chiếu in-sample với nhãn AI chưa qua người rà chốt.

### Phút 5:25–6:00 — G4 & đóng gói

- G4: 3 phiếu kỹ năng (`37971`, `38238`, `40450`) phân biệt kiến thức nền với thao tác quan sát được; không đo hiệu quả học tập.
- Chạy/trình bày kiểm thử:

```sh
python3 -B dataset_new/test_download_full_text.py
python3 -B dataset_new/compare_reviewed_cases.py
```

- Nói repo có mã, URL, metadata, bảng kết quả, từ điển/định nghĩa; **không chứa toàn văn**; bản tải về/tập sạch chỉ lưu cục bộ ngoài Git.
- Việc tiếp theo: kiểm tra v5 trên dữ liệu khác có người rà chốt; nhờ người rà chốt lại nhãn G3; hoàn thiện hồ sơ tái hiện 2012–2020.

## 3. Câu hỏi hội đồng dễ hỏi & trả lời ngắn

| Câu hỏi | Trả lời gợi ý |
|---|---|
| Tại sao không AI gán nhãn cả 7.744 bài? | Chưa có nhãn chuẩn để đo, khó kiểm toán/tái lập, rủi ro nội dung không tin cậy; AI chỉ hỗ trợ thảo luận, gợi ý nhãn theo rubric cho G2 và rà toàn bộ 34 Attack–Defense ở G3 (chưa qua người rà chốt). |
| 67,77% nghĩa là gì? | Độ phủ gợi ý của v4 (5.248/7.744 bài có ≥1 KU); không phải tỷ lệ đúng. |
| Vì sao 96/100 chỉ là in-sample? | G2 là tập phát triển đã dùng để điều chỉnh quy tắc v4; cần quy trình rà mới trên tập tách riêng nếu muốn đánh giá ngoài tập phát triển. |
| 100 case G2 và 34 bài AD đã đủ kết luận chưa? | Chưa; n=100 Jeopardy và n=34 Attack–Defense chỉ là thăm dò/mô tả, không đủ metric theo từng KU/năm; không suy rộng cho 7.744 bài. |
| Có kết luận chủ đề tăng/giảm từ 2020 không? | Không; khác corpus, từ điển, phép đo; thiếu toàn văn/từ điển cũ cùng pipeline. |
| OSINT có phải KU thứ 56 không? | Không; OSINT được gộp vào Human Security / Social Engineering, vẫn lưu `osint_signal`. |
| Có thể tái tạo hay không? | Có manifest SHA-256, mã v4, script tổng hợp/G1; lệnh cần văn bản chỉ chạy khi có dữ liệu cục bộ hợp lệ. |

## 4. Không làm trong demo

- Không chiếu toàn bộ văn bản write-up tải về hoặc thư mục `analysis_ready/`.
- Không nói “đã phân loại đúng 7.744 bài”, “v4 chính xác 96%”, “KA/KU tăng/giảm so với bài báo”.
- Không gọi các chỉ số P/R/F1 trên 100 case là precision/recall/F1 chính thức.
- Không chạy crawler toàn tập chỉ để chứng minh.

# Tỷ lệ chủ đề v1 và thử lọc v2 — KHÔNG so trực tiếp với % bài báo

Ngày 09/12/2026; **7.744 ứng viên** đã làm sạch đoạn rác nhận dạng được, chưa xác thực thủ công toàn văn hết. Bảng từng bài: [`classified_all_v1_exploratory.csv`](classified_all_v1_exploratory.csv) và [`classified_all_v2_exploratory.csv`](classified_all_v2_exploratory.csv). Tính lại bảng 8 KA/55 KU và từng năm với `python -B dataset_new/summarize_classifications.py v1` hoặc `v2` → [`v1_percentages.csv`](v1_percentages.csv), [`v2_percentages.csv`](v2_percentages.csv). Nhãn OSINT **ngoài 55 KU**.

**Hai phần trăm KHÁC nhau**:

1. `prevalence_all_pct` = **số bài có nhãn / 7.744 × 100%**. Một bài có thể thuộc nhiều KA/KU; các tỷ lệ không cộng thành 100%. Mẫu số này gồm cả bài không gán được KU.
2. `mean_equal_label_share_among_KU_articles_pct` = với mỗi bài **có KU**, chia đều 1 điểm cho các KU của bài; lấy trung bình tỷ trọng trong **4.254 bài có KU (v1)** hoặc **4.287 bài có KU (v2)**. Các KA cộng xấp xỉ 100% vì phần chia đều theo KU. **Đây chỉ là phép tổng hợp nhãn nhị phân gần dạng trình bày của bài báo, KHÔNG phải tỷ trọng số lần khớp từ khóa theo mỗi bài mà bài báo dùng**; KHÔNG so trực tiếp với % KA/KU trong bài báo.

## V1: tỷ lệ 8 KA

| KA | Số bài mang KA | % trên 7.744 bài | % chia đều nhãn trong 4.254 bài có KU |
|---|---:|---:|---:|
| Data Security | 2.677 | 34,57% | 54,95% |
| Software Security | 1.072 | 13,84% | 19,05% |
| Component Security | 1.145 | 14,79% | 19,54% |
| Connection Security | 99 | 1,28% | 1,25% |
| System Security | 340 | 4,39% | 4,67% |
| Human Security | 37 | 0,48% | 0,46% |
| Organizational Security | 3 | 0,04% | 0,04% |
| Societal Security | 2 | 0,03% | 0,04% |

**Độ phủ v1:** 4.254/7.744 bài (54,93%) có ít nhất một KU; 3.490 bài không có KU, trong đó **109 chỉ mang nhãn OSINT**, còn **3.381 không có KU/OSINT**. Có 167 bài mang OSINT (khoảng 2,16%); đây cũng chỉ là gợi ý dựa trên quy tắc chưa kiểm định. Trong 7.744 bài, chỉ **17 bài đã được nhóm trao đổi** và gắn trạng thái rà thủ công *không độc lập*.

## V1: 12 KU được gán ở nhiều bài nhất (toàn bộ 55 KU trong CSV)

| KU | Số bài | % trên 7.744 bài | % chia đều nhãn trong 4.254 bài có KU |
|---|---:|---:|---:|
| Cryptography | 1.961 | 25,32% | 34,50% |
| Component Reverse Engineering | 1.142 | 14,75% | 19,52% |
| Implementation | 894 | 11,54% | 16,79% |
| Digital Forensics | 674 | 8,70% | 11,06% |
| Cryptanalysis | 366 | 4,73% | 4,44% |
| Data Integrity and Authentication | 319 | 4,12% | 4,75% |
| System Control | 241 | 3,11% | 3,29% |
| Analysis and Testing | 121 | 1,56% | 1,47% |
| Deployment and Maintenance | 69 | 0,89% | 0,66% |
| Network Defense | 68 | 0,88% | 0,74% |
| System Access | 56 | 0,72% | 0,79% |
| Common Systems Architecture | 50 | 0,65% | 0,59% |

**Cảnh báo về xếp hạng:** Từ điển v0 chỉ có 254 từ gốc, v1 thêm một số dấu hiệu ngữ cảnh; một số nhãn CSEC2017 là **quy ước mở rộng của nhóm cho CTF** (ví dụ encoding→Cryptography). Tỷ lệ cao hơn **không chứng minh** KA/KU được học hoặc giải nhiều hơn; tỷ lệ thấp/0 **không chứng minh** chủ đề không xuất hiện.

## V2: lọc thêm và phân loại lại toàn tập

V2 là **một phiên bản riêng**, chạy từ kết quả v1 với một số quy tắc có ngữ cảnh: nhận diện `SQLi`, bypass admin kiểu Node, lỗi SQL nối chuỗi, `open redirect`, một số câu mô tả injection bằng tiếng Trung và dấu hiệu OSINT nguồn mở. **Bốn ID** đã biết chỉ là tóm tắt/liên kết được chuyển sang `needs_full_text_review`, không gán KU tự động; chưa quét hết mọi văn bản thiếu. Giữ 17 nhãn nhóm đã trao đổi, không sửa v1/v0.

| Thước đo độ phủ | V1 | V2 |
|---|---:|---:|
| Bài có ít nhất 1 KU | 4.254 (54,93%) | 4.287 (55,36%) |
| Bài mang OSINT | 167 (2,16%) | 207 (2,67%) |
| Không có cả KU/OSINT theo quy tắc | 3.381 | 3.309 |
| Tệp đã biết thiếu toàn văn, cần xem lại | Chỉ cảnh báo, còn có thể được gán | 4 bài tạm không gán |

V2 làm đổi nhãn của **81 bài**; **con số này không phải 81 lỗi đã sửa đúng**. Ví dụ `38383` (SQLi) nay có `Software Security → Implementation`; `40543` (mô tả injection chủ yếu bằng tiếng Trung) nay có nhãn này; `34143` (một câu và hai liên kết) được chuyển sang chờ toàn văn. Cũng có thể xuất hiện gán nhầm mới. Bài `41122` nay nhận `Implementation` nhưng vẫn cần người kiểm tra độc lập.

| KA | V2: % bài có KA trên 7.744 bài | V2: % chia đều nhãn trong 4.287 bài có KU |
|---|---:|---:|
| Data Security | 34,57% | 54,50% |
| Software Security | 14,33% | 19,70% |
| Component Security | 14,77% | 19,36% |
| Connection Security | 1,28% | 1,24% |
| System Security | 4,44% | 4,66% |
| Human Security | 0,48% | 0,46% |
| Organizational Security | 0,04% | 0,04% |
| Societal Security | 0,03% | 0,04% |

**Kết luận được phép nói lúc này:** “Đã lập được bảng gợi ý KA/KU cho tập mới và kiểm tra độ phủ theo v1/v2. Số liệu chủ đề **mang tính thử nghiệm**, chưa biết precision/recall nên chưa so sánh xu hướng với bài báo.” Không nói “v2 chính xác hơn v1” chỉ vì tỷ lệ có nhãn tăng. Bước sau: một người khác gán nhãn mù trên bài **chưa dùng để viết quy tắc**, ghi bất đồng, rồi tính độ đúng/bỏ sót theo KA/KU trước khi dùng các phần trăm làm kết quả nghiên cứu.

# Phân loại thử nghiệm v1 — toàn bộ 7.744 bài ứng viên sạch

Phiên bản: `team_rules_v1_exploratory_2026-12-09`; từ điển đầu vào: `keywords_team_pilot_v0.json` (SHA-256 `58ce26dd8854721db915aa6a172dea5ffa9938b4ab2a50a54b9962df8b8ebe43`); quy tắc bổ sung: `classify_all_v1_exploratory.py`. Chạy lại bằng `python -B dataset_new/classify_all_v1_exploratory.py`.

**Đây là sàng lọc tự động CHƯA kiểm định**, không phải tái hiện từ điển/thuật toán của bài báo. Tất cả 7.744 ID đều có một dòng trong `classified_all_v1_exploratory.csv`, kể cả bài không gán được nhãn. Các nhãn nhóm chọn thủ công chỉ ghi đè trên 17 ID ở `../kiem_dinh/group_reviewed_cases.csv` và được đánh dấu `group_reviewed_not_independent`; không phải nhãn chuẩn độc lập. OSINT nằm ở cột kỹ năng riêng, **không phải KU thứ 56**.

## Độ phủ theo năm (đây KHÔNG phải precision/recall)

| Năm | Ứng viên | Có ≥1 KU | Không KU/OSINT | Có OSINT | Nhóm đã rà |
|---|---:|---:|---:|---:|---:|
| overall | 7744 | 4254 | 3381 | 167 | 17 |
| 2021 | 3450 | 1944 | 1456 | 74 | 5 |
| 2022 | 1450 | 781 | 657 | 34 | 2 |
| 2023 | 1413 | 748 | 647 | 20 | 4 |
| 2024 | 794 | 419 | 358 | 24 | 2 |
| 2025 | 419 | 233 | 177 | 10 | 2 |
| 2026 | 218 | 129 | 86 | 5 | 2 |

**Lưu ý mẫu số:** `Không KU/OSINT` chỉ đếm dòng không có cả hai lớp nhãn; có thể có OSINT nhưng không KU. Mỗi bài có thể có nhiều KU. Một từ khớp không chứng minh kỹ thuật đó được sử dụng; ví dụ câu phủ định và phần đề bài vẫn có thể gây dương tính giả.

## Số bài gán từng KA (đa nhãn, chỉ để rà độ hợp lý)

| KA | Số bài |
|---|---:|
| Data Security | 2677 |
| Software Security | 1072 |
| Component Security | 1145 |
| Connection Security | 99 |
| System Security | 340 |
| Human Security | 37 |
| Organizational Security | 3 |
| Societal Security | 2 |

## 15 KU có nhiều bài nhất (KHÔNG phải thứ hạng nghiên cứu)

| KU | Số bài |
|---|---:|
| Cryptography | 1961 |
| Component Reverse Engineering | 1142 |
| Implementation | 894 |
| Digital Forensics | 674 |
| Cryptanalysis | 366 |
| Data Integrity and Authentication | 319 |
| System Control | 241 |
| Analysis and Testing | 121 |
| Deployment and Maintenance | 69 |
| Network Defense | 68 |
| System Access | 56 |
| Common Systems Architecture | 50 |
| Social Engineering | 21 |
| Network Services | 18 |
| Identity Management | 15 |

## Ranh giới phương pháp

- Bản v0 (`pilot_ka.csv`, `pilot_ku.csv`) được giữ nguyên; không so trực tiếp số v0/v1 như thước đo chất lượng. 17 bài đã xem có tham gia hình thành quy tắc v1, **không được dùng làm tập kiểm tra độc lập**.
- Quy tắc mở rộng cho encoding→Cryptography, DNS history→Digital Forensics và web content discovery→Implementation là lựa chọn của nhóm khi nghiên cứu CTF, **không phải định nghĩa CSEC2017 gốc**.
- OSINT yêu cầu dấu hiệu nguồn mở kèm thao tác tra cứu; có thể bỏ sót OSINT diễn đạt bằng từ khác hoặc gán nhầm khi chỉ mô tả đề. Các từ tiếng Pháp, Nhật, Trung, Nga cũng có thể bị bỏ sót.
- `automatic_signals` là dấu vết quy tắc/từ khớp, không phải bằng chứng con người đã đọc. `quality_warning` chỉ đánh dấu ít tệp đã biết là ngắn/link; tệp khác vẫn có thể thiếu toàn văn.
- Cần mẫu ngẫu nhiên/độc lập có hai người gán nhãn, báo bất đồng và kiểm tra sai/bỏ sót trước khi dùng số v1 để kết luận phân bố KA/KU hay so với bài báo.

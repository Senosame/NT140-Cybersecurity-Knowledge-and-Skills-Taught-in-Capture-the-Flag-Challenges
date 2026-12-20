# Phân loại v1 thăm dò trên tập tái hiện cũ 2012–2020 (14.383 write-up)

**Đây là kết quả sàng lọc tự động CHƯA kiểm định, áp dụng nguyên bộ quy tắc v1 của nhóm cho 2021–2026 lên tập tái hiện 2012–2020. Không phải kết luận xu hướng chủ đề và không thay thế báo cáo tái hiện NTF.**

- Phiên bản: `team_rules_v1_exploratory_2026-12-09_on_old_2012_2020_2026-12-20`
- Từ điển: `keywords_team_pilot_v0.json` (SHA-256 `58ce26dd8854721db915aa6a172dea5ffa9938b4ab2a50a54b9962df8b8ebe43`)
- Dòng dữ liệu: **14,383** (chỉ metadata + nhãn, không có toàn văn)
- Kiểm tra trùng ID với tập 2021–2026: **0**

## 1. Kiểm tra đầu vào và làm sạch

Tập đầu vào có 14.383 tệp, 14.301 Jeopardy / 82 Attack–Defense; số lượng theo năm và thể thức khớp log tái hiện; không có ID trùng. Đã loại dòng `ctftimecanary` (kể cả trường hợp URL đã bị lược) trước khi phân loại; không sửa tệp gốc. Không áp dụng 17 nhãn nhóm đã rà của tập 2021–2026.

- Tệp có dòng canary được loại: **10,828**; còn sót canary: **0**
- Độ dài văn bản sau làm sạch: min **0**, trung vị **1,879**, max **703,205** ký tự
- Số bài sau làm sạch rỗng hoàn toàn: **548** (các tệp chỉ chứa dòng canary); dưới 40 ký tự: **2,094**; dưới 200 ký tự: **3,296**. Vẫn giữ toàn bộ 14.383 bài cho kết quả chính để khớp tập tái hiện; bảng độ nhạy cho nhóm ≥200 ký tự ở mục 3.1.

## 2. Kết quả trên toàn bộ 14.383 bài

| Chỉ tiêu | Số bài | Tỷ lệ trên 14.383 |
|---|---:|---:|
| Có ≥1 KU v1 | 7,144 | 49.67% |
| Không KU/OSINT | 7,198 | 50.05% |
| Có OSINT (`CTF_skill`) | 159 | 1.11% |

Trạng thái nhãn: `automatic_exploratory` = 7,185; `unclassified` = 7,198.

### 2.1. Theo năm

| Năm | Số bài | Có ≥1 KU | Tỷ lệ có KU | Không KU/OSINT | Có OSINT |
|---|---:|---:|---:|---:|---:|
| 2012 | 98 | 17 | 17.35% | 81 | 0 |
| 2013 | 142 | 24 | 16.90% | 118 | 0 |
| 2014 | 118 | 39 | 33.05% | 78 | 2 |
| 2015 | 418 | 214 | 51.20% | 204 | 0 |
| 2016 | 1,838 | 840 | 45.70% | 997 | 20 |
| 2017 | 2,140 | 987 | 46.12% | 1,150 | 16 |
| 2018 | 3,306 | 1,767 | 53.45% | 1,534 | 26 |
| 2019 | 3,051 | 1,618 | 53.03% | 1,427 | 18 |
| 2020 | 3,272 | 1,638 | 50.06% | 1,609 | 77 |

### 2.2. Theo thể thức

| Thể thức | Số bài | Có ≥1 KU | Tỷ lệ có KU | Không KU/OSINT | Có OSINT |
|---|---:|---:|---:|---:|---:|
| Jeopardy | 14,301 | 7,096 | 49.62% | 7,164 | 158 |
| Attack-Defense | 82 | 48 | 58.54% | 34 | 1 |

### 2.3. Số bài gán từng KA (đa nhãn)

| KA | Số bài | Tỷ lệ trên 14.383 |
|---|---:|---:|
| Data Security | 4,820 | 33.51% |
| Software Security | 2,119 | 14.73% |
| Component Security | 2,305 | 16.03% |
| Connection Security | 249 | 1.73% |
| System Security | 727 | 5.05% |
| Human Security | 17 | 0.12% |
| Organizational Security | 21 | 0.15% |
| Societal Security | 4 | 0.03% |

### 2.4. 15 KU có nhiều bài nhất (đa nhãn, không phải thứ hạng nghiên cứu)

| KU | Số bài |
|---|---:|
| Cryptography | 3,722 |
| Component Reverse Engineering | 2,304 |
| Implementation | 1,740 |
| Digital Forensics | 1,552 |
| Cryptanalysis | 864 |
| System Control | 561 |
| Data Integrity and Authentication | 511 |
| Analysis and Testing | 227 |
| Deployment and Maintenance | 226 |
| Network Defense | 140 |
| Common Systems Architecture | 139 |
| System Access | 56 |
| Secure Communication Protocols | 54 |
| Distributed Systems Architecture | 38 |
| Network Services | 35 |

## 3. Kiểm tra độ nhạy và giới hạn

### 3.1. Nhóm bài có văn bản sạch ≥200 ký tự (giống ngưỡng ưu tiên của tập 2021–2026)

Trong 11,087 bài, có ≥1 KU: **6,888 (62.13%)**; không KU/OSINT: **4,159**; OSINT: **158**.

### 3.2. Giới hạn diễn giải

- Đây là v1 áp lên tập tái hiện 14.383 write-up (khác 15.963 write-up của bài báo); không phải bản tái hiện NTF và không thay thế `BAO_CAO_TAI_HIEN_2012_2020.md`.
- v1 được phát triển trên giai đoạn 2021–2026 (17 ca nhóm trao đổi), nên là kiểm tra ngoài miền; tỷ lệ sai/bỏ sót trên tập cũ chưa được kiểm định thủ công.
- Tập cũ có 3,296 bài sau làm sạch dưới 200 ký tự (trong đó 548 bài rỗng sau khi loại dòng canary), trong khi tập mới chỉ gồm bài ưu tiên ≥200 ký tự; bảng 3.1 chỉ là kiểm tra độ nhạy, không biến phép so sánh thành mẫu xác suất.
- Không sử dụng kết quả này để kết luận KA/KU tăng/giảm giữa 2012–2020 và 2021–2026; không trộn với bảng NTF tái hiện.

## 4. Tệp kèm

- `classified_old_v1_exploratory.csv`: 14.383 dòng, mỗi ID một dòng.
- Script: `dataset_new/classify_old_v1_exploratory.py`.

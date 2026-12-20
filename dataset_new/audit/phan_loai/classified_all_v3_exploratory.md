# Phân loại v3 thăm dò trên tập new (7,744 bài)

**Kết quả thăm dò CHƯA KIỂM ĐỊNH CHÍNH THỨC — v3 thay thế v1 làm phiên bản hiện hành, nhưng không phải kết quả chính thức/ground truth và không dùng để kết luận xu hướng.**

- Phiên bản: `team_rules_v3_exploratory_2026-12-20`
- Từ điển nền: `keywords_team_pilot_v0.json` (SHA-256 `58ce26dd8854721db915aa6a172dea5ffa9938b4ab2a50a54b9962df8b8ebe43`) + `V3_EXTRA_TERMS`
- Đầu vào: `/home/seno/NT140/NT140-Cybersecurity-Knowledge-and-Skills-Taught-in-Capture-the-Flag-Challenges/dataset_new/analysis_ready/writeups`; số bài đã xử lý: **7,744**
- OSINT được gộp vào **Human Security / Social Engineering** (không tạo KU thứ 56); số bài có tín hiệu OSINT: **166**.

## 1. Kiểm tra đầu vào

- Dòng canary đã loại (chế độ old): **0** tệp; còn sót: **0**.
- Độ dài văn bản sau làm sạch: min **200**, trung vị **2,021**, max **527,150** ký tự.

## 2. Kết quả tổng hợp

| Chỉ tiêu | Số bài | Tỷ lệ |
|---|---:|---:|
| Có ≥1 KU v3 | 4,594 | 59.32% |
| Không KU | 3,150 | 40.68% |
| Có tín hiệu OSINT | 166 | 2.14% |

### 2.1. Theo năm

| Năm | Số bài | Có ≥1 KU | Tỷ lệ | Không KU | OSINT |
|---|---:|---:|---:|---:|---:|
| 2021 | 3,450 | 2,090 | 60.58% | 1,360 | 74 |
| 2022 | 1,450 | 846 | 58.34% | 604 | 34 |
| 2023 | 1,413 | 794 | 56.19% | 619 | 19 |
| 2024 | 794 | 458 | 57.68% | 336 | 24 |
| 2025 | 419 | 265 | 63.25% | 154 | 10 |
| 2026 | 218 | 141 | 64.68% | 77 | 5 |

### 2.2. Theo thể thức

| Thể thức | Số bài | Có ≥1 KU | Tỷ lệ | Không KU | OSINT |
|---|---:|---:|---:|---:|---:|
| Attack-Defense | 34 | 24 | 70.59% | 10 | 0 |
| Jeopardy | 7,710 | 4,570 | 59.27% | 3,140 | 166 |

### 2.3. Số bài gán từng KA (đa nhãn)

| KA | Số bài | Tỷ lệ trên tổng |
|---|---:|---:|
| Data Security | 2,776 | 35.85% |
| Software Security | 1,106 | 14.28% |
| Component Security | 1,043 | 13.47% |
| Connection Security | 479 | 6.19% |
| System Security | 349 | 4.51% |
| Human Security | 243 | 3.14% |
| Organizational Security | 180 | 2.32% |
| Societal Security | 1 | 0.01% |

### 2.4. 20 KU có nhiều bài nhất (đa nhãn)

| KU | Số bài |
|---|---:|
| Cryptography | 2,052 |
| Component Reverse Engineering | 1,039 |
| Implementation | 926 |
| Digital Forensics | 678 |
| Cryptanalysis | 382 |
| Data Integrity and Authentication | 348 |
| Network Services | 280 |
| System Control | 247 |
| Social Engineering | 188 |
| Network Defense | 171 |
| Systems Administration | 170 |
| Analysis and Testing | 123 |
| Deployment and Maintenance | 71 |
| System Access | 56 |
| Common Systems Architecture | 53 |
| Network Implementations | 51 |
| Identity Management | 40 |
| Distributed Systems Architecture | 30 |
| Personal Data Privacy and Security | 18 |
| Ethics | 10 |

## 3. Thay đổi v3 so với v1 (v1 đã được lưu trữ ngoài repo)

- OSINT → Human Security / Social Engineering; không còn là lớp `CTF_skill` riêng trong script này.
- Matching từ điển có biến thể số nhiều/động từ (ví dụ `network service` khớp `network services`).
- Thêm luật ngữ cảnh cho Connection, Organizational, Human, Societal Security.
- **Connection, Organizational và Societal Security chỉ được gán qua luật ngữ cảnh** (không gán từ từ khóa đơn lẻ/đoạn mô tả); các từ khóa tương ứng bị bỏ qua ở bước khớp từ điển.
- Bỏ `static_binary_inspection` cũ; chỉ dùng `strings` khi gần artifact nhị phân và giữ các công cụ/hành động RE rõ ràng; bỏ `grep` khỏi rule CRE.
- Không áp dụng 17 nhãn `group_reviewed` của tập 2021–2026; tất cả dòng là tự động.

**Giới hạn:** v3 vẫn là bộ quy tắc thăm dò chưa kiểm định chính thức; kết quả phụ thuộc từ điển/quy tắc nhóm tự xây và chỉ nên dùng như gợi ý có ghi rõ giới hạn.

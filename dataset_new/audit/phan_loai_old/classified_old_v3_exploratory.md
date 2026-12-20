# Phân loại v3 thăm dò trên tập old (14,383 bài)

**Kết quả thăm dò CHƯA KIỂM ĐỊNH CHÍNH THỨC — v3 thay thế v1 làm phiên bản hiện hành, nhưng không phải kết quả chính thức/ground truth và không dùng để kết luận xu hướng.**

- Phiên bản: `team_rules_v3_exploratory_2026-12-20`
- Từ điển nền: `keywords_team_pilot_v0.json` (SHA-256 `58ce26dd8854721db915aa6a172dea5ffa9938b4ab2a50a54b9962df8b8ebe43`) + `V3_EXTRA_TERMS`
- Đầu vào: `/home/seno/Downloads/old_corpus_2012_2020/writeups`; số bài đã xử lý: **14,383**
- OSINT được gộp vào **Human Security / Social Engineering** (không tạo KU thứ 56); số bài có tín hiệu OSINT: **159**.

## 1. Kiểm tra đầu vào

- Dòng canary đã loại (chế độ old): **10,828** tệp; còn sót: **0**.
- Độ dài văn bản sau làm sạch: min **0**, trung vị **1,879**, max **703,205** ký tự.

## 2. Kết quả tổng hợp

| Chỉ tiêu | Số bài | Tỷ lệ |
|---|---:|---:|
| Có ≥1 KU v3 | 7,492 | 52.09% |
| Không KU | 6,891 | 47.91% |
| Có tín hiệu OSINT | 159 | 1.11% |

### 2.1. Theo năm

| Năm | Số bài | Có ≥1 KU | Tỷ lệ | Không KU | OSINT |
|---|---:|---:|---:|---:|---:|
| 2012 | 98 | 19 | 19.39% | 79 | 0 |
| 2013 | 142 | 28 | 19.72% | 114 | 0 |
| 2014 | 118 | 43 | 36.44% | 75 | 2 |
| 2015 | 418 | 224 | 53.59% | 194 | 0 |
| 2016 | 1,838 | 867 | 47.17% | 971 | 20 |
| 2017 | 2,140 | 1,044 | 48.79% | 1,096 | 16 |
| 2018 | 3,306 | 1,886 | 57.05% | 1,420 | 26 |
| 2019 | 3,051 | 1,684 | 55.20% | 1,367 | 18 |
| 2020 | 3,272 | 1,697 | 51.86% | 1,575 | 77 |

### 2.2. Theo thể thức

| Thể thức | Số bài | Có ≥1 KU | Tỷ lệ | Không KU | OSINT |
|---|---:|---:|---:|---:|---:|
| Attack-Defense | 82 | 55 | 67.07% | 27 | 1 |
| Jeopardy | 14,301 | 7,437 | 52.00% | 6,864 | 158 |

### 2.3. Số bài gán từng KA (đa nhãn)

| KA | Số bài | Tỷ lệ trên tổng |
|---|---:|---:|
| Data Security | 4,962 | 34.50% |
| Software Security | 2,201 | 15.30% |
| Component Security | 2,131 | 14.82% |
| Connection Security | 963 | 6.70% |
| System Security | 771 | 5.36% |
| Human Security | 285 | 1.98% |
| Organizational Security | 402 | 2.79% |
| Societal Security | 3 | 0.02% |

### 2.4. 20 KU có nhiều bài nhất (đa nhãn)

| KU | Số bài |
|---|---:|
| Cryptography | 3,855 |
| Component Reverse Engineering | 2,130 |
| Implementation | 1,812 |
| Digital Forensics | 1,577 |
| Cryptanalysis | 904 |
| Network Services | 645 |
| Data Integrity and Authentication | 574 |
| System Control | 568 |
| Systems Administration | 386 |
| Network Defense | 339 |
| Analysis and Testing | 230 |
| Deployment and Maintenance | 229 |
| Social Engineering | 172 |
| Common Systems Architecture | 148 |
| Identity Management | 106 |
| Network Implementations | 88 |
| System Access | 84 |
| Secure Communication Protocols | 55 |
| Distributed Systems Architecture | 51 |
| Fundamental Principles | 14 |

## 3. Thay đổi v3 so với v1 (v1 đã được lưu trữ ngoài repo)

- OSINT → Human Security / Social Engineering; không còn là lớp `CTF_skill` riêng trong script này.
- Matching từ điển có biến thể số nhiều/động từ (ví dụ `network service` khớp `network services`).
- Thêm luật ngữ cảnh cho Connection, Organizational, Human, Societal Security.
- **Connection, Organizational và Societal Security chỉ được gán qua luật ngữ cảnh** (không gán từ từ khóa đơn lẻ/đoạn mô tả); các từ khóa tương ứng bị bỏ qua ở bước khớp từ điển.
- Bỏ `static_binary_inspection` cũ; chỉ dùng `strings` khi gần artifact nhị phân và giữ các công cụ/hành động RE rõ ràng; bỏ `grep` khỏi rule CRE.
- Không áp dụng 17 nhãn `group_reviewed` của tập 2021–2026; tất cả dòng là tự động.

**Giới hạn:** v3 vẫn là bộ quy tắc thăm dò chưa kiểm định chính thức; kết quả phụ thuộc từ điển/quy tắc nhóm tự xây và chỉ nên dùng như gợi ý có ghi rõ giới hạn.

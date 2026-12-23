# Phân loại v11 trên tập new (7,744 bài)

**Kết quả thăm dò, chưa kiểm định chính thức; không dùng để kết luận xu hướng.**

- Phiên bản: `team_rules_v11_2026-12-22`
- Từ điển nền: `keywords_team_pilot_v0.json` (SHA-256 `58ce26dd8854721db915aa6a172dea5ffa9938b4ab2a50a54b9962df8b8ebe43`) + `V4_EXTRA_TERMS`
- Đầu vào: `/home/seno/NT140/NT140-Cybersecurity-Knowledge-and-Skills-Taught-in-Capture-the-Flag-Challenges/dataset_new/analysis_ready/writeups`; số bài đã xử lý: **7,744**
- OSINT được gộp vào **Human Security / Social Engineering** (không tạo KU thứ 56); số bài có tín hiệu OSINT: **444**.

## 1. Kiểm tra đầu vào

- Dòng canary đã loại (chế độ old): **0** tệp; còn sót: **0**.
- Độ dài văn bản sau làm sạch: min **200**, trung vị **2,021**, max **527,150** ký tự.

## 2. Kết quả tổng hợp

| Chỉ tiêu | Số bài | Tỷ lệ |
|---|---:|---:|
| Có ≥1 KU v11 | 5,464 | 70.56% |
| Không KU | 2,280 | 29.44% |
| Có tín hiệu OSINT | 444 | 5.73% |

### 2.1. Theo năm

| Năm | Số bài | Có ≥1 KU | Tỷ lệ | Không KU | OSINT |
|---|---:|---:|---:|---:|---:|
| 2021 | 3,450 | 2,407 | 69.77% | 1,043 | 217 |
| 2022 | 1,450 | 1,027 | 70.83% | 423 | 71 |
| 2023 | 1,413 | 1,015 | 71.83% | 398 | 63 |
| 2024 | 794 | 552 | 69.52% | 242 | 67 |
| 2025 | 419 | 299 | 71.36% | 120 | 16 |
| 2026 | 218 | 164 | 75.23% | 54 | 10 |

### 2.2. Theo thể thức

| Thể thức | Số bài | Có ≥1 KU | Tỷ lệ | Không KU | OSINT |
|---|---:|---:|---:|---:|---:|
| Attack-Defense | 34 | 30 | 88.24% | 4 | 4 |
| Jeopardy | 7,710 | 5,434 | 70.48% | 2,276 | 440 |

### 2.3. Số bài gán từng KA (đa nhãn)

| KA | Số bài | Tỷ lệ trên tổng |
|---|---:|---:|
| Data Security | 2,748 | 35.49% |
| Software Security | 2,307 | 29.79% |
| Component Security | 1,143 | 14.76% |
| Connection Security | 124 | 1.60% |
| System Security | 799 | 10.32% |
| Human Security | 490 | 6.33% |
| Organizational Security | 47 | 0.61% |
| Societal Security | 1 | 0.01% |

### 2.4. 20 KU có nhiều bài nhất (đa nhãn)

| KU | Số bài |
|---|---:|
| Implementation | 2,302 |
| Cryptography | 1,596 |
| Component Reverse Engineering | 1,140 |
| Digital Forensics | 1,087 |
| Cryptanalysis | 684 |
| System Control | 510 |
| Social Engineering | 457 |
| System Access | 269 |
| Data Integrity and Authentication | 209 |
| Access Control | 94 |
| Network Implementations | 57 |
| Common Systems Architecture | 52 |
| Systems Administration | 37 |
| Identity Management | 31 |
| Distributed Systems Architecture | 23 |
| Deployment and Maintenance | 21 |
| Network Defense | 18 |
| Secure Communication Protocols | 16 |
| Network Services | 13 |
| Network Architecture | 11 |

## 3. Thay đổi so với v10

- Thêm 6 luật ngữ cảnh (tổng 122): mobile AES cryptanalysis, WPA/802.11 decrypt, Wiener plural, RE shorthand, buffer/checksec reverse engineering, SSH public keys access.
- Bỏ CRE khi chỉ có tín hiệu `re_strings_binary_context` trên văn bản tóm tắt dưới 900 ký tự.
- Chỉ phát triển từ G2, G3 và tập chẩn đoán cũ; không dùng lỗi/chi tiết của 100 ID mới.
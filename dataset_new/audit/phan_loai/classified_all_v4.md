# Phân loại v4 hiện hành trên tập new (7,744 bài)

**Kết quả thăm dò CHƯA KIỂM ĐỊNH CHÍNH THỨC — v4 là phiên bản phân loại hiện hành (thay bản cũ đã lưu trữ ngoài repo), không phải ground truth và không dùng để kết luận xu hướng.**

- Phiên bản: `team_rules_v4_2026-12-21`
- Từ điển nền: `keywords_team_pilot_v0.json` (SHA-256 `58ce26dd8854721db915aa6a172dea5ffa9938b4ab2a50a54b9962df8b8ebe43`) + `V4_EXTRA_TERMS`
- Đầu vào: `/home/seno/NT140/NT140-Cybersecurity-Knowledge-and-Skills-Taught-in-Capture-the-Flag-Challenges/dataset_new/analysis_ready/writeups`; số bài đã xử lý: **7,744**
- OSINT được gộp vào **Human Security / Social Engineering** (không tạo KU thứ 56); số bài có tín hiệu OSINT: **417**.

## 1. Kiểm tra đầu vào

- Dòng canary đã loại (chế độ old): **0** tệp; còn sót: **0**.
- Độ dài văn bản sau làm sạch: min **200**, trung vị **2,021**, max **527,150** ký tự.

## 2. Kết quả tổng hợp

| Chỉ tiêu | Số bài | Tỷ lệ |
|---|---:|---:|
| Có ≥1 KU v4 | 5,248 | 67.77% |
| Không KU | 2,496 | 32.23% |
| Có tín hiệu OSINT | 417 | 5.38% |

### 2.1. Theo năm

| Năm | Số bài | Có ≥1 KU | Tỷ lệ | Không KU | OSINT |
|---|---:|---:|---:|---:|---:|
| 2021 | 3,450 | 2,323 | 67.33% | 1,127 | 209 |
| 2022 | 1,450 | 991 | 68.34% | 459 | 66 |
| 2023 | 1,413 | 961 | 68.01% | 452 | 57 |
| 2024 | 794 | 522 | 65.74% | 272 | 60 |
| 2025 | 419 | 287 | 68.50% | 132 | 15 |
| 2026 | 218 | 164 | 75.23% | 54 | 10 |

### 2.2. Theo thể thức

| Thể thức | Số bài | Có ≥1 KU | Tỷ lệ | Không KU | OSINT |
|---|---:|---:|---:|---:|---:|
| Attack-Defense | 34 | 25 | 73.53% | 9 | 1 |
| Jeopardy | 7,710 | 5,223 | 67.74% | 2,487 | 416 |

### 2.3. Số bài gán từng KA (đa nhãn)

| KA | Số bài | Tỷ lệ trên tổng |
|---|---:|---:|
| Data Security | 2,551 | 32.94% |
| Software Security | 2,104 | 27.17% |
| Component Security | 1,218 | 15.73% |
| Connection Security | 142 | 1.83% |
| System Security | 726 | 9.38% |
| Human Security | 463 | 5.98% |
| Organizational Security | 49 | 0.63% |
| Societal Security | 1 | 0.01% |

### 2.4. 20 KU có nhiều bài nhất (đa nhãn)

| KU | Số bài |
|---|---:|
| Implementation | 2,101 |
| Cryptography | 1,648 |
| Component Reverse Engineering | 1,215 |
| Digital Forensics | 935 |
| Cryptanalysis | 553 |
| System Control | 434 |
| Social Engineering | 430 |
| System Access | 264 |
| Data Integrity and Authentication | 103 |
| Network Implementations | 62 |
| Common Systems Architecture | 53 |
| Access Control | 51 |
| Systems Administration | 39 |
| Network Defense | 38 |
| Identity Management | 31 |
| Distributed Systems Architecture | 23 |
| Network Services | 13 |
| Secure Communication Protocols | 9 |
| Information Storage Security | 8 |
| Physical Interfaces and Connectors | 7 |

## 3. Khác biệt chính của v4 so với bản v0 (từ điển 254 từ)

- Giữ nguyên schema 8 KA/55 KU và quy ước OSINT → Human Security / Social Engineering.
- Thêm luật ngữ cảnh có kiểm soát cho Implementation, Component Reverse Engineering (bảng cấu trúc binary/gadget), System Access, Cryptanalysis, Digital Forensics, Information Storage Security, System Thinking, System Control (exploit chain/stack pivot), Access Control, Data Integrity and Authentication.
- Siết các luật gây dương tính giả (OSINT theo ngữ cảnh, Cryptography vs Cryptanalysis, traffic/service/cloud/admin contexts, PII, hash/JWT, download artifacts).
- Cửa sổ ngữ cảnh và bộ lọc loại trừ một số từ khóa thô quá nhiễu (`cipher`, `cryptography`, `disassembler`, v.v.) để thay bằng luật có ngữ cảnh.
- Tập 100 case G2 (assisted review) được dùng như tập phát triển để chẩn đoán lỗi; mọi so sánh trên 100 case G2 là in-sample, không phải kết quả chính thức. Trên tập mù mới 100 case, đối chiếu với nhãn AI tham chiếu cho 36/100 khớp đúng tập KU (nhãn AI chưa được người rà chốt; không phải kết quả chính thức).

**Giới hạn:** v4 là bản phân loại dựa trên quy tắc, chưa kiểm định chính thức; không dùng để suy rộng cho toàn corpus hay kết luận xu hướng.
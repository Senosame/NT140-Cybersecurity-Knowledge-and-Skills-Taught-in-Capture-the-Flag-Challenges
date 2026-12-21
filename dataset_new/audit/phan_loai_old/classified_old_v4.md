# Phân loại v4 hiện hành trên tập old (14,383 bài)

**Kết quả thăm dò CHƯA KIỂM ĐỊNH CHÍNH THỨC — v4 là phiên bản phân loại hiện hành (thay bản cũ đã lưu trữ ngoài repo), không phải ground truth và không dùng để kết luận xu hướng.**

- Phiên bản: `team_rules_v4_2026-12-21`
- Từ điển nền: `keywords_team_pilot_v0.json` (SHA-256 `58ce26dd8854721db915aa6a172dea5ffa9938b4ab2a50a54b9962df8b8ebe43`) + `V4_EXTRA_TERMS`
- Đầu vào: `/home/seno/Downloads/old_corpus_2012_2020/writeups`; số bài đã xử lý: **14,383**
- OSINT được gộp vào **Human Security / Social Engineering** (không tạo KU thứ 56); số bài có tín hiệu OSINT: **570**.

## 1. Kiểm tra đầu vào

- Dòng canary đã loại (chế độ old): **10,828** tệp; còn sót: **0**.
- Độ dài văn bản sau làm sạch: min **0**, trung vị **1,879**, max **703,205** ký tự.

## 2. Kết quả tổng hợp

| Chỉ tiêu | Số bài | Tỷ lệ |
|---|---:|---:|
| Có ≥1 KU v4 | 8,455 | 58.78% |
| Không KU | 5,928 | 41.22% |
| Có tín hiệu OSINT | 570 | 3.96% |

### 2.1. Theo năm

| Năm | Số bài | Có ≥1 KU | Tỷ lệ | Không KU | OSINT |
|---|---:|---:|---:|---:|---:|
| 2012 | 98 | 28 | 28.57% | 70 | 0 |
| 2013 | 142 | 35 | 24.65% | 107 | 1 |
| 2014 | 118 | 48 | 40.68% | 70 | 4 |
| 2015 | 418 | 261 | 62.44% | 157 | 13 |
| 2016 | 1,838 | 945 | 51.41% | 893 | 54 |
| 2017 | 2,140 | 1,156 | 54.02% | 984 | 72 |
| 2018 | 3,306 | 2,128 | 64.37% | 1,178 | 129 |
| 2019 | 3,051 | 1,909 | 62.57% | 1,142 | 112 |
| 2020 | 3,272 | 1,945 | 59.44% | 1,327 | 185 |

### 2.2. Theo thể thức

| Thể thức | Số bài | Có ≥1 KU | Tỷ lệ | Không KU | OSINT |
|---|---:|---:|---:|---:|---:|
| Attack-Defense | 82 | 56 | 68.29% | 26 | 2 |
| Jeopardy | 14,301 | 8,399 | 58.73% | 5,902 | 568 |

### 2.3. Số bài gán từng KA (đa nhãn)

| KA | Số bài | Tỷ lệ trên tổng |
|---|---:|---:|
| Data Security | 4,621 | 32.13% |
| Software Security | 3,819 | 26.55% |
| Component Security | 2,541 | 17.67% |
| Connection Security | 277 | 1.93% |
| System Security | 1,518 | 10.55% |
| Human Security | 609 | 4.23% |
| Organizational Security | 115 | 0.80% |
| Societal Security | 3 | 0.02% |

### 2.4. 20 KU có nhiều bài nhất (đa nhãn)

| KU | Số bài |
|---|---:|
| Implementation | 3,804 |
| Cryptography | 3,212 |
| Component Reverse Engineering | 2,540 |
| Digital Forensics | 2,009 |
| Cryptanalysis | 1,242 |
| System Control | 1,030 |
| Social Engineering | 576 |
| System Access | 480 |
| Data Integrity and Authentication | 153 |
| Common Systems Architecture | 148 |
| Network Implementations | 113 |
| Access Control | 112 |
| Systems Administration | 98 |
| Network Defense | 85 |
| Secure Communication Protocols | 55 |
| Identity Management | 46 |
| Distributed Systems Architecture | 43 |
| Network Services | 35 |
| Information Storage Security | 15 |
| Fundamental Principles | 14 |

## 3. Khác biệt chính của v4 so với bản v0 (từ điển 254 từ)

- Giữ nguyên schema 8 KA/55 KU và quy ước OSINT → Human Security / Social Engineering.
- Thêm luật ngữ cảnh có kiểm soát cho Implementation, Component Reverse Engineering (bảng cấu trúc binary/gadget), System Access, Cryptanalysis, Digital Forensics, Information Storage Security, System Thinking, System Control (exploit chain/stack pivot), Access Control, Data Integrity and Authentication.
- Siết các luật gây dương tính giả (OSINT theo ngữ cảnh, Cryptography vs Cryptanalysis, traffic/service/cloud/admin contexts, PII, hash/JWT, download artifacts).
- Cửa sổ ngữ cảnh và bộ lọc loại trừ một số từ khóa thô quá nhiễu (`cipher`, `cryptography`, `disassembler`, v.v.) để thay bằng luật có ngữ cảnh.
- Tập 100 case G2 (assisted review) được dùng như tập phát triển để chẩn đoán lỗi; mọi so sánh trên 100 case G2 là in-sample, không phải kết quả chính thức. Trên tập mù mới 100 case, đối chiếu với nhãn AI tham chiếu cho 36/100 khớp đúng tập KU (nhãn AI chưa được người rà chốt; không phải kết quả chính thức).

**Giới hạn:** v4 là bản phân loại dựa trên quy tắc, chưa kiểm định chính thức; không dùng để suy rộng cho toàn corpus hay kết luận xu hướng.
# Phân loại v5 trên tập new (7,744 bài)

**Kết quả thăm dò, chưa kiểm định chính thức; không dùng để kết luận xu hướng.**

- Phiên bản: `team_rules_v5_2026-12-21`
- Từ điển nền: `keywords_team_pilot_v0.json` (SHA-256 `58ce26dd8854721db915aa6a172dea5ffa9938b4ab2a50a54b9962df8b8ebe43`) + `V4_EXTRA_TERMS`
- Đầu vào: `/home/seno/NT140/NT140-Cybersecurity-Knowledge-and-Skills-Taught-in-Capture-the-Flag-Challenges/dataset_new/analysis_ready/writeups`; số bài đã xử lý: **7,744**
- OSINT được gộp vào **Human Security / Social Engineering** (không tạo KU thứ 56); số bài có tín hiệu OSINT: **420**.

## 1. Kiểm tra đầu vào

- Dòng canary đã loại (chế độ old): **0** tệp; còn sót: **0**.
- Độ dài văn bản sau làm sạch: min **200**, trung vị **2,021**, max **527,150** ký tự.

## 2. Kết quả tổng hợp

| Chỉ tiêu | Số bài | Tỷ lệ |
|---|---:|---:|
| Có ≥1 KU v5 | 5,239 | 67.65% |
| Không KU | 2,505 | 32.35% |
| Có tín hiệu OSINT | 420 | 5.42% |

### 2.1. Theo năm

| Năm | Số bài | Có ≥1 KU | Tỷ lệ | Không KU | OSINT |
|---|---:|---:|---:|---:|---:|
| 2021 | 3,450 | 2,316 | 67.13% | 1,134 | 210 |
| 2022 | 1,450 | 990 | 68.28% | 460 | 66 |
| 2023 | 1,413 | 963 | 68.15% | 450 | 57 |
| 2024 | 794 | 522 | 65.74% | 272 | 61 |
| 2025 | 419 | 284 | 67.78% | 135 | 16 |
| 2026 | 218 | 164 | 75.23% | 54 | 10 |

### 2.2. Theo thể thức

| Thể thức | Số bài | Có ≥1 KU | Tỷ lệ | Không KU | OSINT |
|---|---:|---:|---:|---:|---:|
| Attack-Defense | 34 | 27 | 79.41% | 7 | 4 |
| Jeopardy | 7,710 | 5,212 | 67.60% | 2,498 | 416 |

### 2.3. Số bài gán từng KA (đa nhãn)

| KA | Số bài | Tỷ lệ trên tổng |
|---|---:|---:|
| Data Security | 2,551 | 32.94% |
| Software Security | 2,114 | 27.30% |
| Component Security | 1,218 | 15.73% |
| Connection Security | 111 | 1.43% |
| System Security | 726 | 9.38% |
| Human Security | 466 | 6.02% |
| Organizational Security | 11 | 0.14% |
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
| Social Engineering | 433 |
| System Access | 264 |
| Data Integrity and Authentication | 103 |
| Network Implementations | 62 |
| Common Systems Architecture | 53 |
| Access Control | 51 |
| Identity Management | 31 |
| Distributed Systems Architecture | 23 |
| Deployment and Maintenance | 21 |
| Network Services | 13 |
| Secure Communication Protocols | 9 |
| Information Storage Security | 8 |
| Physical Interfaces and Connectors | 7 |
| Security Operations | 7 |

## 3. Thay đổi so với v4

- Nhận diện sửa lỗi bảo mật, bản vá và cấu hình triển khai thiếu an toàn.
- Yêu cầu ngữ cảnh phòng thủ mạng hoặc quản trị hạ tầng cho hai KU tương ứng.
- Xét tra cứu `teams.json` trước khi lọc URL, giữ OSINT trong Social Engineering.
- G2 và G3 đã tham gia phát triển quy tắc. Đối chiếu là in-sample; nhãn AI của G3 chưa qua người rà chốt.
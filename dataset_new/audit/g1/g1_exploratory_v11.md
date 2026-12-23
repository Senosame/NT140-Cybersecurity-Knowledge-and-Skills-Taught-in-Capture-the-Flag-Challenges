# G1 — Quét phân bố 2021–2026 bằng v11 (thăm dò)

**Ngày quét:** 22/12/2026. **Phiên bản:** v11 (`team_rules_v11_2026-12-22`, 122 luật ngữ cảnh).
**Phạm vi:** 7.744 tệp dẫn xuất ưu tiên. Đây là quét mô tả sau khi v11 đã khóa; không sửa v11, không thay thế kết quả đối chiếu 100 ID cuối.
**Trạng thái:** nhãn tự động thăm dò, chưa kiểm định; không kết luận xu hướng và không so trực tiếp với bài báo 2012–2020.

## Tổng hợp theo năm

| Năm | Tổng bài ưu tiên | Có ≥1 KU v11 | Tỷ lệ | Không KU | OSINT |
|---|---:|---:|---:|---:|---:|
| 2021 | 3,450 | 2,407 | 69.77% | 1,043 | 217 |
| 2022 | 1,450 | 1,027 | 70.83% | 423 | 71 |
| 2023 | 1,413 | 1,015 | 71.83% | 398 | 63 |
| 2024 | 794 | 552 | 69.52% | 242 | 67 |
| 2025 | 419 | 299 | 71.36% | 120 | 16 |
| 2026* | 218 | 164 | 75.23% | 54 | 10 |

Toàn tập: **5,464/7,744 bài (70.56%)** có ≥1 KU v11; **444 bài** có tín hiệu OSINT.

\* 2026 chưa trọn kỳ.

## Theo thể thức

| Thể thức | Số bài | Có ≥1 KU | Tỷ lệ |
|---|---:|---:|---:|
| Jeopardy | 7,710 | 5,434 | 70.48% |
| Attack-Defense | 34 | 30 | 88.24% |

## 8 KA (đa nhãn)

| KA | Số bài có nhãn | Tỷ lệ trên 7.744 |
|---|---:|---:|
| Data Security | 2,748 | 35.49% |
| Software Security | 2,307 | 29.79% |
| Component Security | 1,143 | 14.76% |
| Connection Security | 124 | 1.60% |
| System Security | 799 | 10.32% |
| Human Security | 490 | 6.33% |
| Organizational Security | 47 | 0.61% |
| Societal Security | 1 | 0.01% |

## Một số KU nhiều bài nhất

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

## Nhãn chọn theo năm (% bài ưu tiên trong năm)

| Nhãn | 2021 | 2022 | 2023 | 2024 | 2025 | 2026* |
|---|---:|---:|---:|---:|---:|---:|
| KA · Data Security | 35.33% | 33.72% | 35.67% | 35.89% | 39.14% | 39.91% |
| KA · Software Security | 27.91% | 32.14% | 31.28% | 27.46% | 33.89% | 34.86% |
| KA · Component Security | 15.68% | 15.72% | 15.50% | 11.84% | 10.74% | 7.34% |
| KA · System Security | 10.41% | 10.62% | 11.68% | 7.68% | 10.50% | 7.34% |
| KA · Human Security | 6.75% | 5.38% | 5.10% | 8.94% | 5.97% | 5.05% |
| KU · Cryptography | 21.45% | 17.79% | 19.18% | 22.42% | 22.91% | 24.31% |
| KU · Implementation | 27.91% | 32.00% | 31.14% | 27.33% | 33.89% | 34.86% |
| KU · Digital Forensics | 13.59% | 14.41% | 15.00% | 14.74% | 11.70% | 14.22% |
| KU · Cryptanalysis | 9.01% | 8.21% | 7.15% | 8.31% | 14.56% | 11.93% |
| KU · Component Reverse Engineering | 15.59% | 15.72% | 15.50% | 11.84% | 10.74% | 7.34% |
| KU · Social Engineering | 6.46% | 5.03% | 4.74% | 8.56% | 3.82% | 4.59% |

## Giới hạn

- Đây là **tỷ lệ bài ưu tiên được v11 gợi ý nhãn**, không phải độ đúng; v11 chưa được kiểm định chính thức.
- Mẫu số theo năm khác nhau; độ phủ văn bản và chất lượng bài khác nhau; 2026 chưa trọn kỳ.
- Các dao động theo năm chỉ mô tả đầu ra v11 trên corpus ưu tiên; **không kết luận xu hướng** và không so trực tiếp với mốc bài báo 2012–2020.
- Kết quả v11 trên 100 ID cuối (34/100 khớp trọn tập KU) vẫn là đối chiếu thăm dò với nhãn AI chưa qua người rà chốt; quét toàn corpus này không thay thế kết quả đó.
- Nguồn: `classified_all_v11.csv`, `v11_percentages.csv`, `g1_yearly_overview_v11.csv`, `g1_yearly_labels_v11.csv`.

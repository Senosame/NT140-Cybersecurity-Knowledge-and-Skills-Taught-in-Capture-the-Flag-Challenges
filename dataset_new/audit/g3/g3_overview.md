# G3 — Audit bộ phân loại v4 trên 34 write-up Attack–Defense

**21/12/2026 · 34/34 bài · 14 sự kiện.** AI đọc toàn bộ văn bản theo rubric 8 KA/55 KU (`ai_full_review_not_human_verified`). Nhãn AI chưa qua người rà chốt; chỉ dùng để chẩn đoán sai khác, không đo độ chính xác chính thức.

| Chỉ số trên 34 bài | v4 tự động | AI full review |
|---|---:|---:|
| Bài có ≥1 KU | 25/34 (73,53%) | 30/34 (88,2%) |
| Tổng lượt KU | 51 | 90 |
| KU trung bình trên bài có nhãn | 2,04 | 3,00 |
| Bài có `Deployment and Maintenance` | 0 | 15 |
| Bài có `Implementation` | 10 | 22 |

Trên cùng 34 bài, v4 và AI khớp toàn bộ tập KU ở **7/34** bài (4 bài cùng trống), tập KA ở **11/34** bài. Theo từng cặp (ID, KU), có **35** nhãn chung, **16** chỉ v4 và **55** chỉ AI.

Chỉ AI: `Deployment and Maintenance` 15, `Implementation` 12, `Cryptanalysis` 7. Chỉ v4: `Cryptography` 5, `Network Defense` 4.

`Deployment and Maintenance` có ở 15 bài theo AI, gồm cả lỗi cấu hình. `has_defense_or_patch` ghi nhận 12 có, 3 một phần, 19 không. Hai nhóm 15 bài chỉ trùng 14: `39632` có KU nhưng không có hành động phòng thủ; `29106` có dấu hiệu phòng thủ một phần nhưng không mang KU này.

**V5 sau audit:** nhận diện bản vá, sửa lỗi và cấu hình triển khai; siết `Network Defense` và `Systems Administration`; xét tra cứu công khai `teams.json` trước khi lọc URL. Trên 34 bài G3, số cặp (ID, KU) chung với AI từ 35 lên 52, chỉ luật từ 16 xuống 11, chỉ AI từ 55 xuống 38. Khớp tập KA từ 11/34 lên 17/34; khớp trọn tập KU vẫn 7/34 (4 cùng trống). V5 được xây dựng sau khi xem G3 nên đây là đối chiếu in-sample với nhãn AI chưa qua người rà chốt. [Đối chiếu v4/v5](../phan_loai/v5_comparison.md).

Xem [phân tích từng KU và ví dụ](g3_full_review_summary.md), [nhãn theo ID](g3_full_review_34.csv), [bảng v4 gốc](g3_attack_defense_table.csv) và [ghi chú](g3_qualitative_notes.csv).

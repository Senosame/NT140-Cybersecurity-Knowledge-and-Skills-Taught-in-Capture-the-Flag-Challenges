# G2 — Tập phát triển 100 case assisted review (kết quả v11, in-sample)

**Trạng thái:** nhãn G2 do LLM gợi ý theo rubric + **người rà chốt** (`assisted_review_2026-12-20`). G2 đã được dùng điều chỉnh luật v4–v11, vì vậy mọi kết quả dưới đây là **in-sample**, không phải kiểm định chính thức.

## 1. Thiết kế mẫu

- 100 ID mới, seed `14020261221`, từ **7.370 ID đủ điều kiện** trong corpus 7.744 (loại 374 ID đã dùng trước đó).
- Phân bổ năm 2021–2026: **45/19/18/10/5/3**; cả 100 là Jeopardy.
- Chất lượng văn bản: **83 `full_enough`**, 8 `summary_or_link`, 7 `unclear`, 2 `unreadable_or_blocked`.
- Có 88/100 bài mang ≥1 KU; 12/100 bài để trống KU (và v11 cũng dự đoán rỗng đúng 12 bài).

## 2. Kết quả bản chốt v11

| Tập | n | Khớp trọn KU | Khớp trọn KA | TP / FP / FN | Micro P / R / F1 |
|---|---:|---:|---:|---:|---:|
| **Tất cả 100 bài** | 100 | **97/100 (97,0%)** | **98/100 (98,0%)** | **137 / 3 / 0** | **0,9786 / 1,0000 / 0,9892** |
| **83 bài `full_enough`** | 83 | **80/83 (96,4%)** | **81/83 (97,6%)** | **129 / 3 / 0** | **0,9773 / 1,0000 / 0,9885** |

- Trên 88 bài có ≥1 nhãn KU: **85/88** khớp trọn.
- Tiến bộ in-sample: v4 96/100 → v7/v11 **97/100**.

## 3. Ba sai khác còn lại

| ID | Chất lượng | Sai khác của v11 | Ghi chú |
|---|---|---|---|
| `26520` | `full_enough` | FP `Access Control` | Nội dung trùng `26517` nhưng phiếu G2 chỉ gán Access Control cho `26517` → xung đột nhãn, không thể tách hai văn bản giống nhau bằng luật |
| `27052` | `full_enough` | FP `System Access` | Luật bắt thêm System Access từ ngữ cảnh “login bypass” |
| `36883` | `full_enough` | FP `Cryptography` | Bài có RSA/`decrypt`; ranh giới Cryptography–Cryptanalysis chưa tách được bằng luật hiện tại |

## 4. Giới hạn

- Kết quả **in-sample**; không dùng để tuyên bố độ chính xác tổng quát hay suy rộng cho 7.744 bài.
- G2 còn xung đột nhãn `26517`/`26520` cần người rà lại phiếu.
- Không suy rộng hay kết luận xu hướng 2012–2020 so với 2021–2026.

**Nguồn:** `dataset_new/audit/kiem_dinh/g2_assisted_100_locked.csv`, `g2_assisted_100_comparison.csv`, `classify_all_v11.py`.

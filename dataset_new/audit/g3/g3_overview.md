# G3 — Audit bộ phân loại trên 34 write-up Attack–Defense (bản cập nhật v11)

**Phạm vi:** 34/34 bài Attack–Defense thuộc 14 sự kiện trong corpus 7.744 tệp ưu tiên.  
**Nhãn tham chiếu:** AI full review theo rubric 8 KA/55 KU, **chưa qua người rà chốt** (`ai_full_review_not_human_verified`).  
**Trạng thái:** v11 khớp trọn tập KU **30/34** (26/30 bài có nhãn KU), tập KA **33/34**; TP/FP/FN **89/3/1**; micro P/R/F1 **0,9674 / 0,9889 / 0,9780**. Đây là đối chiếu **in-sample** vì G3 đã dùng phát triển v5–v11.

## Bảng tổng hợp

| Chỉ số trên 34 bài | v4 (mốc ban đầu) | AI full review | **v11 (bản chốt)** |
|---|---:|---:|---:|
| Bài có ≥1 KU | 25/34 | 30/34 | **30/34** |
| Tổng lượt KU | 51 | 90 | **92** |
| Bài có `Deployment and Maintenance` | 0 | 15 | **15** |
| Bài có `Implementation` | 10 | 22 | **22** |
| Khớp trọn tập KU | 7/34 | — | **30/34** |
| Khớp trọn tập KA | 11/34 | — | **33/34** |
| TP / FP / FN (cặp ID–KU) | 35 / 16 / 55 | — | **89 / 3 / 1** |

- 4 bất đồng còn lại của v11:
  - `28789`: v11 gán thừa `Social Engineering`.
  - `38238`: v11 bỏ sót `Access Control`.
  - `40107`, `38625`: v11 gán thừa `Cryptography`.
- Tiến bộ in-sample: v4 7/34 → v5 7/34 → v6 8/34 → v7/v11 **30/34** khớp trọn tập KU.
- Chất lượng văn bản G3: 26 `full_enough`, 7 `summary_or_link`, 1 `script_only`.

## Giới hạn

- G3 được dùng để phát triển luật v5–v11 → **in-sample**, không phải kiểm định chính thức.
- Nhãn AI chưa qua người rà chốt; n=34, không kiểm định thống kê; không suy rộng cho 7.744 bài.
- Lỗi còn lại chủ yếu ở ranh giới KU (`Cryptography`/`Cryptanalysis`, OSINT/`Social Engineering`, `Access Control`) và giới hạn của bộ luật thủ công.

**Nguồn:** `dataset_new/audit/g3/g3_full_review_34.csv`, `g3_full_review_summary.md`, `g3_qualitative_notes.csv`, `dataset_new/classify_all_v11.py`.

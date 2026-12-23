# G3 — Báo cáo chi tiết audit trên 34 write-up Attack–Defense (bản v11)

**Ngày cập nhật:** 23/12/2026. **Phạm vi:** 34/34 bài Attack–Defense thuộc 14 sự kiện.  
**Phiên bản chốt:** v11 (`team_rules_v11_2026-12-22`, 122 luật ngữ cảnh).  
**Trạng thái nhãn tham chiếu:** AI full review theo rubric 8 KA/55 KU, **chưa qua người rà chốt** (`ai_full_review_not_human_verified`).  
**Trạng thái đánh giá:** in-sample — G3 đã được dùng phát triển v5–v11.

## 1. Thiết kế và phạm vi

- Nhóm lấy toàn bộ 34 bài Attack–Defense trong corpus 7.744 tệp ưu tiên; AI đọc toàn văn theo rubric 8 KA/55 KU và ghi nhãn từng bài.
- Chất lượng văn bản: **26 `full_enough`**, **7 `summary_or_link`**, **1 `script_only`**.
- Nhãn gồm 30/34 bài có ≥1 KU; 4 bài để trống KU.

## 2. Kết quả tổng hợp

| Chỉ số trên 34 bài | v4 (mốc ban đầu) | v7 | AI full review | **v11 (bản chốt)** |
|---|---:|---:|---:|---:|
| Bài có ≥1 KU | 25/34 | 30/34 | 30/34 | **30/34** |
| Tổng lượt KU | 51 | 90 | 90 | **92** |
| Bài có `Deployment and Maintenance` | 0 | 15 | 15 | **15** |
| Bài có `Implementation` | 10 | 22 | 22 | **22** |
| Khớp trọn tập KU | 7/34 | 30/34 | — | **30/34** |
| Khớp trọn tập KA | 11/34 | 33/34 | — | **33/34** |
| TP / FP / FN (cặp ID–KU) | 35 / 16 / 55 | 89 / 3 / 1 | — | **89 / 3 / 1** |
| Micro P / R / F1 | — | 0,9674 / 0,9889 / 0,9780 | — | **0,9674 / 0,9889 / 0,9780** |

- v4 và AI có 71 cặp KU bất đồng (16 chỉ v4, 55 chỉ AI); sau v7/v11 còn **4** cặp bất đồng.
- G3 `full_enough` 26 bài: v11 khớp trọn KU **22/26**.
- Trên 30 bài có ≥1 nhãn KU: v11 khớp trọn **26/30** (86,7%).

## 3. Bốn bất đồng còn lại

| ID | Nhãn AI / nhận xét | Sai khác của v11 |
|---|---|---|
| `28789` | Game logic + bản vá; AI không gán Social Engineering | v11 **thừa `Social Engineering`** (nhận nhầm OSINT/`teams.json`) |
| `38238` | Django web + token dự đoán; AI có `Access Control` | v11 **thiếu `Access Control`** |
| `40107` | Cryptanalysis ma trận/Gröbner/Coppersmith; AI không gán Cryptography | v11 **thừa `Cryptography`** |
| `38625` | Reversing + slide attack DES yếu; AI không gán Cryptography | v11 **thừa `Cryptography`** |

Các bất đồng chủ yếu nằm ở ranh giới `Cryptography`/`Cryptanalysis`, OSINT/`Social Engineering` và `Access Control`; không nên tiếp tục thêm luật hẹp chỉ để khớp 4 ca này.

## 4. Tiến bộ theo phiên bản (in-sample)

| Phiên bản | Tổng luật | Thay đổi chính | Khớp trọn KU |
|---|---:|---|---:|
| v4 | 62 | Mốc ban đầu | 7/34 |
| v5 | 65 | +3 luật: bản vá, sửa lỗi, cấu hình triển khai, tra cứu `teams.json` | 7/34 |
| v6 | 74 | +9 luật: Implementation, Access Control, Data Integrity and Authentication, System Access | 8/34 |
| v7 | 87 | +13 luật và bộ lọc dương tính giả ngữ cảnh | 30/34 |
| v9–v11 | 111 → 116 → 122 | Mở rộng luật từ tập chẩn đoán/G2–G3; v11 là bản chốt | 30/34 |

## 5. Giới hạn

- G3 đã dùng điều chỉnh luật → kết quả **in-sample**, không phải kiểm định chính thức.
- Nhãn AI chưa qua người rà chốt; n=34, không kiểm định thống kê; không suy rộng cho 7.744 bài.
- Bộ phân loại dựa trên luật thủ công 122 luật, chưa hiểu ngữ nghĩa như người đọc.

**Nguồn:** `dataset_new/audit/g3/g3_full_review_34.csv`, `g3_attack_defense_table.csv`, `g3_qualitative_notes.csv`; `dataset_new/classify_all_v11.py`.

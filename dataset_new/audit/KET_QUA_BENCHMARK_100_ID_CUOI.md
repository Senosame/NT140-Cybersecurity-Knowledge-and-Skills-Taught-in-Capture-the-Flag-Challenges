# Kết quả benchmark trên 100 ID cuối đã khóa

**Ngày ghi:** 22/12/2026  
**Phiên bản phân loại:** v11 (`team_rules_v11_2026-12-22`, 122 luật ngữ cảnh)  
**Tập đánh giá:** 100 ID cuối đã khóa — seed `22120261222`; loại 605 ID đã dùng trước đó; còn 7.139 ID đủ điều kiện trong corpus 7.744; phân bổ năm 45/19/18/10/5/3; cả 100 là Jeopardy.  
**Trạng thái tham chiếu:** nhãn AI rà soát toàn bộ, **chưa qua người rà chốt** (`ai_full_review_not_human_verified`).  
**Nguồn:** `dataset_new/audit/v11_eval/`, `dataset_new/audit/CHOT_DU_AN.md`.

> **Lưu ý cách gọi:** đây là kết quả đối chiếu trên tập 100 ID cuối đã khóa; chỉ là đối chiếu thăm dò với nhãn AI chưa qua người rà chốt, không phải độ chính xác chính thức. Không suy rộng cho 7.744 bài và không kết luận xu hướng 2012–2020 so với 2021–2026.

## 1. Kết quả v11 trên 100 ID cuối

| Tập | n | Khớp trọn KU | Khớp trọn KA | TP / FP / FN | Micro P / R / F1 | OSINT đồng thuận |
|---|---:|---:|---:|---:|---:|---:|
| **Tất cả 100 bài** | 100 | **34/100** | **46/100** | **71 / 28 / 69** | **0,7172 / 0,5071 / 0,5941** | **92/100** |
| **Chỉ 82 bài `full_enough`** | 82 | **25/82** | **37/82** | **61 / 25 / 61** | **0,7093 / 0,5000 / 0,5865** | **75/82** |

### Chi tiết bổ sung

- Trong 100 bài: **7 bài nhãn AI rỗng**, v11 dự đoán rỗng đúng **6 bài** (6 cặp rỗng–rỗng).
- Trên **93 bài có ≥1 nhãn KU**:
  - Khớp trọn KU: **28/93 (30,1%)**
  - Khớp trọn KA: **40/93 (43,0%)**
- Theo số nhãn KU tham chiếu:
  - 1 KU: **22/54**
  - 2 KU: **6/31**
  - 3 KU: **0/8**
- Lệch đúng 1 KU: **42/100** (thiếu 33, thừa 9).
- Lệch đúng 1 KA: **38/100** (thiếu 31, thừa 7).
- Lệch đúng 1 KU **hoặc** KA: **45/100**; lệch đúng 1 ở cả KU và KA: **35/100**.
- Nếu chỉ mô tả “lệch ≤1 nhãn”: KU **76/100**, KA **84/100** — đây không phải tỷ lệ đúng.
- **0/100 ID đổi nhãn** giữa v9, v10 và v11.

### Chất lượng văn bản theo phiếu AI

| Chất lượng | Số bài |
|---|---:|
| `full_enough` | 82 |
| `summary_or_link` | 10 |
| `script_only` | 7 |
| `unreadable_or_blocked` | 1 |

### Tham khảo v7 trên cùng 100 ID

- Khớp trọn KU: **32/100**
- Khớp trọn KA: **44/100**
- TP / FP / FN: **67 / 27 / 73**
- Micro F1: **0,5726**
- Trên 82 bài `full_enough`: **24/82 KU**, **36/82 KA**

## 2. Tập chẩn đoán cũ 100 bài (dữ liệu phát triển)

Tập này từng được gọi là tập kín ở giai đoạn v4, sau đó được dùng làm dữ liệu phát triển/chẩn đoán cho v9–v11; nhãn tham chiếu là nhãn AI chưa qua người rà chốt.

| Phiên bản | Khớp trọn KU | Khớp trọn KU trên bài có ≥1 KU | TP / FP / FN | Micro P / R / F1 |
|---|---:|---:|---:|---:|
| v9 | 67/100 | 56/88 | — | — |
| v10 | 71/100 | 60/88 | — | — |
| **v11** | **74/100** | **62/88** | **110 / 30 / 16** | **0,7857 / 0,8730 / 0,8271** |

Tập chẩn đoán cũ có 12 cặp rỗng–rỗng; v11 còn 26 bài sai (25 `full_enough`, 1 `summary_or_link`).

## 3. Khóa và tệp dẫn chứng

- Mã v11: `dataset_new/classify_all_v11.py` — SHA-256 `4ddcf3ec7bd29efd8d6a0505225ef2cc5a8a778072eadf86bd705f513770d463`
- Khóa v11: `dataset_new/audit/v11_eval/v11_lock.txt`
- Dự đoán: `dataset_new/audit/v11_eval/v11_eval_predictions.csv`
- Bảng so sánh: `dataset_new/audit/v11_eval/v11_eval_comparison.csv`
- Tóm tắt: `dataset_new/audit/v11_eval/v11_eval_summary.md`
- Khóa kết quả: `dataset_new/audit/v11_eval/v11_eval_result_lock.txt`
- Mẫu 100 ID: `dataset_new/audit/v9_eval/v9_eval_sample.csv`
- Nhãn AI: `dataset_new/audit/v9_eval/v9_eval_ai_review.csv`
- Phiếu người rà: `dataset_new/audit/v9_eval/v9_eval_human_check.csv` (chưa điền)
- Hồ sơ chốt: `dataset_new/audit/CHOT_DU_AN.md`

**Trạng thái bắt buộc:** nhãn tham chiếu là nhãn AI rà soát toàn bộ, chưa qua người rà chốt (`ai_full_review_not_human_verified`). Các số trên chỉ là đối chiếu thăm dò, không phải độ chính xác chính thức; không suy rộng cho 7.744 bài và không kết luận xu hướng 2012–2020 so với 2021–2026.

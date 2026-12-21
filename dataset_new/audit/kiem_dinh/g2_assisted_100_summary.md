# Tóm tắt G2 — Đối chiếu tập phát triển 100 case mới (assisted review, 20/12/2026)

**Trạng thái:** nhãn cuối do người rà chốt sau khi xem gợi ý LLM; mọi case được gắn `assisted_review_2026-12-20`. Tập 100 case này đã được dùng làm **tập phát triển** để chẩn đoán và điều chỉnh quy tắc v4; vì vậy kết quả dưới đây là **in-sample**, không phải kết quả chính thức và không dùng để tuyên bố độ chính xác ngoài tập. Đánh giá trên một tập mù mới 100 case so với nhãn AI tham chiếu nằm tại [`v4_blind_100/v4_blind_100_ai_vs_v4_summary.md`](v4_blind_100/v4_blind_100_ai_vs_v4_summary.md).

## 1. Thiết kế mẫu

- 100 ID mới rút ngẫu nhiên không lặp, seed `14020261221`, từ **7.370 ID đủ điều kiện** trong corpus 7.744 (loại 374 ID đã dùng trước đó trong corpus).
- Phân bổ năm 2021–2026: **45/19/18/10/5/3**; cả 100 là Jeopardy.
- Nhãn: gợi ý LLM từ văn bản + rubric theo quy ước nhóm (OSINT → Human Security / Social Engineering + `osint_signal=yes`); người rà đã kiểm tra và chốt; ghi dấu `assisted_review_2026-12-20` cho mọi case.
- Khóa phiếu: `g2_assisted_100_locked.csv`, SHA-256 `bca873e874063819c71dbfe175b2e656ef6be8ed26302f96fb0c551a7ae14f0d`.

## 2. Kết quả v4 in-sample trên tập phát triển G2

Đơn vị so sánh: **tập KU cấp bài** (đa nhãn); TP = cả hai cùng gán; FP = v4 gán thêm; FN = nhãn người rà chốt có nhưng v4 bỏ sót. So sánh sau khi chuẩn hóa chữ hoa/thường và khoảng trắng.

| Tập so sánh | n | Khớp đúng tập KU | Khớp đúng tập KA | TP / FP / FN | Micro Precision | Micro Recall | Micro F1 | OSINT signal đồng thuận |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Tất cả 100 case mới** | 100 | **96 (96,0%)** | 97 (97,0%) | **136 / 3 / 1** | **0,978** | **0,993** | **0,986** | 100/100 |
| **Chỉ 83 case `full_enough`** | 83 | **80 (96,4%)** | 81 (97,6%) | **128 / 2 / 1** | **0,985** | **0,992** | **0,988** | 83/83 |

- Người rà chốt có ≥1 KU: **88/100**; v4 gợi ý ≥1 KU: **89/100**. V4 khớp 96/100 trên tập này là do quy tắc đã được điều chỉnh sau khi xem các case (in-sample).
- Chất lượng văn bản (nhãn cuối): **83 `full_enough`**, **8 `summary_or_link`**, **7 `unclear`**, **2 `unreadable_or_blocked`**.
- OSINT: đồng thuận tín hiệu 100/100.

## 3. Bốn sai khác còn lại trên tập phát triển

| Case | ID | Chất lượng | Nhãn người rà chốt | V4 dự đoán | Sai khác | Ghi chú |
|---:|---|---|---|---|---|---|
| 05 | `25752` | `unclear` | (trống) | `Implementation` | FP `Implementation` | Văn bản chỉ là đoạn tóm tắt ngắn có nhắc "ROP chain"; người rà để trống vì chất lượng `unclear`. |
| 25 | `27052` | `full_enough` | `Data Integrity and Authentication; Implementation` | thêm `System Access` | FP `System Access` | Bài có cụm "login bypass problem" nên luật bắt thêm System Access; giới hạn của luật dựa trên cụm từ. |
| 77 | `36883` | `full_enough` | `Cryptanalysis` | thêm `Cryptography` | FP `Cryptography` | Bài có mã RSA và từ `decrypt` nên tín hiệu Cryptography mạnh vẫn giữ; ranh giới Cryptography/Cryptanalysis chưa tách được bằng luật hiện tại. |
| 78 | `26517` | `full_enough` | `Access Control; Implementation; System Access; Social Engineering` | thiếu `Access Control` | FN `Access Control` | Văn bản giống hệt case 70 (`26520`) nhưng nhãn người rà của case 70 không có Access Control; không thể tách hai văn bản giống nhau bằng luật văn bản. |

## 4. Ý nghĩa và giới hạn

- Đây là kết quả **in-sample trên tập phát triển**; 96/100 không phải bằng chứng v4 tổng quát tốt. Trên tập mù mới 100 case, đối chiếu với nhãn AI tham chiếu chỉ đạt **36/100 (36,0%) khớp đúng tập KU** (83 case AI đánh `full_enough`: 26/83 = 31,3%); nếu chấp nhận lệch 1 KU là 75/100 (75,0%). Nhãn AI chưa qua người rà chốt và không phải kết quả chính thức.
- Không dùng kết quả G2 in-sample để suy rộng cho 7.744 bài, không kết luận xu hướng 2012–2020 vs 2021–2026.
- Nếu người rà chốt lại nhãn trên tập mù mới, cần khóa phiếu trước khi mở dự đoán v4; không tiếp tục tinh chỉnh v4 trên chính tập đó rồi vẫn gọi là tập mù.

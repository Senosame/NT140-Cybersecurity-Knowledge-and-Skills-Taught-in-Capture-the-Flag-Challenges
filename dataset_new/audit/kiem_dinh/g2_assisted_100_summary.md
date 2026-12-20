# Tóm tắt G2 — Đối chiếu thăm dò có hỗ trợ AI trên 100 case mới (assisted review, 20/12/2026)

**Trạng thái:** nhãn cuối do người rà chốt sau khi xem gợi ý LLM; mọi case được gắn `assisted_review_2026-12-20`. **Đây là đối chiếu thăm dò có hỗ trợ AI, không phải kiểm định chính thức trên mẫu mù, không phải precision/recall/F1 chính thức.** Phiếu mù 50 case (`blind_validation_v3_holdout_50.csv`) vẫn để trống, chưa dùng LLM, để dành cho kiểm định chính thức sau.

## 1. Thiết kế mẫu

- 100 ID mới rút ngẫu nhiên không lặp, seed `14020261221`, từ **7.370 ID đủ điều kiện** trong corpus 7.744 (loại 374 ID trong corpus: 339 ID lịch sử và 50 ID phiếu mù 50 case đang để trống).
- Phân bổ năm 2021–2026: **45/19/18/10/5/3**; cả 100 là Jeopardy.
- Nhãn: gợi ý LLM từ văn bản + rubric theo quy ước nhóm (OSINT → Human Security / Social Engineering + `osint_signal=yes`); người rà đã kiểm tra và chốt; ghi dấu `assisted_review_2026-12-20` cho mọi case.
- Khóa phiếu: `g2_assisted_100_locked.csv`, SHA-256 `bca873e874063819c71dbfe175b2e656ef6be8ed26302f96fb0c551a7ae14f0d`.

## 2. Kết quả đối chiếu v3 (thăm dò, assisted review)

Đơn vị so sánh: **tập KU cấp bài** (đa nhãn); TP = cả hai cùng gán; FP = v3 gán thêm; FN = nhãn người rà chốt có nhưng v3 bỏ sót. So sánh sau khi chuẩn hóa chữ hoa/thường và khoảng trắng.

| Tập so sánh | n | Khớp đúng tập KU | Khớp đúng tập KA | TP / FP / FN | Micro Precision | Micro Recall | Micro F1 | OSINT signal đồng thuận |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Tất cả 100 case mới** | 100 | **27 (27,0%)** | 38 (38,0%) | **55 / 39 / 82** | **0,585** | **0,401** | **0,476** | 93/100 |
| **Chỉ 83 case `full_enough`** | 83 | **21 (25,3%)** | 31 (37,3%) | **54 / 32 / 75** | **0,628** | **0,419** | **0,502** | 76/83 |

- Người rà chốt có ≥1 KU: **88/100**; v3 gợi ý ≥1 KU: **60/100**.
- Chất lượng văn bản (nhãn cuối): **83 `full_enough`**, **8 `summary_or_link`**, **7 `unclear`**, **2 `unreadable_or_blocked`**.
- OSINT: đồng thuận tín hiệu 93/100; nhãn người rà chốt có OSINT 7 case, v3 bật tín hiệu 2 case.

## 3. Lỗi nổi bật của v3 trên 100 case mới

| KU | Người rà chốt | v3 gán | Cùng đồng ý | Người có–v3 thiếu (FN) | v3 có–người không (FP) |
|---|---:|---:|---:|---:|---:|
| Implementation | 47 | 11 | 11 | **36** | **0** |
| Cryptography | 21 | 29 | 19 | **2** | **10** |
| System Access | 11 | 1 | 0 | **11** | **1** |
| Data Integrity and Authentication | 4 | 8 | 1 | **3** | **7** |
| Cryptanalysis | 13 | 4 | 4 | **9** | **0** |
| Social Engineering | 7 | 2 | 1 | **6** | **1** |
| Component Reverse Engineering | 10 | 11 | 8 | **2** | **3** |
| Digital Forensics | 15 | 10 | 10 | **5** | **0** |
| Network Services | 0 | 5 | 0 | **0** | **5** |
| Analysis and Testing | 0 | 3 | 0 | **0** | **3** |
| Network Defense | 0 | 3 | 0 | **0** | **3** |
| System Control | 4 | 1 | 1 | **3** | **0** |
| Access Control | 2 | 0 | 0 | **2** | **0** |
| Personal Data Privacy and Security | 0 | 2 | 0 | **0** | **2** |
| Deployment and Maintenance | 0 | 1 | 0 | **0** | **1** |
| Distributed Systems Architecture | 0 | 1 | 0 | **0** | **1** |
| Identity Management | 0 | 1 | 0 | **0** | **1** |
| Information Storage Security | 1 | 0 | 0 | **1** | **0** |
| Network Implementations | 1 | 0 | 0 | **1** | **0** |
| System Thinking | 1 | 0 | 0 | **1** | **0** |
| Systems Administration | 0 | 1 | 0 | **0** | **1** |

- v3 bỏ sót nhiều nhất `Implementation` (FN 36), `System Access` (11), `Cryptanalysis` (9), `Social Engineering` (6), `Digital Forensics` (5), `Data Integrity and Authentication` (3), `System Control` (3), `Component Reverse Engineering` (2), `Cryptography` (2).
- v3 gán thừa nhiều nhất `Cryptography` (FP 10), `Data Integrity and Authentication` (7), `Network Services` (5), `Component Reverse Engineering` (3), `Analysis and Testing` (3), `Network Defense` (3), `Personal Data Privacy and Security` (2).
- Bảng từng case: `g2_assisted_100_comparison.csv`; nhãn đã khóa: `g2_assisted_100_locked.csv`.

## 4. Giới hạn bắt buộc

- Đây là **assisted review** (LLM gợi ý nhãn, người rà kiểm tra/chốt), không phải kiểm định chính thức trên mẫu mù; không gọi các chỉ số P/R/F1 là chính thức.
- n=100 là mẫu thăm dò; sai số lấy mẫu worst-case 95% xấp xỉ ±10 điểm % cho một tỷ lệ chung nếu dùng cả 100 case; không đủ mẫu cho precision/recall/F1 tin cậy theo từng KU, không kết luận theo năm (2025–2026 chỉ có 5 và 3 case).
- Mẫu 100 case mới khác với 50 case chẩn đoán cũ; không so trực tiếp hai bộ để tuyên bố v3 tăng/giảm độ chính xác.
- Không gọi 59,32% là độ đúng; không suy rộng cho 7.744 bài; không kết luận xu hướng 2012–2020 vs 2021–2026; không dùng kết quả này để tinh chỉnh v3 rồi vẫn gọi là hold-out.
- Nhãn cuối được chốt sau khi xem gợi ý LLM nên có thể chịu ảnh hưởng của gợi ý; muốn kiểm định chính thức cần người rà tự điền mẫu mù mới (phiếu 50 case hiện đang để trống).

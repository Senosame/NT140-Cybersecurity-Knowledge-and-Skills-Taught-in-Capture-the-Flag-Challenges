# Kiểm định và các ca rà

**G2 — Assisted review 100 case mới (20/12/2026):** 100 ID mới (seed `14020261221`, 7.370 ID đủ điều kiện, phân bổ 45/19/18/10/5/3, cả 100 Jeopardy) đã được LLM gợi ý nhãn theo rubric, người rà kiểm tra/chốt và khóa; mọi case gắn `assisted_review_2026-12-20`. Kết quả đối chiếu v3: khớp đúng tập KU **27/100 (27,0%)**; 83 `full_enough`: **21/83 (25,3%)**, TP/FP/FN 54/32/75, micro P/R/F1 0,628/0,419/0,502; KA 38/100; OSINT signal đồng thuận 93/100. Đây là **đối chiếu thăm dò có hỗ trợ AI, không phải kiểm định chính thức**. Tệp: [`g2_assisted_100_summary.md`](g2_assisted_100_summary.md), [`g2_assisted_100_locked.csv`](g2_assisted_100_locked.csv), [`g2_assisted_100_comparison.csv`](g2_assisted_100_comparison.csv), [`g2_assisted_100_lock.txt`](g2_assisted_100_lock.txt).

- **Mẫu sơ bộ 60:** [`review_sample.md`](review_sample.md), [`review_sample.csv`](review_sample.csv); gợi ý v0 **chỉ xem sau khi gán nhãn** tại [`review_predictions.csv`](review_predictions.csv).
- **Các ca đã trao đổi trước đây:** [`group_reviewed_cases.csv`](group_reviewed_cases.csv) (17 ID) và [`group_reviewed_vs_pilot_v0.csv`](group_reviewed_vs_pilot_v0.csv); [`preliminary_manual_review.md`](preliminary_manual_review.md) chỉ là ghi chú sơ bộ, **không phải bộ nhãn tham chiếu vàng**.
- Các phiếu lịch sử và bảng thử v2 cũ đã được lưu trữ ngoài repo, không còn trong repository.

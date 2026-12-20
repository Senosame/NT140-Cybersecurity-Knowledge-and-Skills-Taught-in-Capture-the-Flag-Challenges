# Kiểm định và các ca rà

**Phiếu mẫu mù mới cho kiểm định độc lập v3 (20/12/2026):** rà [phiếu 50 case mới](blind_validation_v3_holdout_50.csv) theo [hướng dẫn riêng](blind_validation_v3_holdout_50_guide.md). Mẫu được chọn ngẫu nhiên từ **7.420 ID đủ điều kiện** (loại 324/339 ID đã dùng trước đó khỏi corpus 7.744), phân bổ **22/9/9/5/3/2** theo năm 2021–2026, seed `14020261220`, hiện để trống chú giải. Script tạo phiếu: [`make_blind_validation_v3_holdout_50.py`](../../make_blind_validation_v3_holdout_50.py). Mẫu này **không được dùng để tinh chỉnh v3**; `n=50` chỉ cho ước lượng thăm dò (sai số worst-case 95% khoảng ±14 điểm %), không đủ precision/recall/F1 theo từng KU.

**Phiếu 100 case cũ (chẩn đoán phát triển v3):** [phiếu mù 100 case](blind_validation_100.csv) theo [hướng dẫn riêng](blind_validation_100_guide.md); mẫu chọn ngẫu nhiên, phân bổ **45/19/18/10/5/3** theo năm từ 7.520 ID đủ điều kiện, loại 239 ID đã dùng/thảo luận trước (danh sách ở [`blind_validation_100_excluded_ids.csv`](blind_validation_100_excluded_ids.csv)). `n=100` chỉ cho ước lượng tổng thể thăm dò (sai số lý thuyết khoảng ±10 điểm % nếu dùng được toàn bộ), **không đủ precision/recall/F1 tin cậy theo từng KU**.

**Kết quả đã điền (20/12/2026):** 50 case đã có nhãn người rà tự điền. Đối chiếu thăm dò với v3 (v3 thay thế v1 từ 20/12/2026): [`validation_50_filled_summary.md`](validation_50_filled_summary.md) và bảng từng case [`validation_50_filled_comparison.csv`](validation_50_filled_comparison.csv). Đây là chẩn đoán nội bộ, không phải hold-out độc lập.

- Script tạo phiếu 100: [`make_blind_validation_sample_100.py`](../../make_blind_validation_sample_100.py) (đọc danh sách loại trừ ở trên; không ghi đè phiếu đã có chú giải).
- **Mẫu sơ bộ 60:** [`review_sample.md`](review_sample.md), [`review_sample.csv`](review_sample.csv); gợi ý v0 **chỉ xem sau khi gán nhãn** tại [`review_predictions.csv`](review_predictions.csv).
- **Các ca đã trao đổi trước đây:** [`group_reviewed_cases.csv`](group_reviewed_cases.csv) (17 ID) và [`group_reviewed_vs_pilot_v0.csv`](group_reviewed_vs_pilot_v0.csv); [`preliminary_manual_review.md`](preliminary_manual_review.md) chỉ là ghi chú sơ bộ, **không phải bộ nhãn tham chiếu độc lập**.

Khi rà phiếu 100, không xem dự đoán ở `phan_loai/` hay phiếu người khác trước khi khóa nhãn. Các phiếu lịch sử 120/25 và bảng thử v2 cũ đã được lưu trữ ngoài repo, không còn trong repository.

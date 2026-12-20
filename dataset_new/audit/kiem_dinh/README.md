# Kiểm định và các ca rà

**Phương án hiện hành từ 16/12/2026:** rà [phiếu mù 100 case](blind_validation_100.csv) theo [hướng dẫn riêng](blind_validation_100_guide.md). Mẫu được chọn ngẫu nhiên, phân bổ **45/19/18/10/5/3** theo năm 2021–2026 từ 7.520 ID còn đủ điều kiện; toàn bộ ID đã dùng/thảo luận trước (239 ID) bị loại. `n=100` chỉ cho ước lượng tổng thể thăm dò (sai số lý thuyết khoảng ±10 điểm % nếu dùng được toàn bộ), **không đủ precision/recall/F1 tin cậy theo từng KU**.

**Lịch sử, không điền tiếp:**

- Phiếu gọn 25 case (16/12/2026): [`blind_validation_25_guide.md`](blind_validation_25_guide.md), [`blind_validation_25.csv`](blind_validation_25.csv) — đã được thay bằng phiếu 100.
- Script tạo phiếu 100: [`make_blind_validation_sample_100.py`](../../make_blind_validation_sample_100.py).
- Phiếu 120 v2 (15/12/2026): [`blind_validation_guide.md`](blind_validation_guide.md), [người 1](blind_validation_reviewer_1.csv) / [người 2](blind_validation_reviewer_2.csv), nhật ký đổi 9 ID [`blind_validation_sample_v2_changes.csv`](blind_validation_sample_v2_changes.csv). Từ 16/12, 10 dòng đầu phiếu người 1 đã điền qua thảo luận (`assisted_review`), **không phải nhãn mù độc lập**; toàn bộ 120 ID bị loại khỏi mẫu 100.

Khi rà phiếu 100, không xem dự đoán ở `phan_loai/` hay phiếu người khác trước khi khóa nhãn.

**Kết quả đã điền (19/12/2026):** 50/100 case đầu đã có nhãn người rà tự điền. Đối chiếu thăm dò với v1: [`validation_50_filled_summary.md`](validation_50_filled_summary.md) và bảng từng case [`validation_50_filled_comparison.csv`](validation_50_filled_comparison.csv).

- Mẫu sơ bộ 60: [`review_sample.md`](review_sample.md), [`review_sample.csv`](review_sample.csv); gợi ý v0 **chỉ xem sau khi gán nhãn** tại [`review_predictions.csv`](review_predictions.csv).
- Các ca đã trao đổi: [`group_reviewed_cases.csv`](group_reviewed_cases.csv) (17 ID) và [`group_reviewed_vs_pilot_v0.csv`](group_reviewed_vs_pilot_v0.csv); [`preliminary_manual_review.md`](preliminary_manual_review.md) chỉ là ghi chú sơ bộ, **không phải bộ nhãn tham chiếu độc lập**.

Không chạy lại script tạo phiếu sau khi người rà bắt đầu điền nếu chưa kiểm tra ID/version; script sẽ từ chối ghi đè phiếu đã có chú giải.

# Kiểm định và các ca rà

**Phương án gọn từ 16/12/2026:** chỉ rà [phiếu mù 25 case](blind_validation_25.csv) theo [hướng dẫn riêng](blind_validation_25_guide.md). Phiếu 120 bên dưới giữ làm lịch sử; 10 dòng đầu phiếu người 1 đã được điền qua thảo luận, không phải nhãn mù độc lập.

**Phiếu 120 cũ (lưu lịch sử, không cần điền tiếp):** [`blind_validation_guide.md`](blind_validation_guide.md), [người 1](blind_validation_reviewer_1.csv) / [người 2](blind_validation_reviewer_2.csv). Bản v2 ngày 15/12 đã thay 9 ID lộ nhãn cùng tầng; nhật ký ở [`blind_validation_sample_v2_changes.csv`](blind_validation_sample_v2_changes.csv). Từ 16/12, 10 dòng đầu phiếu người 1 đã được điền qua thảo luận; không coi toàn bộ phiếu 120 là tập mù nguyên vẹn. Khi rà phiếu 25, không xem dự đoán ở `phan_loai/` trước khi khóa nhãn.

- Mẫu sơ bộ 60: [`review_sample.md`](review_sample.md), [`review_sample.csv`](review_sample.csv); gợi ý v0 **chỉ xem sau khi gán nhãn** tại [`review_predictions.csv`](review_predictions.csv).
- Các ca đã trao đổi: [`group_reviewed_cases.csv`](group_reviewed_cases.csv) (17 ID) và [`group_reviewed_vs_pilot_v0.csv`](group_reviewed_vs_pilot_v0.csv); [`preliminary_manual_review.md`](preliminary_manual_review.md) chỉ là ghi chú sơ bộ, **không phải bộ nhãn tham chiếu độc lập**.

Không chạy lại script tạo phiếu sau khi người rà bắt đầu điền nếu chưa kiểm tra ID/version; script sẽ từ chối ghi đè phiếu đã thay đổi.

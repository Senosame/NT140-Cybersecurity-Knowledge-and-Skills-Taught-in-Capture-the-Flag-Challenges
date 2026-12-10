# Kiểm định và các ca rà

**Nếu đang gán nhãn mù:** chỉ mở [`blind_validation_guide.md`](blind_validation_guide.md) và **phiếu của mình** ([người 1](blind_validation_reviewer_1.csv) / [người 2](blind_validation_reviewer_2.csv)). Mẫu 120 chưa được rà độc lập; **9 ID đã thảo luận phải thay bằng 9 ID cùng tầng** trước khi dùng làm mẫu mù. Dùng [danh mục KA/KU](../phuong_phap/keywords_reference.md), không xem dự đoán ở `phan_loai/`.

- Mẫu sơ bộ 60: [`review_sample.md`](review_sample.md), [`review_sample.csv`](review_sample.csv); gợi ý v0 **chỉ xem sau khi gán nhãn** tại [`review_predictions.csv`](review_predictions.csv).
- Các ca đã trao đổi: [`group_reviewed_cases.csv`](group_reviewed_cases.csv) (17 ID) và [`group_reviewed_vs_pilot_v0.csv`](group_reviewed_vs_pilot_v0.csv); [`preliminary_manual_review.md`](preliminary_manual_review.md) chỉ là ghi chú sơ bộ, **không phải bộ nhãn tham chiếu độc lập**.

Không chạy lại script tạo phiếu sau khi người rà bắt đầu điền nếu chưa kiểm tra ID/version; script sẽ từ chối ghi đè phiếu đã thay đổi.

# Phân loại tự động — v0/v1

- **v0:** [`pilot_ka.csv`](pilot_ka.csv), [`pilot_ku.csv`](pilot_ku.csv) — dò từ khóa thử nghiệm; không phải tỷ lệ nhãn đúng.
- **v1 thăm dò:** [`classified_all_v1_exploratory.csv`](classified_all_v1_exploratory.csv) (mỗi ID một dòng), [`classified_all_v1_exploratory.md`](classified_all_v1_exploratory.md), [`v1_percentages.csv`](v1_percentages.csv) — phần lớn nhãn gợi ý tự động; 17 ID nhóm đã trao đổi có trạng thái riêng.

Mã tương ứng ở `dataset_new/analyze_pilot_topics.py`, `classify_all_v1_exploratory.py`, `summarize_classifications.py`; chỉ mã tổng hợp bảng % chạy được khi không có corpus toàn văn. **Bản thử v2 cũ đã được lưu trữ ngoài repo, không dùng trong kết luận.** **Không kết luận tăng/giảm KA/KU so với bài báo từ các bảng thăm dò.**

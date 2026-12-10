# Phân loại tự động — v0/v1 và bản thử v2

- **v0:** [`pilot_ka.csv`](pilot_ka.csv), [`pilot_ku.csv`](pilot_ku.csv) — dò từ khóa thử nghiệm; không phải tỷ lệ nhãn đúng.
- **v1 thăm dò:** [`classified_all_v1_exploratory.csv`](classified_all_v1_exploratory.csv) (mỗi ID một dòng), [`classified_all_v1_exploratory.md`](classified_all_v1_exploratory.md), [`v1_percentages.csv`](v1_percentages.csv) — phần lớn nhãn gợi ý tự động; 17 ID nhóm đã trao đổi có trạng thái riêng.
- **v2 thử quy tắc, chưa kiểm định:** [`classified_all_v2_exploratory.csv`](classified_all_v2_exploratory.csv), [`classified_all_v2_exploratory.md`](classified_all_v2_exploratory.md), [`v2_percentages.csv`](v2_percentages.csv). [`topic_percentages_v1_v2.md`](topic_percentages_v1_v2.md) giải thích hai mẫu số khác nhau.

Mã tương ứng ở `dataset_new/analyze_pilot_topics.py`, `classify_all_v1_exploratory.py`, `classify_all_v2_exploratory.py`, `summarize_classifications.py`; chỉ mã tổng hợp bảng % chạy được khi không có corpus toàn văn. **Không kết luận tăng/giảm KA/KU so với bài báo từ các bảng thăm dò.**

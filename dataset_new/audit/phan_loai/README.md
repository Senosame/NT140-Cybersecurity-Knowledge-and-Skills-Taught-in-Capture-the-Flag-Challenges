# Phân loại tự động — v0/v4

- **v0:** [`pilot_ka.csv`](pilot_ka.csv), [`pilot_ku.csv`](pilot_ku.csv) — dò từ khóa thử nghiệm; không phải tỷ lệ nhãn đúng.
- **v4 thăm dò:** [`classified_all_v4.csv`](classified_all_v4.csv) (mỗi ID một dòng), [`classified_all_v4.md`](classified_all_v4.md), [`v4_percentages.csv`](v4_percentages.csv) — nhãn gợi ý tự động hoàn toàn; v4 là phiên bản hiện hành từ 21/12/2026, gộp OSINT vào Human Security / Social Engineering. 17 ID nhóm trao đổi là lịch sử v1, không áp dụng vào v4.

Mã tương ứng ở `dataset_new/analyze_pilot_topics.py`, `classify_all_v4.py`, `summarize_classifications.py`; chỉ mã tổng hợp bảng % chạy được khi không có corpus toàn văn. **Bản thử v2 cũ đã được lưu trữ ngoài repo, không dùng trong kết luận.** **Không kết luận tăng/giảm KA/KU so với bài báo từ các bảng thăm dò.**

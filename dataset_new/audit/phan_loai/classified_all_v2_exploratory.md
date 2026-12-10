# Phân loại thăm dò v2 — bảng từng bài, CHƯA kiểm định

Phiên bản `team_rules_v2_exploratory_2026-12-09`. Bắt đầu từ bảng v1 đóng băng; chỉ thêm quy tắc có ngữ cảnh cho `SQLi`, vượt kiểm tra admin, SQL nối chuỗi, open redirect và một số cách mô tả injection bằng tiếng Trung; nhận diện thêm tra cứu nguồn công khai. Bốn ID đã biết chỉ là tóm tắt/liên kết được chuyển sang `needs_full_text_review` thay vì tự động gán KU. Giữ nguyên 17 nhãn nhóm đã trao đổi. Đầu ra `classified_all_v2_exploratory.csv` gồm **7.744 dòng**, không phải 7.744 nhãn đúng. V0/v1 không bị sửa.

## Độ phủ (không phải độ chính xác)

- Có ≥1 KU: **4287/7.744** (55.36%).
- Có OSINT riêng: **207/7.744** (2.67%).
- Không nhãn KU/OSINT theo quy tắc: **3309**; cần xem toàn văn trước khi gán: **4**.
- Nhãn nhóm đã trao đổi: **17**; nhãn chỉ do máy gợi ý: **4414**.
- So với v1, **81** bài đổi nhãn; **69** bài trước đó không nhãn nay có gợi ý. Đây KHÔNG phải số bài được sửa đúng.

Tính bảng KA/KU theo năm và toàn tập bằng `python -B dataset_new/summarize_classifications.py v2` → `audit/phan_loai/v2_percentages.csv`. V1: lệnh tương tự với `v1`.

## Giới hạn bắt buộc khi trình bày

- Phần lớn nhãn là từ khóa/quy tắc tự động và có thể bỏ sót hoặc gán nhầm; các ca dùng để viết v2 **không phải** tập kiểm tra độc lập.
- `prevalence_all_pct` của bảng tỷ lệ là **tỷ lệ bài có nhãn trên 7.744 bài**, cho phép đa nhãn nên các tỷ lệ KA không cộng thành 100%.
- `mean_equal_label_share_among_KU_articles_pct` chia đều một điểm cho các KU của một bài **trong các bài có KU**; tổng các KA xấp xỉ 100%, nhưng **không phải tỷ trọng từ khóa** như bài báo. Không so tỷ lệ v1/v2 với tỷ lệ bài báo như cùng phép đo.
- OSINT là nhãn kỹ năng ngoài 55 KU; câu chỉ nhắc từ khóa trong đề hay ngữ cảnh phủ định có thể còn gây sai; cần kiểm tra bằng mẫu ngẫu nhiên, người đọc độc lập và đánh giá lỗi trước khi kết luận.

# Dữ liệu và chất lượng

1. [`manifest.csv`](manifest.csv): từng URL đã xử lý, năm/thể thức, trạng thái tải và lớp kiểm toán (**14.713 ID**).
2. [`quality_report.md`](quality_report.md): cách hiểu `ok`, link-stub, đoạn rác đã nhận biết và giới hạn toàn văn.
3. [`priority_ids.csv`](priority_ids.csv): **7.744 ID** ưu tiên đã chốt; mã phân loại dùng danh sách này.
4. [`manual_sample.csv`](manual_sample.csv): 41 ca rà chất lượng đầu vào; **không phải nhãn KA/KU độc lập**.

Văn bản tải về và tệp dẫn xuất ở `dataset_new/downloaded/` và `dataset_new/analysis_ready/` ngoài Git; **không chỉnh sửa bản gốc**, không đổi 7.744 ID nếu không công bố phiên bản corpus mới. Chạy lại từ gốc repo: `python -B dataset_new/audit_corpus.py` và `python -B dataset_new/analyze_priority_corpus.py` (cần tệp tải cục bộ).

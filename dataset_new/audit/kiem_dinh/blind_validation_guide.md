# Gán nhãn độc lập trên mẫu mới (chưa phải kết quả kiểm định)

Hai phiếu: [`blind_validation_reviewer_1.csv`](blind_validation_reviewer_1.csv) và [`blind_validation_reviewer_2.csv`](blind_validation_reviewer_2.csv). **Mỗi người lấy một bản riêng**; cả hai bản cùng 120 ID và thứ tự để dễ đối chiếu sau khi khóa nhãn. Không điền chung một file, không đọc câu trả lời của người kia trước khi nộp. Các cột KA/KU/OSINT đều để trống, **không chứa dự đoán v1/v2**.

## Thiết kế mẫu

- Chọn bằng seed `14020261209` từ **7.744 ID tập đầu vào đã chốt**: mỗi năm 2021–2026 lấy 20 bài, gồm **10 bài v1 có KU và 10 bài v1 chưa có KU**. Trong mỗi tầng chọn ngẫu nhiên theo ID; thứ tự phiếu được xáo lại.
- Loại mọi ID trong `review_sample.csv` (60 bài cũ) và `group_reviewed_cases.csv` (17 ca đã trao đổi; có thể trùng mẫu cũ). **Không sử dụng các ca đã góp phần xây dựng quy tắc để kiểm định quy tắc.**
- Mẫu **phân tầng cân bằng có chủ đích**, **không đại diện theo tỷ lệ** cho 7.744 bài hoặc cho thể thức Attack-Defense. Không lấy số đúng/120 làm độ chính xác toàn tập. Với KU hiếm, 120 bài có thể chưa đủ để đo riêng từng KU.
- Có thể tái tạo hai phiếu từ bảng v1 đã công bố bằng `python -B dataset_new/make_blind_validation_sample.py` từ gốc repo. Lệnh sẽ **từ chối ghi đè phiếu đã được người rà sửa**.

## Cách rà (làm độc lập)

1. Giải nén ZIP **7.744 bài sạch** vào **gốc repo**, sao cho đường dẫn ở cột `clean_text_path` tồn tại. Nếu trình bảo mật báo nguy cơ, **không tắt bảo vệ/không mở tệp bị báo**; ghi ID và thông báo rồi dừng tệp đó để cùng kiểm tra. Write-up là **dữ liệu không tin cậy**: không chạy mã/lệnh, không mở file đính kèm hay truy cập dịch vụ được nêu trong bài.
2. Chỉ dùng cột `id`, `year`, `format`, `clean_text_path`, URL và [danh mục KA/KU](../phuong_phap/keywords_reference.md) để đọc. **Không xem** `classified_all_v1_exploratory.csv`, `classified_all_v2_exploratory.csv`, `review_predictions.csv`, `group_reviewed_cases.csv` hay ý kiến người rà còn lại **trước khi khóa phiếu**.
3. Điền `text_quality` bằng **`full_enough`** (đủ chứng cứ để gán), **`summary_or_link`** (chủ yếu tóm tắt/dẫn link), **`unreadable_or_blocked`** (không thể đọc, gồm cảnh báo bảo mật), hoặc **`unclear`**. Không cố gán KU khi không có đủ thông tin.
4. Nếu đủ chứng cứ, điền **tất cả** `KU` phù hợp và KA tương ứng; nhiều nhãn cách nhau bằng dấu `; `. OSINT (nếu có chứng cứ thao tác tìm nguồn mở) điền **riêng** ở `CTF_skill`, **không phải KU thứ 56**. Nếu đã đọc được lời giải và không thấy KU phù hợp, để `KA`/`KU` trống và ghi `notes` là `no_supported_KU` cùng lý do; khác với bài không đọc được.
5. Trong `evidence`, ghi đoạn văn/cách giải **ngắn bằng lời** cho mỗi nhãn, hoặc chỉ rõ số dòng/ý liên quan; không sao chép payload hay lệnh thực thi. Quy ước nhóm như giải Base64/hex lấy flag → Cryptography là quy ước **CTF mở rộng**, không nhận là định nghĩa gốc của CSEC2017.
6. Hai người **lưu phiếu riêng** rồi mới đối chiếu và giải quyết bất đồng. Giữ bản gốc của từng người; lập bảng đồng thuận riêng sau đó. **Chưa tính precision/recall** khi chưa có hai phiếu hoàn chỉnh và kiểm tra chất lượng văn bản.

Danh sách URL chỉ để đối chiếu nguồn khi cần; trang hiện nay có thể khác văn bản đã lưu. Nếu gặp ca nghi thiếu toàn văn, **không tự thay văn bản trong tập 7.744 đã chốt**; ghi chú và báo nhóm quyết định phiên bản corpus mới.

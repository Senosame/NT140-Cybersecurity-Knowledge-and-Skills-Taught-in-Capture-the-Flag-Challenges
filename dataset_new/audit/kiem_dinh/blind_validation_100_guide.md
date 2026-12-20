# Phiếu rà mù 100 case (16/12/2026)

**Phiếu chẩn đoán 100 case (16/12/2026):** [`blind_validation_100.csv`](blind_validation_100.csv) — đã điền 50 case và dùng làm chẩn đoán nội bộ v3, không phải tập kiểm định chính thức. Các phiếu 120 v2 và 25 case trước đây đã được **lưu trữ ngoài repo** (không điền tiếp). Danh sách 239 ID bị loại được lưu ở [`blind_validation_100_excluded_ids.csv`](blind_validation_100_excluded_ids.csv). **Mẫu mù mới cho v3 (20/12/2026):** xem [`blind_validation_v3_holdout_50_guide.md`](blind_validation_v3_holdout_50_guide.md) và [`blind_validation_v3_holdout_50.csv`](blind_validation_v3_holdout_50.csv) (50 case, chưa điền); nếu dùng LLM hỗ trợ nhãn thì gọi là assisted review, ghi `assisted_review_<ngày>`.

## Thiết kế mẫu

- Chọn cố định bằng `random.Random(14020261217)` từ **7.744 ID tập đầu vào đã khóa** (`priority_ids.csv`), **phân bổ theo tỷ lệ năm sự kiện**: 2021: **45**, 2022: **19**, 2023: **18**, 2024: **10**, 2025: **5**, 2026: **3** (tổng 100; phương pháp phần dư lớn nhất theo cỡ năm của corpus).
- Trước khi chọn, loại **239 ID** đã từng xuất hiện trong các mẫu/phiếu/thảo luận trước: mẫu 60, 17 ca nhóm, phiếu 120 v2 (gồm 10 ca người 1 đã điền `assisted_review`), phiếu gọn 25, 9 ID lộ nhãn ban đầu, 41 ca kiểm toán chất lượng và các ID trong ghi chú thảo luận riêng. Còn **7.520 ID** đủ điều kiện; 100 ID được rút ngẫu nhiên không lặp lại trong từng năm, không dùng v1/v2 để chọn.
- Kết quả kiểm tra: **100 ID duy nhất**, đúng phân bổ năm; **cả 100 là Jeopardy** (không có Attack-Defense); tất cả đường dẫn văn bản tồn tại trong bản cục bộ; các cột chú giải còn trống; không trùng bất kỳ ID nào của phiếu 120, phiếu 25, 60 mẫu cũ, 17 ca nhóm hay 10 ca assisted.
- Có thể tái tạo phiếu từ gốc repo bằng `python -B dataset_new/make_blind_validation_sample_100.py`; script từ chối ghi đè nếu phiếu đã có chú giải.

## Cách rà

1. Giải nén ZIP **7.744 bài sạch** vào gốc repo sao cho các đường dẫn ở cột `clean_text_path` tồn tại (văn bản không nằm trên GitHub). Không chỉnh sửa bản gốc; write-up là dữ liệu không tin cậy, **không chạy mã/lệnh** trong bài.
2. Nếu có hai người rà độc lập: **sao file trống `blind_validation_100.csv` thành hai bản riêng trước khi điền**; không điền chung, không xem phiếu người kia.
3. Chỉ dùng cột `id, year, format, clean_text_path, ctftime_url` để đọc, cùng [định nghĩa KA/KU](../../KA_KU_DEFINITIONS.md) và [hướng dẫn ranh giới](../../KA_KU_REVIEW_GUIDE.md). **Không xem** `phan_loai/`, `review_predictions.csv`, `group_reviewed_cases.csv` hay phiếu người kia trước khi khóa phiếu.
4. Điền các cột:
   - `text_quality`: `full_enough` / `summary_or_link` / `unreadable_or_blocked` / `unclear`;
   - `KA`, `KU`: tên theo CSEC2017, nhiều nhãn cách nhau `; `; một bài có thể đa KU;
   - `CTF_skill`: `OSINT` nếu có bằng chứng. **Lưu ý từ 20/12/2026:** v3 đã gộp OSINT vào **Human Security / Social Engineering** (KU `Social Engineering`), không tạo KU thứ 56; các nhãn 50 case đã điền theo quy ước cũ được giữ nguyên để đối chiếu lịch sử.
   - `evidence`: giải thích ngắn bằng lời (không chép payload/lệnh);
   - `notes`: ghi rõ `no_supported_KU` khi đọc được lời giải nhưng không có KU phù hợp; ghi thiếu toàn văn/script-only/chất lượng nếu có.
5. Không ép nhãn cho bài thiếu chứng cứ; bài không đủ dữ liệu khác với bài đủ nội dung nhưng không có KU.
6. **Nếu hỏi trợ lý/AI trước khi khóa phiếu:** ghi `assisted_review_<ngày>` vào `notes`; ca đó không còn là nhãn mù độc lập, cần báo để loại khỏi mẫu số chính khi tổng hợp. Không đưa nội dung các ca chưa khóa lên chat để xin gợi ý.

## Sau khi điền xong

- Ghi thời gian khóa và SHA-256 phiếu trước khi đối chiếu (nếu có hai người); báo cáo thống kê `text_quality` (tách khỏi mẫu số bị loại).
- Với **n = 100**, nếu toàn bộ dùng được và chọn ngẫu nhiên, sai số lấy mẫu worst-case 95% xấp xỉ **±10 điểm phần trăm** cho một tỷ lệ chung; các ca loại trừ/từ chối hay việc chỉ có một người rà sẽ làm sai số lớn hơn và có thể gây lệch. Đây là mức tối thiểu cho **ước lượng thăm dò**, không phải hằng số bảo đảm.
- **Không** suy rộng kết quả cho 239 ID đã bị loại trước khi chọn (đó là phần không mù/đã dùng).
- **Không** báo precision/recall/F1 đáng tin cậy theo từng KU: 100 ca chia cho 55 KU (nhiều KU hiếm) không đủ ca; chỉ báo cáo chung và đếm lỗi/ví dụ theo KU. Các năm 2025–2026 chỉ có 5 và 3 ca, không kết luận theo năm. G1 và so sánh 2012–2020 vẫn chỉ ở mức thăm dò/mô tả có giới hạn.
- Các ca đã dùng để phát triển quy tắc v3 (nếu có) phải tách khỏi 100 ca này; muốn kiểm chứng v3 cần tập giữ riêng mới.

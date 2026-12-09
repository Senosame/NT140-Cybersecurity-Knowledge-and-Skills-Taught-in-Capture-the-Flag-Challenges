# Hướng dẫn đọc thư mục `dataset_new/audit/`

Thư mục này chứa **danh sách ID, bảng kiểm toán, phiếu rà và kết quả thăm dò** của tập write-up 2021–2026. Để bạn cùng nhóm kiểm tra, **bắt đầu với `classified_all_v1_exploratory.csv` và `classified_all_v1_exploratory.md`**. Không gọi các bảng tự động là nhãn đúng đã được kiểm định.

**Mẫu số quan trọng:** `manifest.csv` ghi 14.713 URL đã xử lý; `priority_ids.csv` chọn **7.744 ID ứng viên** cho tập dẫn xuất sạch và phép phân loại. Đây chưa phải 7.744 lời giải được xác nhận thủ công là đầy đủ. Phần lớn nhãn KA/KU do từ khóa/quy tắc gợi ý; chỉ 17 ID đã được nhóm trao đổi, **không phải** nhãn do hai người gán độc lập.

## Đọc gì trước?

**Nếu bạn là người gán nhãn độc lập:** trước tiên mở [`blind_validation_guide.md`](blind_validation_guide.md) và nhận **một** trong hai phiếu [`blind_validation_reviewer_1.csv`](blind_validation_reviewer_1.csv) / [`blind_validation_reviewer_2.csv`](blind_validation_reviewer_2.csv). **Không đọc phần kết quả/dự đoán ở dưới trước khi nộp phiếu.**

1. **Xem một bài:** mở [`classified_all_v1_exploratory.csv`](classified_all_v1_exploratory.csv), tìm theo `id`. `KA`/`KU` có thể có nhiều nhãn cách nhau bằng dấu `;`; ô trống nghĩa là **quy tắc hiện tại chưa gán được**, không chứng minh bài không có kiến thức.
2. **Hiểu kết quả v1:** đọc [`classified_all_v1_exploratory.md`](classified_all_v1_exploratory.md) và [`pilot_method.md`](pilot_method.md) trước khi trích số.
3. **Xem tỷ lệ v1:** dùng [`v1_percentages.csv`](v1_percentages.csv). [`topic_percentages_v1_v2.md`](topic_percentages_v1_v2.md) có bảng dễ đọc và giải thích mẫu số, nhưng cũng chứa số của bản thử v2.
4. **Kiểm tra đầu vào:** [`priority_ids.csv`](priority_ids.csv) ghi ID đã chọn; [`quality_report.md`](quality_report.md) ghi số lượng và giới hạn sàng lọc. Toàn văn không được đẩy lên GitHub; cần corpus được chia sẻ hợp lệ để đối chiếu nội dung từng bài.

## Công dụng của từng tệp trong ảnh

| Tệp | Nội dung và cách dùng |
|---|---|
| [`blind_validation_guide.md`](blind_validation_guide.md) | Hướng dẫn gán nhãn mù trên **mẫu mới 120 ID**, cách ghi chất lượng văn bản, KA/KU/OSINT và giữ hai người rà độc lập. |
| [`blind_validation_reviewer_1.csv`](blind_validation_reviewer_1.csv), [`blind_validation_reviewer_2.csv`](blind_validation_reviewer_2.csv) | Hai phiếu **giống nhau về ID nhưng để trống toàn bộ nhãn**, mỗi người chỉ điền phiếu của mình. Chưa có nhãn con người. |
| [`classified_all_v1_exploratory.csv`](classified_all_v1_exploratory.csv) | **Bảng chính để rà hiện tại:** mỗi ID ứng viên một dòng (7.744 dòng dữ liệu), gồm năm, thể thức, KA/KU, kỹ năng OSINT riêng, trạng thái và tín hiệu máy khớp. **Nhãn thăm dò**, không phải kết quả đã kiểm định. |
| [`classified_all_v1_exploratory.md`](classified_all_v1_exploratory.md) | Tóm tắt cách tạo v1, độ phủ, thống kê theo năm và giới hạn của phép dò. |
| [`classified_all_v2_exploratory.csv`](classified_all_v2_exploratory.csv) | **Bản thử thêm quy tắc sau v1**, vẫn 7.744 ID, có thêm cột `v2_changes`. **Chưa phải đợt lọc v2 được nhóm kiểm chứng hay kết quả chính thức.** Không dùng để khẳng định đã cải thiện độ đúng. |
| [`classified_all_v2_exploratory.md`](classified_all_v2_exploratory.md) | Ghi những quy tắc được thử thêm, độ phủ và giới hạn của bản thử mang tên v2. |
| [`group_reviewed_cases.csv`](group_reviewed_cases.csv) | Nhãn KA/KU/OSINT và căn cứ ngắn của **17 bài nhóm đã trao đổi**; không phải hai người gán nhãn mù hoặc tập kiểm tra độc lập. |
| [`group_reviewed_vs_pilot_v0.csv`](group_reviewed_vs_pilot_v0.csv) | Đối chiếu 17 nhãn trên với gợi ý v0 để tìm KU bỏ sót/gán thêm; **không dùng tính độ chính xác toàn tập**. |
| [`keywords_reference.md`](keywords_reference.md) | Danh mục dễ đọc của **từ điển v0 do nhóm tạo**, 8 KA/55 KU; không phải bộ 1.623 từ khóa chưa công bố của bài báo. JSON nguồn ở `../keywords_team_pilot_v0.json`. |
| [`manifest.csv`](manifest.csv) | Bảng kiểm kê **14.713 URL** và metadata: trạng thái tải, phân nhóm kiểm toán, năm, thể thức, nguồn, độ dài văn bản, URL gốc; không chứa toàn văn. |
| [`manual_sample.csv`](manual_sample.csv) | Phiếu **41 trường hợp** trong bước kiểm toán chất lượng thu thập; **khác** mẫu 60 bài dùng để rà nhãn KA/KU. |
| [`pilot_ka.csv`](pilot_ka.csv) | Thống kê KA **v0** từ phép dò từ khóa ban đầu, theo toàn tập/năm/thể thức. |
| [`pilot_ku.csv`](pilot_ku.csv) | Thống kê KU **v0** tương ứng; giữ riêng để đối chiếu phiên bản, không thay bằng v1/v2. |
| [`pilot_method.md`](pilot_method.md) | Nguồn từ điển, nguyên tắc chọn nhãn, cách tính và các giới hạn quan trọng; đọc trước khi dùng kết quả cho báo cáo. |
| [`preliminary_manual_review.md`](preliminary_manual_review.md) | Ghi chú rà sơ bộ mẫu bài và ca nhóm đã thảo luận; **không đồng nghĩa toàn bộ mẫu đã được chốt nhãn**. |
| [`priority_ids.csv`](priority_ids.csv) | Danh sách **7.744 ID ứng viên** dùng tạo tập sạch và phân loại; có năm, thể thức, độ dài sau làm sạch, nguồn và ID sự kiện/thử thách. |
| [`quality_report.md`](quality_report.md) | Tổng kết sàng lọc, lỗi/đoạn rác đã nhận biết, tình trạng thiếu toàn văn và giới hạn của tập đầu vào. |
| [`review_predictions.csv`](review_predictions.csv) | Gợi ý **v0** trên mẫu 60 bài. **Không đưa cho người gán nhãn độc lập xem trước** để tránh ảnh hưởng quyết định. |
| [`review_sample.csv`](review_sample.csv) | Phiếu **60 bài** có cột cho hai người gán nhãn và cột đồng thuận; các cột đó **chưa được điền đầy đủ**, không phải tập kiểm tra hoàn chỉnh. |
| [`review_sample.md`](review_sample.md) | Danh sách 60 bài và URL gốc cho người rà; liên kết tới tệp `.txt` cục bộ không mở được trên GitHub vì corpus không nằm trong repo. |
| [`topic_percentages_v1_v2.md`](topic_percentages_v1_v2.md) | Trình bày bảng tỷ lệ KA/KU v1 và bản thử v2 bằng Markdown, kèm cảnh báo **không so trực tiếp % với bài báo**. |
| [`v1_percentages.csv`](v1_percentages.csv) | Tỷ lệ **8 KA/55 KU của v1**, theo toàn tập và từng năm; xem định nghĩa hai cột % bên dưới. |
| [`v2_percentages.csv`](v2_percentages.csv) | Cùng cách tính nhưng trên **bản thử quy tắc v2 chưa kiểm định**; không coi chênh lệch v1–v2 là mức cải thiện độ đúng. |

## Các cột dễ nhầm

- `label_status`: `automatic_exploratory` là gợi ý máy; `group_reviewed_not_independent` là 17 ca nhóm đã trao đổi; `unclassified` là chưa khớp quy tắc, **không phải** “không có KU”. Bản thử v2 còn dùng `needs_full_text_review` cho vài tệp đã biết chỉ có tóm tắt/liên kết.
- `KA`, `KU`, `CTF_skill`: nhãn hiển thị cuối cùng trong bảng; 17 ca nhóm đã trao đổi có thể khác dự đoán máy. **OSINT nằm ở `CTF_skill`, không phải KU thứ 56.**
- `automatic_KA`, `automatic_KU`, `automatic_CTF_skill`, `automatic_signals`: dự đoán và dấu vết từ khóa/quy tắc; **một từ xuất hiện không chứng minh** bài thật sự dùng kỹ thuật đó. `quality_warning` đánh dấu một số bài đáng ngờ, không phải bộ phát hiện thiếu toàn văn đầy đủ.
- Trong `v1_percentages.csv`, `prevalence_all_pct` là **số bài có nhãn đó / tổng 7.744 bài × 100%**; một bài nhiều nhãn nên các KA **không nhất thiết cộng thành 100%**.
- `mean_equal_label_share_among_KU_articles_pct` chia đều một điểm cho các KU được gán trong **mỗi bài có ít nhất một KU**, rồi lấy trung bình; chỉ là **tỷ trọng nhãn**. Bài báo tính theo **lượt khớp từ khóa** bằng từ điển khác, nên hai loại phần trăm **không cùng phép đo**.

## Bước kiểm chứng kế tiếp

Hai người đọc **một mẫu mới chưa dùng để viết quy tắc**, gồm cả bài v1 có và không có nhãn, gán nhãn độc lập trước khi xem `review_predictions.csv` hoặc `automatic_*`. Sau đó giải quyết bất đồng và kiểm tra gán nhầm/bỏ sót, bài thiếu toàn văn. **Chưa kết luận xu hướng KA/KU hoặc độ chính xác v1/v2** khi chưa có bước này.

Xem thêm [`../../PROJECT_FILES.md`](../../PROJECT_FILES.md) (bản đồ toàn repo) và [`../comparability_audit.md`](../comparability_audit.md) (vì sao không thể gọi đây là tái chạy phép đo bài báo).

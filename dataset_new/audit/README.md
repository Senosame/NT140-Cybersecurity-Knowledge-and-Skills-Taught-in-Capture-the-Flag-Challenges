# Bản đồ `dataset_new/audit/`

**Chốt đầu vào hiện tại:** 7.744 ID ứng viên; 7.744 tệp dẫn xuất sạch được giữ ở `dataset_new/analysis_ready/writeups/` (ngoài Git). Phần lớn nhãn trong bảng v1 là **gợi ý từ khóa/quy tắc**, không phải nhãn người kiểm định. Bản mang tên v2 chỉ là **thử quy tắc**, chưa được nhóm chốt.

| Thư mục | Công việc | Tệp nên mở trước |
|---|---|---|
| [`du_lieu/`](du_lieu/) | Kiểm kê URL, chất lượng và tập ID ưu tiên. | [`quality_report.md`](du_lieu/quality_report.md), [`manifest.csv`](du_lieu/manifest.csv), [`priority_ids.csv`](du_lieu/priority_ids.csv). Có [`manual_sample.csv`](du_lieu/manual_sample.csv) (41 ca kiểm toán, **khác mẫu gán nhãn**). |
| [`phuong_phap/`](phuong_phap/) | Từ điển v0 của nhóm, quy tắc/giới hạn và so sánh bài báo. | [`pilot_method.md`](phuong_phap/pilot_method.md), [`keywords_reference.md`](phuong_phap/keywords_reference.md), [`so_sanh_loc_writeup_voi_bai_bao.md`](phuong_phap/so_sanh_loc_writeup_voi_bai_bao.md). |
| [`phan_loai/`](phan_loai/) | Kết quả toàn tập của v0, v1 và phép thử v2. | [`classified_all_v1_exploratory.md`](phan_loai/classified_all_v1_exploratory.md), [`classified_all_v1_exploratory.csv`](phan_loai/classified_all_v1_exploratory.csv), [`topic_percentages_v1_v2.md`](phan_loai/topic_percentages_v1_v2.md). `pilot_ka.csv`/`pilot_ku.csv` là v0; `classified_all_v2_exploratory.*` và `v2_percentages.csv` **chưa kiểm định**. |
| [`kiem_dinh/`](kiem_dinh/) | Phiếu rà độc lập, mẫu 60, mẫu 120/25 lịch sử và 17 ca đã trao đổi. | **Người rà hiện hành đọc [`blind_validation_100_guide.md`](kiem_dinh/blind_validation_100_guide.md) và điền [`blind_validation_100.csv`](kiem_dinh/blind_validation_100.csv) (100 case, 16/12/2026).** Các phiếu 25 và 120 v2 (`blind_validation_25.csv`, `blind_validation_reviewer_1.csv` / `_2.csv`) chỉ còn là lịch sử; 10 dòng đầu phiếu người 1 đã điền qua thảo luận (`assisted_review`), không phải nhãn mù độc lập và bị loại khỏi mẫu 100. Các tệp `review_predictions.csv`, `group_reviewed_cases.csv` không cho người rà xem trước. |
| [`g1/`](g1/) | Bảng/biểu đồ thăm dò theo năm và đối chiếu mô tả với bài báo. | [`README.md`](g1/README.md), [`g1_exploratory_v1.md`](g1/g1_exploratory_v1.md) và [`g1_doi_chieu_mo_ta_bai_bao.md`](g1/g1_doi_chieu_mo_ta_bai_bao.md). **Không suy tăng/giảm hai giai đoạn từ hai phép đo khác nhau.** |

## Cách làm việc tiếp theo

1. **Chất lượng dữ liệu:** đọc `du_lieu/quality_report.md` → đối chiếu từng ID ở `du_lieu/manifest.csv` và `du_lieu/priority_ids.csv`. Giữ nguyên dữ liệu tải về gốc; nếu thay tập 7.744 cần tạo phiên bản mới.
2. **Gán nhãn độc lập:** dùng **phiếu 100 case hiện hành** (`kiem_dinh/blind_validation_100.csv`) theo [`blind_validation_100_guide.md`](kiem_dinh/blind_validation_100_guide.md); không xem `phan_loai/` trước khi khóa phiếu. Rà bài thiếu toàn văn, ghi chất lượng; n=100 chỉ thăm dò tổng thể, không đủ precision/recall/F1 theo từng KU. Các bước tiếp theo sau khi khóa phiếu ở [`../ROADMAP_SAU_KIEM_DINH.md`](../ROADMAP_SAU_KIEM_DINH.md).
3. **Phân tích:** dùng `phan_loai/v1_percentages.csv` chỉ như thăm dò, tra `g1/` để đưa số theo năm lên slide. OSINT là kỹ năng `CTF_skill` riêng **ngoài 55 KU**, không ép gán KU cho bài thiếu chứng cứ.

**Chạy lại bảng không cần corpus** từ gốc repo: `python -B dataset_new/compare_reviewed_cases.py`, `python -B dataset_new/summarize_classifications.py v1`, `python -B dataset_new/summarize_classifications.py v2`, `python -B dataset_new/build_g1_exploratory.py`, `python -B dataset_new/build_g1_paper_reference.py`. Các bước kiểm toán/tải/phân loại toàn văn cần dữ liệu cục bộ hợp lệ; đừng chạy trên URL hay tệp thô như thể đã có lời giải đầy đủ.

**Lưu ý đường dẫn:** sau khi sắp xếp, các URL GitHub trực tiếp tới file ở **gốc `audit/`** không còn đúng; dùng README này và đường dẫn trong bảng trên. Không xóa hay sửa nội dung các bảng đã chốt; chỉ đổi vị trí và cập nhật mã/đường dẫn.

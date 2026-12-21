# Bản đồ `dataset_new/audit/`

**Chốt đầu vào hiện tại:** 7.744 ID ứng viên; 7.744 tệp dẫn xuất sạch được giữ ở `dataset_new/analysis_ready/writeups/` (ngoài Git). Phần lớn nhãn trong bảng v4 là **gợi ý từ khóa/quy tắc**, không phải nhãn người kiểm định. Các phiên bản cũ đã được lưu trữ ngoài repo; v4 là phiên bản hiện hành (từ 21/12/2026), không dùng kết quả cũ trong kết luận.

| Thư mục | Công việc | Tệp nên mở trước |
|---|---|---|
| [`du_lieu/`](du_lieu/) | Kiểm kê URL, chất lượng và tập ID ưu tiên. | [`quality_report.md`](du_lieu/quality_report.md), [`manifest.csv`](du_lieu/manifest.csv), [`priority_ids.csv`](du_lieu/priority_ids.csv). Có [`manual_sample.csv`](du_lieu/manual_sample.csv) (41 ca kiểm toán, **khác mẫu gán nhãn**). |
| [`phuong_phap/`](phuong_phap/) | Từ điển v0 của nhóm, quy tắc/giới hạn và so sánh bài báo. | [`pilot_method.md`](phuong_phap/pilot_method.md), [`keywords_reference.md`](phuong_phap/keywords_reference.md), [`so_sanh_loc_writeup_voi_bai_bao.md`](phuong_phap/so_sanh_loc_writeup_voi_bai_bao.md). |
| [`phan_loai/`](phan_loai/) | Kết quả toàn tập của v0, v4. | [`classified_all_v4.md`](phan_loai/classified_all_v4.md), [`classified_all_v4.csv`](phan_loai/classified_all_v4.csv), [`v4_percentages.csv`](phan_loai/v4_percentages.csv). `pilot_ka.csv`/`pilot_ku.csv` là v0. Bản thử v2 cũ đã lưu trữ ngoài repo. |
| [`kiem_dinh/`](kiem_dinh/) | G2 100 case tập phát triển (assisted review), tập mù mới 100 case (nhãn AI tham chiếu), mẫu lịch sử. | [`g2_assisted_100_summary.md`](kiem_dinh/g2_assisted_100_summary.md), [`g2_assisted_100_locked.csv`](kiem_dinh/g2_assisted_100_locked.csv), [`g2_assisted_100_comparison.csv`](kiem_dinh/g2_assisted_100_comparison.csv), [`v4_blind_100/v4_blind_100_ai_vs_v4_summary.md`](kiem_dinh/v4_blind_100/v4_blind_100_ai_vs_v4_summary.md). Các tệp `review_predictions.csv`, `group_reviewed_cases.csv` là lịch sử, không dùng làm nhãn chính thức. |
| [`g1/`](g1/) | Bảng/biểu đồ thăm dò theo năm và đối chiếu mô tả với bài báo. | [`README.md`](g1/README.md), [`g1_exploratory_v4.md`](g1/g1_exploratory_v4.md) và [`g1_doi_chieu_mo_ta_bai_bao.md`](g1/g1_doi_chieu_mo_ta_bai_bao.md). **Không suy tăng/giảm hai giai đoạn từ hai phép đo khác nhau.** |
| [`g3/`](g3/) | Thống kê tự động 34 bài Attack–Defense và ghi chú định tính 7 bài minh họa (không đại diện, không suy rộng). | [`g3_overview.md`](g3/g3_overview.md), [`g3_qualitative_notes.csv`](g3/g3_qualitative_notes.csv), [`g3_attack_defense_table.csv`](g3/g3_attack_defense_table.csv). |
| [`g4/`](g4/) | 3 phiếu kỹ năng thực hành minh họa (không đo hiệu quả học tập). | [`README.md`](g4/README.md), [`g4_skill_sheets.md`](g4/g4_skill_sheets.md). |

## Cách làm việc tiếp theo

1. **Chất lượng dữ liệu:** đọc `du_lieu/quality_report.md` → đối chiếu từng ID ở `du_lieu/manifest.csv` và `du_lieu/priority_ids.csv`. Giữ nguyên dữ liệu tải về gốc; nếu thay tập 7.744 cần tạo phiên bản mới.
2. **Đọc kết quả G2:** dùng `kiem_dinh/g2_assisted_100_summary.md` (in-sample) và `kiem_dinh/v4_blind_100/v4_blind_100_ai_vs_v4_summary.md` (nhãn AI tham chiếu, chưa qua người rà chốt); không gọi là kết quả chính thức, không suy rộng cho 7.744 bài.
3. **Phân tích:** dùng `phan_loai/v4_percentages.csv` chỉ như thăm dò, tra `g1/` để đưa số theo năm lên slide. OSINT được gộp vào Human Security / Social Engineering từ v4 (không tạo KU thứ 56), vẫn lưu `osint_signal` để truy vết. G3/G4: xem `g3/` và `g4/`.

**Chạy lại bảng không cần corpus** từ gốc repo: `python -B dataset_new/compare_reviewed_cases.py`, `python -B dataset_new/summarize_classifications.py v4`, `python -B dataset_new/build_g1_exploratory.py`, `python -B dataset_new/build_g1_paper_reference.py`. Các bước kiểm toán/tải/phân loại toàn văn cần dữ liệu cục bộ hợp lệ; đừng chạy trên URL hay tệp thô như thể đã có lời giải đầy đủ.

**Lưu ý đường dẫn:** sau khi sắp xếp, các URL GitHub trực tiếp tới file ở **gốc `audit/`** không còn đúng; dùng README này và đường dẫn trong bảng trên. Không xóa hay sửa nội dung các bảng đã chốt; chỉ đổi vị trí và cập nhật mã/đường dẫn.

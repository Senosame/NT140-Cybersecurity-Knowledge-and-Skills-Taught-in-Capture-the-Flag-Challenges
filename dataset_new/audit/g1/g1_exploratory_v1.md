# G1 — Bảng và biểu đồ theo năm (v1 THĂM DÒ, chưa kiểm định)

Phạm vi: **7.744 ID ứng viên 2021–2026** đã chốt làm đầu vào v1. Tính lại bằng `python -B dataset_new/build_g1_exploratory.py` từ ba tệp `manifest.csv`, `priority_ids.csv`, `v1_percentages.csv`. **Không dùng bản thử v2**. Tệp chi tiết tất cả **8 KA/55 KU × 6 năm**: [`g1_yearly_labels_v1.csv`](g1_yearly_labels_v1.csv); bảng độ phủ: [`g1_yearly_overview_v1.csv`](g1_yearly_overview_v1.csv).

## 1. Dữ liệu/độ phủ trước khi xem nhãn

| Năm sự kiện | URL xác định năm | Có văn bản (`ok`) | `no_full_text` | Ứng viên thô | Ưu tiên v1 | % ưu tiên / URL có năm | Có ≥1 KU v1 | % có KU / ưu tiên |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2021 | 6104 | 5270 | 814 | 3450 | 3450 | 56.52% | 1944 | 56.35% |
| 2022 | 2917 | 2313 | 602 | 1452 | 1450 | 49.71% | 781 | 53.86% |
| 2023 | 2239 | 1968 | 271 | 1413 | 1413 | 63.11% | 748 | 52.94% |
| 2024 | 1325 | 1106 | 218 | 794 | 794 | 59.92% | 419 | 52.77% |
| 2025 | 667 | 627 | 40 | 419 | 419 | 62.82% | 233 | 55.61% |
| 2026* | 611 | 552 | 59 | 218 | 218 | 35.68% | 129 | 59.17% |

**Không được đọc “% ưu tiên / URL có năm” là tỷ lệ toàn văn xác nhận.** `ok` chỉ là có chữ lưu được; ứng viên ưu tiên vẫn có thể là script, tóm tắt hoặc liên kết. `g1_yearly_overview_v1.csv` còn ghi bài ngắn, link-stub, HTTP lỗi và 2 ứng viên đã loại bằng tay (ở năm 2022). **18 lỗi chưa xác định năm** không vào bảng năm; **832 URL ngoài 2021–2026** không vào mẫu số ở đây. Tỷ lệ thiếu nội dung/lựa chọn corpus thay đổi theo năm.

## 2. % bài ưu tiên mang từng nhãn (đa nhãn, CHƯA KIỂM ĐỊNH)

Mỗi ô là `số bài ưu tiên trong năm mang nhãn / số bài ưu tiên năm đó × 100%`; **không** chia cho 11.836 tệp `ok` hay số bài được máy gán KU. Mỗi bài có thể mang nhiều nhãn nên các tỷ lệ **không cộng thành 100%**. Bảng chỉ trích một số nhãn để dễ đọc; xem CSV chi tiết cho đủ 8 KA/55 KU.

| Nhãn v1 | 2021 (n=3.450) | 2022 (n=1.450) | 2023 (n=1.413) | 2024 (n=794) | 2025 (n=419) | 2026* (n=218) |
|---|---:|---:|---:|---:|---:|---:|
| KA · Data Security | 36.87% | 32.48% | 30.57% | 33.00% | 37.95% | 37.16% |
| KA · Software Security | 12.96% | 15.03% | 13.16% | 13.85% | 17.66% | 16.97% |
| KA · Component Security | 15.71% | 16.14% | 15.07% | 12.47% | 9.07% | 8.72% |
| KU · Cryptography | 26.93% | 22.55% | 22.79% | 24.81% | 28.88% | 29.82% |
| KU · Component Reverse Engineering | 15.62% | 16.14% | 15.07% | 12.47% | 9.07% | 8.72% |
| KU · Implementation | 10.38% | 10.83% | 12.24% | 12.97% | 16.23% | 16.05% |
| KU · Digital Forensics | 8.70% | 8.69% | 8.35% | 10.08% | 7.64% | 8.26% |

### Biểu đồ có thể chèn vào slide (SVG)

![Biểu đồ thăm dò KA/KU theo năm; 2026 chưa trọn kỳ](g1_exploratory_v1.svg)

**Chú giải:** mỗi đường là **tỷ lệ bài mang nhãn trong bảng v1**, không phải tần suất thực đã kiểm định. Vùng xám và nét đứt ở **2026*** chỉ **kỳ quan sát chưa trọn**, không phải dự báo. Điểm năm có mẫu số khác nhau; thay đổi độ phủ văn bản và lỗi nhãn có thể làm đường dao động mà chủ đề thật không đổi. Bảng v1 chủ yếu là gợi ý máy nhưng có **17 ID nhóm đã trao đổi được ghi đè nhãn**, không phải tập chuẩn độc lập.

## 3. Diễn giải được phép dùng trong báo cáo

> Nhóm đã lập bảng mô tả tỷ lệ bài **được v1 gợi ý nhãn** theo năm sự kiện 2021–2026 và kiểm kê độ phủ đầu vào mỗi năm. Các tỷ lệ chỉ mô tả **bảng sàng lọc v1 trên corpus ưu tiên** (đa số nhãn tự động, 17 ID nhóm trao đổi); chưa có kiểm định nhãn độc lập và không chứng minh KA/KU tăng/giảm theo thời gian. Năm 2026 chưa đủ kỳ quan sát. Trước khi kết luận G1, cần rà chất lượng bài, đo bỏ sót/gán nhầm trên mẫu độc lập và xét mất dữ liệu khác nhau theo năm.

**Không so trực tiếp với bài báo 2012–2020:** bài báo đo tỷ trọng **lượt từ khóa chuẩn hóa**, nhóm tính **tỷ lệ bài được gợi ý nhãn** bằng từ điển/quy tắc khác; không có corpus toàn văn cũ hay bộ 1.623 từ khóa để áp dụng cùng pipeline. Bài báo chỉ là **mốc tham khảo mô tả**, không thể lấy chênh lệch hai % để tuyên bố xu hướng. **34 Attack-Defense** trong tập ưu tiên; biểu đồ gộp chủ yếu phản ánh Jeopardy.

## 4. Bước tiếp để G1 thành kết quả có căn cứ

1. Đóng băng manifest SHA-256 từng tệp sạch và rà một mẫu chất lượng theo năm/nhóm nguồn; ghi bài chỉ link, chỉ script và bài không đọc được.
2. Thay **9 bài đã thảo luận** trong phiếu mẫu 120 bằng bài mới cùng tầng; cho hai người gán nhãn độc lập cả bài v1 có và không có KU. Mẫu 120 phân tầng cân bằng **không đại diện tỷ lệ toàn tập**; không báo “đúng x/120” như độ chính xác của 7.744 bài.
3. Báo lỗi bỏ sót/gán nhầm theo năm và nhãn có đủ ca; chỉ sau đó quyết định xu hướng nào có thể trình bày với độ bất định. Nếu không có corpus cũ/cùng pipeline, G1 chỉ so hai giai đoạn **ở mức mô tả kèm giới hạn**.

Nguồn: [`manifest.csv`](../du_lieu/manifest.csv), [`priority_ids.csv`](../du_lieu/priority_ids.csv), [`v1_percentages.csv`](../phan_loai/v1_percentages.csv); [`quality_report.md`](../du_lieu/quality_report.md), [`classified_all_v1_exploratory.md`](../phan_loai/classified_all_v1_exploratory.md) và [`comparability_audit.md`](../../comparability_audit.md) giải thích giới hạn.

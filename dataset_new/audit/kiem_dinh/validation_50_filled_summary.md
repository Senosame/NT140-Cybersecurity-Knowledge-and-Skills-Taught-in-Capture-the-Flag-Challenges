# Tóm tắt đối chiếu 50 case đã điền — phiếu mù 100 case (19/12/2026)

**Trạng thái:** 50/100 dòng của `blind_validation_100.csv` đã được người rà điền (nhờ thiếu thời gian, dùng kết quả hiện có thay vì chờ đủ 100). **Đây là đối chiếu thăm dò nội bộ, không phải một phép đo độ chính xác chuẩn xác của toàn bộ 7.744 bài.**

## 1. Dữ liệu và giới hạn

- 50 case là **50 dòng đầu của phiếu 100 đã xáo thứ tự**: năm 2021: 23, 2022: 9, 2023: 12, 2024: 2, 2025: 4, 2026: 0; tất cả Jeopardy. Vì vậy đây **không phải mẫu đại diện theo tỷ lệ corpus**, không cho ước lượng toàn corpus.
- **Nguồn nhãn:** 50 nhãn KA/KU/OSINT do người rà tự điền trong `blind_validation_100.csv`. Để so sánh với v1, file đối chiếu chuẩn hóa cách viết (hoa/thường, dấu `/`, `;`, vài lỗi gõ như `Data security`, `Software Securtiy`, `System Aceess`) **không sửa nhãn gốc**.
- `text_quality` trong phiếu là văn bản tự do chưa chuẩn hóa. Khi tổng hợp tạm chia: **37 case `full_enough`** (có chữ "enough"), **10 `summary_or_link`** (summary/link/thiếu), **3 `unclear_or_script`** (chỉ script); tất cả 50 **chưa điền `evidence` và `notes`**.
- Không có nhãn tham chiếu vàng cho từng KU; các chỉ số dưới đây là **đồng thuận giữa v1 và nhãn người rà** dưới điều kiện đã nêu, không phải precision/recall chuẩn thống kê.

## 2. Kết quả đối chiếu v1

Đơn vị so sánh: **tập hợp KU tại cấp bài** (đa nhãn); TP = cả v1 và người cùng gán; FP = v1 gán nhưng người không gán; FN = người gán nhưng v1 không gán.

| Tập so sánh | n | Khớp đúng tập KU | TP | FP (v1 thêm) | FN (v1 bỏ sót) | Micro Precision | Micro Recall | Micro F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Tất cả 50 case đã điền** | 50 | **16 (32,0%)** | 18 | 19 | 34 | 0,486 | 0,346 | 0,404 |
| **Chỉ `full_enough`** | 37 | **13 (35,1%)** | 16 | 14 | 25 | 0,533 | 0,390 | 0,451 |

- Trên 50 case: người rà gán ít nhất 1 KU cho **41 case**; v1 gợi ý ít nhất 1 KU cho **28 case**.
- Trên 37 case `full_enough`: người rà **31 case có KU**, v1 **22 case có KU**, nhưng chỉ **13 case khớp đúng tập KU**.
- **KA khớp đúng:** 23/50 (toàn bộ), 20/37 (`full_enough`).
- **OSINT:** đồng thuận 44/50; người rà gán OSINT 7 case, v1 chỉ 1 case.

## 3. Nhóm lỗi nổi bật (trên 50 case)

| KU | Số case người rà gán | Số case v1 gán | Cùng đồng ý | Người có, v1 thiếu (FN) | V1 có, người không (FP) |
|---|---:|---:|---:|---:|---:|
| Implementation | 17 | 8 | 6 | **11** | 2 |
| Cryptography | 10 | 15 | 7 | 3 | **8** |
| Cryptanalysis | 9 | 3 | 1 | **8** | 2 |
| Digital Forensics | 7 | 1 | 0 | **7** | 1 |
| Component Reverse Engineering | 4 | 6 | 4 | 0 | 2 |
| Deployment and Maintenance | 2 | 0 | 0 | 2 | 0 |
| System Access | 2 | 0 | 0 | 2 | 0 |
| Design | 1 | 0 | 0 | 1 | 0 |
| Identity Management | 0 | 2 | 0 | 0 | 2 |
| Network Defense | 0 | 1 | 0 | 0 | 1 |
| System Control | 0 | 1 | 0 | 0 | 1 |

**Đọc nhanh:** v1 hiện **thiên về bỏ sót KU cấp Implementation, Cryptanalysis và Digital Forensics** (các case web/pwn/forensic thường bị trống hoặc gán sang KU khác), đồng thời **gán thừa Cryptography** (8 case v1-only) và một ít `Component Reverse Engineering` (2 case v1-only). Lưu ý case 17 (27643) và case 49 (29291) đã được bổ sung `Component Reverse Engineering` sau khi đối chiếu nội dung; số liệu trong bảng phản ánh trạng thái cập nhật này. Tuy nhiên nhãn người rà vẫn còn khác cách viết/khái niệm (ví dụ một số case dùng `Design`, dùng `Cryptography` cho chosen-plaintext, hoặc ghi CTF tag vào `CTF_skill`), nên cần thận trọng khi diễn giải.

## 4. File kèm và việc nên làm

- Dữ liệu gốc đã điền: `dataset_new/audit/kiem_dinh/blind_validation_100.csv` (50 dòng đầu có dữ liệu, 50 dòng sau còn trống).
- Bảng đối chiếu từng case: `dataset_new/audit/kiem_dinh/validation_50_filled_comparison.csv` (gồm nhãn gốc, nhãn chuẩn hóa, v1, FP/FN).
- Nếu dùng trong báo cáo/slide: ghi rõ **50/100 case, 37 case tạm xếp full_enough, không đại diện tỷ lệ năm, chưa có evidence/notes, nhãn chưa chuẩn hóa hết** → chỉ gọi là **đối chiếu thăm dò**, không gọi là precision/recall chính thức của v1.
- Muốn có kết luận chắc hơn: hoàn tất/chuẩn hóa 50 case còn lại, chuẩn hóa `text_quality` và điền evidence/notes, hoặc lấy mẫu mới cân theo năm cho đủ 100 case độc lập.

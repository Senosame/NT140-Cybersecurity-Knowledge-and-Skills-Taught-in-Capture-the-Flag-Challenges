# Tóm tắt đối chiếu 50 case đã điền — phiên bản v3 (20/12/2026)

**Trạng thái:** bộ **50 case** đã được người rà điền trong `blind_validation_100.csv`. **Đây là đối chiếu thăm dò nội bộ, không phải một phép đo độ chính xác chuẩn xác của toàn bộ 7.744 bài.** Ngày 20/12/2026, **v3 thay thế v1** làm phiên bản phân loại hiện hành; v1 và bảng đối chiếu v1 cũ được lưu trữ ngoài repo. Các số dưới đây là của **v3 tự động** (không áp dụng 17 nhãn nhóm đã rà của v1).

## 1. Dữ liệu và giới hạn

- Bộ 50 case: năm 2021: 23, 2022: 9, 2023: 12, 2024: 2, 2025: 4, 2026: 0; tất cả Jeopardy. Vì vậy đây **không phải mẫu đại diện theo tỷ lệ corpus**, không cho ước lượng toàn corpus.
- **Nguồn nhãn:** 50 nhãn KA/KU/OSINT do người rà tự điền trong `blind_validation_100.csv`; file đối chiếu chuẩn hóa cách viết (hoa/thường, dấu `/`, `;`, vài lỗi gõ) **không sửa nhãn gốc**.
- **Lưu ý quy ước OSINT:** nhãn người rà được điền theo quy ước cũ (OSINT ở cột `CTF_skill` riêng, không tự động thành KU). V3 đã **gộp OSINT vào Human Security / Social Engineering** theo quyết định chốt ngày 20/12/2026; vì vậy khi so sánh KU, case người rà ghi OSINT nhưng không ghi KU có thể bị tính là FP `Social Engineering` nếu v3 bật tín hiệu OSINT. Cột `v3_OSINT_signal` vẫn lưu tín hiệu OSINT để truy vết; đồng thuận tín hiệu OSINT là 44/50 (người rà 7 case, v3 1 case).
- `text_quality` trong phiếu là văn bản tự do chưa chuẩn hóa. Khi tổng hợp tạm chia: **37 case `full_enough`** (có chữ "enough"), **10 `summary_or_link`** (summary/link/thiếu), **3 `unclear_or_script`** (chỉ script); tất cả 50 **chưa điền `evidence` và `notes`**.
- Không có nhãn tham chiếu vàng cho từng KU; các chỉ số dưới đây là **đồng thuận giữa v3 và nhãn người rà** dưới điều kiện đã nêu, không phải precision/recall chuẩn thống kê. V3 được phát triển sau khi nhóm đã xem các nhóm lỗi của v1 trên cùng 50 case, nên đây **không phải tập tập kiểm định chính thức**; muốn kiểm chứng v3 cần một mẫu mù mới.

## 2. Kết quả đối chiếu v3

Đơn vị so sánh: **tập hợp KU tại cấp bài** (đa nhãn); TP = cả v3 và người cùng gán; FP = v3 gán nhưng người không gán; FN = người gán nhưng v3 không gán.

| Tập so sánh | n | Khớp đúng tập KU | TP | FP (v3 thêm) | FN (v3 bỏ sót) | Micro Precision | Micro Recall | Micro F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Tất cả 50 case đã điền** | 50 | **15 (30,0%)** | **18** | **23** | **34** | **0,439** | **0,346** | **0,387** |
| **Chỉ `full_enough`** | 37 | **12 (32,4%)** | **16** | **18** | **25** | **0,471** | **0,390** | **0,427** |

- Trên 50 case: người rà gán ít nhất 1 KU cho **41 case**; v3 gợi ý ít nhất 1 KU cho **29 case**.
- Trên 37 case `full_enough`: người rà **31 case có KU**, v3 **23 case có KU**, nhưng chỉ **12 case khớp đúng tập KU**.
- **KA khớp đúng:** 22/50 (toàn bộ), 19/37 (`full_enough`).
- **OSINT:** đồng thuận tín hiệu 44/50; người rà gán 7 case, v3 bật tín hiệu 1 case. Do v3 đã gộp OSINT vào `Social Engineering`, cần lưu ý quy ước cũ/mới khi đọc FP Human Security.

## 3. Nhóm lỗi nổi bật của v3 (trên 50 case)

| KU | Số case người rà gán | Số case v3 gán | Cùng đồng ý | Người có, v3 thiếu (FN) | V3 có, người không (FP) |
|---|---:|---:|---:|---:|---:|
| Implementation | 17 | 8 | 6 | **11** | 2 |
| Cryptography | 10 | 15 | 7 | 3 | **8** |
| Cryptanalysis | 9 | 3 | 1 | **8** | 2 |
| Digital Forensics | 7 | 1 | 0 | **7** | 1 |
| Identity Management | 0 | 3 | 0 | 0 | **3** |
| Distributed Systems Architecture | 0 | 2 | 0 | 0 | **2** |
| Component Reverse Engineering | 4 | 5 | 4 | 0 | 1 |
| Deployment and Maintenance | 2 | 0 | 0 | 2 | 0 |
| System Access | 2 | 0 | 0 | 2 | 0 |
| Design | 1 | 0 | 0 | 1 | 0 |
| Network Defense | 0 | 1 | 0 | 0 | 1 |
| Social Engineering | 0 | 1 | 0 | 0 | 1 |
| System Control | 0 | 1 | 0 | 0 | 1 |
| Systems Administration | 0 | 1 | 0 | 0 | 1 |

**Đọc nhanh:** v3 vẫn **bỏ sót nhiều KU cấp Implementation, Cryptanalysis và Digital Forensics** (các case web/pwn/forensic thường bị trống hoặc gán sang KU khác) và **gán thừa Cryptography** (8 case v3-only). So với v1, v3 giảm được một phần FP `Component Reverse Engineering` (từ 2 xuống 1) nhưng tăng FP ở một số KU mới (`Identity Management` 3, `Distributed Systems Architecture` 2) và một case `Social Engineering` do quy ước OSINT cũ/mới. Vì vậy **không gọi v3 là đã đúng hoàn toàn**; đây vẫn là bộ quy tắc thăm dò cần rà thủ công.

## 4. File kèm và việc nên làm

- Dữ liệu gốc đã điền: `dataset_new/audit/kiem_dinh/blind_validation_100.csv` (50 dòng đầu có dữ liệu, 50 dòng sau còn trống).
- Bảng đối chiếu từng case: `dataset_new/audit/kiem_dinh/validation_50_filled_comparison.csv` (gồm nhãn người rà, v3, FP/FN, `v3_OSINT_signal`).
- Nhãn v3 toàn tập: `dataset_new/audit/phan_loai/classified_all_v3_exploratory.csv`.
- Bản v1 cũ (phân loại, bảng đối chiếu 50 case cũ) đã được lưu trữ ngoài repo, không dùng trong kết luận hiện hành.
- Nếu dùng trong báo cáo/slide: ghi rõ **50 case, 37 case tạm xếp `full_enough`, không đại diện tỷ lệ năm, chưa có `evidence`/`notes`, v3 chưa được kiểm định chính thức** → chỉ gọi là **đối chiếu thăm dò**.

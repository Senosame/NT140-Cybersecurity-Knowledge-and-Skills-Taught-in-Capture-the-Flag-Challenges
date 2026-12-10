# G1 — Đối chiếu MÔ TẢ hai giai đoạn (KHÔNG phải cùng phép đo)

**Sử dụng trên slide:** đặt hai bảng **cạnh nhau, tách biệt**; dùng [hình SVG](g1_doi_chieu_mo_ta_bai_bao.svg) nếu cần bố cục một trang. **Không nối hai giai đoạn thành một đường**, không tính chênh lệch hai %, không nói “đã tăng/giảm”.

| Nội dung | Bài báo gốc | Nhóm 9 (v1 thăm dò) |
|---|---|---|
| Thời gian | Sự kiện **2012–09/10/2020** | Sự kiện **2021–2026*** |
| Đầu vào | **15.963 write-up** tác giả phân tích | **7.744 tệp ứng viên ưu tiên**; chưa xác nhận thủ công toàn văn |
| Phép đo | **Tỷ trọng lượt khớp từ khóa chuẩn hóa trong từng bài**, bằng **1.623 từ khóa** của tác giả | **Tỷ lệ bài ưu tiên mang nhãn v1**, từ điển **254 từ/cụm từ** của nhóm + quy tắc; đa nhãn |
| Bài có tín hiệu chủ đề | **8.688** bài có ≥1 từ khóa | **4.254** bài có ≥1 KU v1 (phần lớn gợi ý tự động, 17 ID nhóm trao đổi) |

### KA nổi bật theo *phép đo riêng* của mỗi bên

| Bài báo: tỷ trọng từ khóa chuẩn hóa (Hình 7) | Nhóm: % bài mang KA / 7.744 (v1) |
|---|---|
| Data Security — **27.56%** | Data Security — **34.57%** (2677 bài) |
| Connection Security — **19.72%** | Component Security — **14.79%** (1145 bài) |
| System Security — **12.71%** | Software Security — **13.84%** (1072 bài) |

**KU Cryptography:** bài báo **14.9%** (tỷ trọng lượt khớp từ khóa, Bảng 3); nhóm **25.32%** (**1.961/7.744 bài có nhãn v1**). **Không lấy hiệu hai tỷ lệ này làm mức tăng** vì mẫu số/đơn vị đo và bộ từ khóa khác nhau.

### Câu có thể nói khi báo cáo

> “Nhóm phân tích trên **7.744 ứng viên** thu thập được giai đoạn **2021–2026** và đặt kết quả gợi ý v1 bên cạnh số liệu bài báo 2012–2020 **để tham khảo về cách biểu hiện chủ đề**. Mỗi bên dùng dữ liệu và phép đo riêng; hiện chưa có nhãn tập mới được kiểm định độc lập, cũng không có toàn văn/từ điển cũ để chạy cùng pipeline. Vì thế nhóm **chưa kết luận** chủ đề nào tăng hay giảm giữa hai giai đoạn.”

**Ghi chú bắt buộc:** `*` năm 2026 chưa trọn kỳ; nhóm chỉ có **34 Attack-Defense** trong tập ưu tiên. Nhãn v1 cho phép nhiều KU/KA, có các quy ước CTF mở rộng (ví dụ encoding→Cryptography), chưa biết precision/recall. Thứ hạng trong từng bảng chỉ mô tả **đầu ra của phép đo đó**; không suy diễn chênh lệch thứ hạng là bằng chứng xu hướng thực. Các tỷ lệ năm 2021–2026 và độ phủ đầu vào ở [`g1_exploratory_v1.md`](g1_exploratory_v1.md).

**Nguồn:** Švábenský và cộng sự (2020), `2101.01421.pdf`, §4.1–4.3, §5.1, Hình 7, Bảng 3 và §5.4; [`v1_percentages.csv`](../phan_loai/v1_percentages.csv), [`priority_ids.csv`](../du_lieu/priority_ids.csv), [`classified_all_v1_exploratory.md`](../phan_loai/classified_all_v1_exploratory.md), [`comparability_audit.md`](../../comparability_audit.md). **Số của bài báo được chép từ bản công bố; mã này không tính lại được kết quả giai đoạn cũ.**

# BÁO CÁO TỔNG HỢP DỰ ÁN NT140 (v4 — 21/12/2026)

> **Ghi chú hợp nhất:** bản báo cáo tổng hợp dài trước đây đã được lưu trữ ngoài repo khi chuyển sang phiên bản phân loại v4. Nội dung hiện hành được trình bày đầy đủ tại [`BAO_CAO_DU_AN.md`](BAO_CAO_DU_AN.md) (báo cáo dự án để làm slide) và [`NT140.md`](NT140.md) (báo cáo chi tiết phương pháp, bảng số liệu, giới hạn). Tệp này giữ phần tóm tắt điều hành ngắn để tránh trùng lặp số liệu.

**Nhóm 9 — NT140.R12.ANTT** · GVHD: Nghi Hoàng Khoa
**Bài báo nền tảng:** Švábenský, Čeleda, Vykopal, Brišáková (2020), *Cybersecurity Knowledge and Skills Taught in Capture the Flag Challenges*, DOI 10.1016/j.cose.2020.102154.

## Tóm tắt điều hành

Đồ án xây dựng quy trình có thể kiểm toán để thu thập, làm sạch và phân loại write-up CTF 2021–2026 theo **8 KA/55 KU CSEC2017**, đồng thời tái hiện bài báo 2012–2020 để có mốc đối chiếu. Trên **7.744 tệp dẫn xuất** (từ 14.713 URL), bộ phân loại hiện hành **v4** (`team_rules_v4_2026-12-21`) gợi ý ít nhất một KU cho **5.248 bài (67,77%)** — đây là **độ phủ gợi ý, không phải độ đúng**.

- **G2 — tập phát triển 100 case (assisted review):** v4 khớp đúng tập KU **96/100 (96,0%)** in-sample; 83 `full_enough`: **80/83 (96,4%)**. Đây là kết quả trên chính tập đã dùng để điều chỉnh quy tắc, không phải kết quả chính thức.
- **G1:** bảng/biểu đồ v4 thăm dò theo năm (5.248/7.744 bài có ≥1 KU); không kết luận tăng/giảm 2012–2020 vs 2021–2026.
- **G3 — Audit v4 trên 34 bài Attack–Defense:** Trên cùng 34 bài, v4 và AI khớp toàn bộ tập KU ở **7/34** bài (4 bài cùng trống), tập KA ở **11/34** bài. Nhãn AI chưa qua người rà chốt; chỉ dùng để chẩn đoán sai khác, không đo độ chính xác chính thức. Chỉ AI: `Deployment and Maintenance` 15, `Implementation` 12, `Cryptanalysis` 7. Chỉ v4: `Cryptography` 5, `Network Defense` 4.
- **V5 sau audit:** nhận diện bản vá, sửa lỗi và cấu hình triển khai; siết `Network Defense` và `Systems Administration`; xét tra cứu công khai `teams.json` trước khi lọc URL. Trên 34 bài G3, số cặp (ID, KU) chung với AI từ 35 lên 52, chỉ luật từ 16 xuống 11, chỉ AI từ 55 xuống 38. Khớp tập KA từ 11/34 lên 17/34; khớp trọn tập KU vẫn 7/34 (4 cùng trống). V5 được xây dựng sau khi xem G3 nên đây là đối chiếu in-sample với nhãn AI chưa qua người rà chốt. [Đối chiếu v4/v5](dataset_new/audit/phan_loai/v5_comparison.md).
- **G4:** 3 phiếu kỹ năng minh họa (`37971`, `38238`, `40450`) phân biệt kiến thức nền với thao tác/kỹ năng quan sát được.
- **Tái hiện 2012–2020:** log ghi 14.383 write-up/1.162 từ khóa; thiếu danh sách ID, snapshot từ điển, mã làm sạch/môi trường trong repo; không gọi là chạy lại đúng pipeline gốc.

## Ba câu chốt bắt buộc khi trình bày

1. **67,77% là độ phủ gợi ý của v4, không phải độ đúng.**
2. **Kết quả G2 96/100 là in-sample trên tập phát triển; không phải kết quả chính thức.**
3. **Không kết luận chủ đề KA/KU tăng/giảm so với giai đoạn 2012–2020; không suy rộng 100 case cho 7.744 bài.**

Chi tiết đầy đủ, bảng số liệu, giới hạn và đường dẫn tệp: [`BAO_CAO_DU_AN.md`](BAO_CAO_DU_AN.md), [`NT140.md`](NT140.md).

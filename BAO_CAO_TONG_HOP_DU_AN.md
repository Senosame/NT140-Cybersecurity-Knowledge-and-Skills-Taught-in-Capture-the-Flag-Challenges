# BÁO CÁO TỔNG HỢP DỰ ÁN NT140 (v4 — 21/12/2026)

> **Ghi chú hợp nhất:** bản báo cáo tổng hợp dài trước đây đã được lưu trữ ngoài repo khi chuyển sang phiên bản phân loại v4. Nội dung hiện hành được trình bày đầy đủ tại [`BAO_CAO_DU_AN.md`](BAO_CAO_DU_AN.md) (báo cáo dự án để làm slide) và [`NT140.md`](NT140.md) (báo cáo chi tiết phương pháp, bảng số liệu, giới hạn). Tệp này giữ phần tóm tắt điều hành ngắn để tránh trùng lặp số liệu.

**Nhóm 9 — NT140.R12.ANTT** · GVHD: Nghi Hoàng Khoa
**Bài báo nền tảng:** Švábenský, Čeleda, Vykopal, Brišáková (2020), *Cybersecurity Knowledge and Skills Taught in Capture the Flag Challenges*, DOI 10.1016/j.cose.2020.102154.

## Tóm tắt điều hành

Đồ án xây dựng quy trình có thể kiểm toán để thu thập, làm sạch và phân loại write-up CTF 2021–2026 theo **8 KA/55 KU CSEC2017**, đồng thời tái hiện bài báo 2012–2020 để có mốc đối chiếu. Trên **7.744 tệp dẫn xuất** (từ 14.713 URL), bộ phân loại hiện hành **v4** (`team_rules_v4_2026-12-21`) gợi ý ít nhất một KU cho **5.248 bài (67,77%)** — đây là **độ phủ gợi ý, không phải độ đúng**.

- **G2 — tập phát triển 100 case (assisted review):** v4 khớp đúng tập KU **96/100 (96,0%)** in-sample; 83 `full_enough`: **80/83 (96,4%)**. Đây là kết quả trên chính tập đã dùng để điều chỉnh quy tắc, không phải kết quả chính thức.
- **Tập mù mới 100 case (v4 khóa trước khi rút mẫu; seed `14120261221`; 100/100 Jeopardy):** so với **nhãn AI tham chiếu** (AI rà 10 batch, chưa qua người rà chốt), v4 đạt **36/100 (36,0%)** khớp đúng tập KU, **44/100 (44,0%)** khớp đúng tập KA; **75/100 (75,0%)** nếu chấp nhận lệch 1 KU. TP/FP/FN 55/29/71; micro P/R/F1 0,655/0,437/0,524. Đây là đối chiếu thăm dò v4 ↔ AI, không phải kết quả chính thức.
- **G1:** bảng/biểu đồ v4 thăm dò theo năm (5.248/7.744 bài có ≥1 KU); không kết luận tăng/giảm 2012–2020 vs 2021–2026.
- **G3:** 34 Attack–Defense/14 sự kiện; thống kê tự động v4 25/34 có ≥1 KU; 7 ghi chú định tính minh họa, chỉ mô tả.
- **G4:** 3 phiếu kỹ năng minh họa (`37971`, `38238`, `40450`) phân biệt kiến thức nền với thao tác/kỹ năng quan sát được.
- **Tái hiện 2012–2020:** log ghi 14.383 write-up/1.162 từ khóa; thiếu danh sách ID, snapshot từ điển, mã làm sạch/môi trường trong repo; không gọi là chạy lại đúng pipeline gốc.

## Ba câu chốt bắt buộc khi trình bày

1. **67,77% là độ phủ gợi ý của v4, không phải độ đúng.**
2. **Kết quả G2 96/100 là in-sample; tập mù mới 36,0%/75,0% so với nhãn AI chưa qua người rà chốt, không phải kết quả chính thức.**
3. **Không kết luận chủ đề KA/KU tăng/giảm so với giai đoạn 2012–2020; không suy rộng 100 case cho 7.744 bài.**

Chi tiết đầy đủ, bảng số liệu, giới hạn và đường dẫn tệp: [`BAO_CAO_DU_AN.md`](BAO_CAO_DU_AN.md), [`NT140.md`](NT140.md).

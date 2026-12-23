# BÁO CÁO TỔNG HỢP DỰ ÁN NT140

**Nhóm 9 — NT140.R12.ANTT** · GVHD: Nghi Hoàng Khoa  
**Bài báo nền tảng:** Švábenský, Čeleda, Vykopal, Brišáková (2020), *Cybersecurity Knowledge and Skills Taught in Capture the Flag Challenges*, DOI 10.1016/j.cose.2020.102154  
**Ngày cập nhật:** 23/12/2026  
**Phiên bản phân loại chốt:** v11 (`team_rules_v11_2026-12-22`, 122 luật ngữ cảnh)

## Tóm tắt điều hành

Đồ án xây dựng quy trình có thể kiểm toán để thu thập, làm sạch và phân loại write-up CTF 2021–2026 theo **8 Knowledge Area (KA) / 55 Knowledge Unit (KU)** của CSEC2017, đồng thời tái hiện có giới hạn giai đoạn 2012–2020 từ log của bài báo.

- **Dữ liệu:** 14.713 URL đã xử lý → 11.836 tệp có văn bản (`ok`) → **7.744 tệp dẫn xuất ưu tiên** (7.710 Jeopardy / 34 Attack–Defense; 624 sự kiện). Có manifest SHA-256; 141 tệp trùng nội dung; toàn văn chỉ lưu local, không đưa lên Git.
- **Phương pháp:** từ điển nền 254 từ/cụm từ + **122 luật ngữ cảnh v11**; hỗ trợ đa nhãn KU; KA suy từ KU; OSINT gộp vào Human Security / Social Engineering kèm cờ `osint_signal`; 32 test hồi quy đạt.
- **Kết quả chốt trên 100 ID cuối đã khóa:** khớp trọn tập KU **34/100** (trên 93 bài có ≥1 nhãn KU: **28/93 = 30,1%**; riêng 82 bài `full_enough`: **25/82**); khớp trọn tập KA 46/100; TP/FP/FN **71/28/69**; micro P/R/F1 **0,7172 / 0,5071 / 0,5941**; OSINT đồng thuận 92/100. **0/100 ID đổi nhãn** giữa v9, v10 và v11.
- **Ba tập phát triển (in-sample):** G2 97/100 khớp trọn KU (85/88 bài có nhãn), G3 30/34 (26/30 bài có nhãn), tập chẩn đoán cũ 74/100 (62/88 bài có nhãn).
- **Quét mô tả v11 toàn corpus:** 5.464/7.744 bài (70,56%) có ≥1 KU; 444 bài có tín hiệu OSINT.

## Trạng thái nhãn tham chiếu

- G2 là **assisted review**: LLM gợi ý, người rà chốt (`assisted_review_2026-12-20`).
- G3, tập chẩn đoán cũ, 100 ID cuối và toàn bộ kết quả quét v11 là **nhãn/đầu ra thăm dò**, tham chiếu hiện là **nhãn AI rà soát toàn bộ, chưa qua người rà chốt** (`ai_full_review_not_human_verified`).
- Các số 34/100, 59,41% hay 70,56% **không phải độ chính xác chính thức**; chưa suy rộng cho 7.744 bài và chưa kết luận xu hướng 2012–2020 so với 2021–2026.

## Ba câu chốt bắt buộc

1. **70,56% là độ phủ gợi ý của v11**, không phải độ đúng; các tỷ lệ nhãn là kết quả sàng lọc tự động thăm dò.
2. **97/100 của G2 là in-sample** vì G2 đã được dùng điều chỉnh luật v4–v11; G3 và tập chẩn đoán cũ cũng là dữ liệu phát triển.
3. **100 ID cuối là tập đánh giá đã khóa**, nhưng nhãn tham chiếu mới là nhãn AI chưa qua người rà chốt; kết quả chỉ là đối chiếu thăm dò, không phải kiểm định chính thức.

## Tệp báo cáo chính

- [`BAO_CAO_DU_AN.md`](BAO_CAO_DU_AN.md) — báo cáo dự án tổng hợp cho slide/thuyết trình.
- [`NT140.md`](NT140.md) — báo cáo chi tiết phương pháp, kết quả, giới hạn.
- [`BAO_CAO_TAI_HIEN_2012_2020.md`](BAO_CAO_TAI_HIEN_2012_2020.md) — báo cáo tái hiện giai đoạn cũ.
- [`dataset_new/audit/CHOT_DU_AN.md`](dataset_new/audit/CHOT_DU_AN.md) — hồ sơ chốt dự án và bài học từ các tập phát triển.
- [`dataset_new/audit/KET_QUA_BENCHMARK_100_ID_CUOI.md`](dataset_new/audit/KET_QUA_BENCHMARK_100_ID_CUOI.md) — kết quả v11 trên 100 ID cuối.
- [`SLIDE_CHOT_NT140.md`](SLIDE_CHOT_NT140.md) — nội dung Markdown cho slide trình bày.

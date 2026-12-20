# Flow đồ án NT140 — từ tái hiện đến phân tích kết quả

**Cập nhật:** 20/12/2026. **Phạm vi:** phân tích write-up CTF theo CSEC2017 (8 KA/55 KU). Tài liệu mô tả **luồng công việc thực tế** của đồ án: đầu vào → xử lý → kiểm định → sản phẩm, kèm trạng thái hiện tại và các giới hạn không được vượt.

## 1. Sơ đồ tổng thể

```mermaid
flowchart TD
    A["Giai đoạn 1 — Tái hiện bài báo 2012–2020<br/>15.963 URL gốc · mã analyzer gốc · từ điển 1.623 từ không có trong repo"]
    B["Giai đoạn 2 — Dataset mới 2021–2026<br/>14.713 URL → 11.836 tệp có chữ (ok) → 7.744 tệp dẫn xuất<br/>7.710 Jeopardy · 34 Attack-Defense · 624 sự kiện"]
    C["Khóa phiên bản<br/>corpus_sha256_manifest_v1.csv<br/>SHA-256 từng tệp · 7.603 hash khác nhau · 141 tệp trùng"]
    D["Phương pháp phân loại<br/>CSEC2017 8 KA/55 KU + định nghĩa<br/>Từ điển v0 (254 từ) → quy tắc v3 đa KU + OSINT→Human Security/Social Engineering<br/>bản thử v2 cũ đã bỏ khỏi repo, không dùng kết luận"]
    E["G2 — Mẫu 100 case mới<br/>seed 14020261221 · 7.370 ID đủ điều kiện<br/>LLM gợi ý nhãn theo rubric · người rà chốt<br/>assisted_review_2026-12-20"]
    F["Đối chiếu v3 với 100 nhãn người rà chốt (assisted review)<br/>Tất cả 100: khớp đúng tập KU 27/100 (27,0%)<br/>83 case full_enough: 21/83 (25,3%), TP/FP/FN 54/32/75"]
    G["Phân tích & sản phẩm cuối<br/>Báo cáo · slide · biểu đồ G1 thăm dò · giới hạn<br/>Hoàn thiện G4 (nếu còn thời gian)"]
    A -->|"Bàn giao artifact + bảng đối chiếu RQ1–RQ3"| G
    B --> C --> D --> E --> F --> G
    A -. "Mốc tham khảo mô tả, không trộn hai phép đo" .-> G
```

## 2. Luồng chi tiết theo bước

| Bước | Đầu vào | Xử lý chính | Đầu ra / file | Trạng thái |
|---:|---|---|---|---|
| **0** | Bài báo Švábenský et al. (2020), repo gốc | Xác định phạm vi, RQ1–RQ3, dữ liệu và giới hạn của bài báo | `NT140.md` §1–§4; `dataset/README.md` | Đã có |
| **1** | 15.963 URL tập cũ, mã analyzer, từ điển tái hiện (nếu có từ bạn cùng nhóm) | Chạy/tổng hợp tái hiện 2012–2020; đối chiếu RQ1–RQ3 với bài gốc; ghi rõ khác biệt (bài gốc 15.963 bài/1.623 từ; bộ từ điển và toàn văn gốc không công bố) | Hồ sơ tái hiện + bảng **bài báo vs tái hiện** | Đã có log + báo cáo tái hiện; còn thiếu danh sách ID, bộ từ khóa, mã làm sạch và môi trường chạy; không trộn với số liệu mới |
| **2** | CTFtime, URL write-up; ngưỡng ID ≥25000; metadata sự kiện | Tải `ok`/`no_full_text`/404/ngoài năm; lưu metadata + hash; tách bản gốc và bản dẫn xuất | 14.713 URL → **11.836 tệp có chữ**; 2.004 không lấy được; 832 ngoài khoảng năm; 41 HTTP 404 | Đã có |
| **3** | 11.836 tệp tải về | Phát hiện `ctftimecanary` ở 11.782/11.836 tệp, bỏ trong bản dẫn xuất; lọc độ dài/nội dung; kiểm toán chất lượng | **7.744 tệp dẫn xuất ứng viên** (`analysis_ready/writeups/`), bản gốc giữ nguyên; chất lượng ghi ở `audit/du_lieu/quality_report.md` | Đã chốt v1; **không push toàn văn lên Git** |
| **4** | 7.744 tệp dẫn xuất | Băm SHA-256 từng tệp, đối chiếu ID/năm/thể thức/đường dẫn | `audit/du_lieu/corpus_sha256_manifest_v1.csv` (7.603 hash khác nhau, **141 tệp trùng nội dung**); script `build_corpus_manifest.py` | Đã hoàn tất; giữ v1 cố định |
| **5** | CSEC2017 + 7.744 tệp + từ điển v0 254 từ/cụm từ | Định nghĩa KA/KU; dò từ v0 (2.906/7.744 bài khớp); bổ sung quy tắc ngữ cảnh/đa KU/OSINT→Human Security/Social Engineering → v3 (4.594/7.744 bài có ≥1 KU gợi ý = **59,32% độ phủ**); v1 cũ đã lưu trữ, v2 chỉ là thử thêm quy tắc | `KA_KU_DEFINITIONS.md`, `KA_KU_REVIEW_GUIDE.md`, `keywords_reference.md`, `classified_all_v3_exploratory.csv`, `v3_percentages.csv` | Đã có bản thăm dò; **59,32% là độ phủ, không phải độ đúng** |
| **6** | 7.744 ID v1; loại các mẫu/ID đã dùng | Chọn mẫu G2 **100 case mới**: seed `14020261221`, phân bổ năm 45/19/18/10/5/3 từ 7.370 ID đủ điều kiện (loại 374 ID trong corpus); cả 100 Jeopardy | `audit/kiem_dinh/g2_assisted_100_locked.csv`; bảng gợi ý/khóa trong `g2_assisted_100_*` | Đã tạo mẫu và khóa phiếu |
| **7** | 100 case + văn bản cục bộ + rubric 8 KA/55 KU | LLM đọc văn bản + rubric, gợi ý `text_quality`, KA, KU, `osint_signal`, `notes`, `evidence`; **người rà kiểm tra và chốt nhãn cuối**; mọi case gắn `assisted_review_2026-12-20` | `g2_assisted_100_locked.csv` (100 dòng, đã khóa), `g2_assisted_100_lock.txt` (SHA-256 `bca873e8...14f0d`) | Đã hoàn tất; là **assisted review**, không phải kiểm định chính thức |
| **8** | 100 nhãn người rà chốt + nhãn v3 | Chuẩn hóa cách viết (hoa/thường, `/`→`;`, lỗi gõ), so sánh tập KU cấp bài (đa nhãn), đếm TP/FP/FN và OSINT | `audit/kiem_dinh/g2_assisted_100_summary.md`, `g2_assisted_100_comparison.csv` | Đã hoàn tất đối chiếu **thăm dò có hỗ trợ AI**; không phải precision/recall chính thức |
| **9** | Kết quả bước 1, 5, 8 | Phân tích 3 mạch: (a) bài báo vs tái hiện; (b) dataset mới vs mốc tham khảo — **chỉ mô tả**; (c) nội bộ v3, năm, thể thức, chất lượng | `NT140.md` §5–§6, biểu đồ `audit/g1/`, báo cáo tóm tắt G2 100 case | Đã có bản thăm dò; chưa kết luận xu hướng 2012–2020 vs 2021–2026 |
| **10** | Tất cả artifact trên | Đóng gói báo cáo, slide, hướng dẫn demo, checklist tái chạy; rà bản quyền và giới hạn | `NT140.md`, `README.md`, `KE_HOACH_DU_AN.md`, `HUONG_DAN_DEMO.md`, slide | Đã đồng bộ kết quả v3/G2 100 case vào báo cáo và slide |

## 3. Kết quả kiểm định hiện có (G2 — assisted review 100 case mới)

| Tập so sánh | n | Khớp đúng tập KU | Khớp đúng tập KA | TP / FP / FN | Micro P / R / F1 |
|---|---:|---:|---:|---:|---:|
| Tất cả 100 case mới | 100 | **27 (27,0%)** | 38 (38,0%) | 55 / 39 / 82 | 0,585 / 0,401 / 0,476 |
| Chỉ 83 case `full_enough` | 83 | **21 (25,3%)** | 31 (37,3%) | 54 / 32 / 75 | 0,628 / 0,419 / 0,502 |

- Người rà chốt có ≥1 KU: **88/100**; v3 gợi ý ≥1 KU: **60/100**.
- Chất lượng văn bản: **83 `full_enough`**, 8 `summary_or_link`, 7 `unclear`, 2 `unreadable_or_blocked`; OSINT signal đồng thuận 93/100.
- **Lỗi nổi bật:** v3 bỏ sót `Implementation` (FN 36), `System Access` (11), `Cryptanalysis` (9), `Social Engineering` (6), `Digital Forensics` (5); gán thừa `Cryptography` (FP 10), `Data Integrity and Authentication` (7), `Network Services` (5), `Component Reverse Engineering` (3), `Analysis and Testing` (3), `Network Defense` (3).

**Giới hạn phải ghi kèm:** đây là **assisted review** (LLM gợi ý, người rà chốt), không phải kết quả kiểm định chính thức; `n=100` chỉ cho ước lượng thăm dò (sai số worst-case 95% khoảng ±10 điểm % cho một tỷ lệ chung); không đủ mẫu cho precision/recall/F1 tin cậy theo từng KU; không kết luận theo năm (2025–2026 chỉ 5/3 case); nhãn cuối có thể chịu ảnh hưởng của gợi ý LLM; không suy rộng cho 7.744 bài.

## 4. Ba mạch so sánh của đồ án (không được trộn)

| Mạch | Dữ liệu | Kết luận được phép |
|---|---|---|
| **A. Bài báo vs tái hiện** | Hai khung 2012–2020, cùng hướng RQ1–RQ3 nhưng có thể khác từ điển/mẫu/cách đếm | Đánh giá mức tương đồng/khác biệt của tái hiện; ghi rõ phần chưa kiểm chứng |
| **B. Dataset mới 2021–2026 vs bài báo/tái hiện** | 7.744 ứng viên & v3 thăm dò vs số công bố 2012–2020 | **Chỉ đối chiếu mô tả có giới hạn**; hai bên khác corpus, từ điển, đơn vị đo (tỷ lệ bài mang nhãn vs tỷ trọng lượt từ khóa chuẩn hóa). **Không** kết luận tăng/giảm sau 2020 nếu không có toàn văn kỳ cũ + cùng pipeline |
| **C. Nội bộ tập mới** | v0/v3, 100 case mới (assisted review), năm/thể thức, chất lượng văn bản | Đánh giá độ phủ, lỗi gán thêm/bỏ sót, giới hạn phương pháp; Attack-Defense chỉ mô tả (34 bài); G4 làm phiếu kỹ năng minh họa nếu còn thời gian |

## 5. Cửa kiểm soát (gate) trước khi chốt

- [ ] **Gate 1 (tái hiện):** có artifact/log/bảng bài báo vs tái hiện; phần không kiểm chứng lại được đánh dấu rõ.
- [ ] **Gate 2 (dữ liệu):** giữ nguyên corpus v1 + manifest SHA-256; không push văn bản write-up; mọi thay đổi sau này tạo phiên bản corpus mới.
- [ ] **Gate 3 (phương pháp):** tách nhãn tự động v3 (17 nhãn nhóm là lịch sử v1, không áp dụng), nhãn người rà chốt của G2 100 case (assisted review); OSINT→Human Security/Social Engineering; không ép KU cho bài thiếu chứng cứ.
- [ ] **Gate 4 (kết luận):** mọi số liệu có mẫu số, ngày chốt, nguồn; không gọi 59,32% là độ đúng; không kết luận xu hướng hai giai đoạn; ghi rõ giới hạn G2 100 case (assisted review).
- [ ] **Gate 5 (đóng gói):** báo cáo, slide, demo, file dẫn chứng khớp nhau; liên kết không gãy.

## 6. Việc còn lại (ưu tiên)

1. **P0:** đưa kết quả v3/G2 100 case vào slide/thuyết trình (đã có trong `NT140.md` §5.5 và báo cáo tóm tắt); thống nhất câu chữ “assisted review, thăm dò, không kết luận xu hướng”.
2. **P0:** rà `NT140.md`, `README.md`, `PROJECT_FILES.md`; kiểm tra lại thuật ngữ/KA/KU và không còn câu khẳng định quá mức.
3. **P1:** viết 5–8 ví dụ lỗi tiêu biểu từ `g2_assisted_100_comparison.csv` (Implementation, System Access, Cryptanalysis, Social Engineering, Digital Forensics; FP Cryptography/Data Integrity and Authentication/Network Services).
4. **P1:** phân tích cải tiến v3 trên **tập phát triển riêng**; không tối ưu trực tiếp trên 100 case đã khóa.
5. **P1:** 2–3 phiếu kỹ năng G4; ghi rõ G3 chỉ mô tả 34 Attack-Defense.
6. **P2:** nếu còn thời gian: chốt bàn giao artifact tái hiện từ bạn cùng nhóm; mở rộng mẫu/kiểm chứng bổ sung trong giai đoạn sau.

## 7. File dẫn chứng chính

- Báo cáo tổng hợp: [`NT140.md`](../NT140.md)
- Kế hoạch 3 giai đoạn: [`KE_HOACH_DU_AN.md`](KE_HOACH_DU_AN.md)
- Hướng dẫn demo: [`HUONG_DAN_DEMO.md`](HUONG_DAN_DEMO.md)
- Định nghĩa/ranh giới KA/KU: [`KA_KU_DEFINITIONS.md`](KA_KU_DEFINITIONS.md), [`KA_KU_REVIEW_GUIDE.md`](KA_KU_REVIEW_GUIDE.md)
- Dữ liệu & manifest: `audit/du_lieu/quality_report.md`, `corpus_sha256_manifest_v1.csv`
- Phân loại: `audit/phan_loai/classified_all_v3_exploratory.csv`, `v3_percentages.csv`
- Kiểm định G2: `audit/kiem_dinh/g2_assisted_100_summary.md`, `g2_assisted_100_locked.csv`, `g2_assisted_100_comparison.csv`, `g2_assisted_100_lock.txt`
- G1: `audit/g1/g1_exploratory_v3.md`, `g1_exploratory_v3.svg`

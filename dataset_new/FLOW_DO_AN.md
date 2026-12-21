# Flow đồ án NT140 — từ tái hiện đến phân tích kết quả

**Cập nhật:** 21/12/2026. **Phạm vi:** phân tích write-up CTF theo CSEC2017 (8 KA/55 KU). Tài liệu mô tả **luồng công việc thực tế** của đồ án: đầu vào → xử lý → kiểm định → sản phẩm, kèm trạng thái hiện tại và các giới hạn không được vượt.

## 1. Sơ đồ tổng thể

```mermaid
flowchart TD
    A["Giai đoạn 1 — Tái hiện bài báo 2012–2020<br/>15.963 URL gốc · mã analyzer gốc · từ điển 1.623 từ không có trong repo"]
    B["Giai đoạn 2 — Dataset mới 2021–2026<br/>14.713 URL → 11.836 tệp có chữ (ok) → 7.744 tệp dẫn xuất<br/>7.710 Jeopardy · 34 Attack-Defense · 624 sự kiện"]
    C["Khóa phiên bản<br/>corpus_sha256_manifest_v1.csv<br/>SHA-256 từng tệp · 7.603 hash khác nhau · 141 tệp trùng"]
    D["Phương pháp phân loại<br/>CSEC2017 8 KA/55 KU + định nghĩa<br/>Từ điển v0 (254 từ) → quy tắc v4 đa KU + OSINT→Human Security/Social Engineering<br/>phiên bản cũ đã lưu trữ ngoài repo, không dùng kết luận"]
    E["G2 — Mẫu 100 case mới<br/>seed 14020261221 · 7.370 ID đủ điều kiện<br/>LLM gợi ý nhãn theo rubric · người rà chốt<br/>assisted_review_2026-12-20"]
    F["G2 tập phát triển 100 case: v4 in-sample 96/100 (96,0%)<br/>Tập mù mới 100 case (nhãn AI tham chiếu): 36/100 (36,0%) khớp KU<br/>75/100 (75,0%) nếu lệch 1 KU"]
    G["Phân tích & sản phẩm cuối<br/>Báo cáo · slide · G1 thăm dò · G3 định tính · G4 phiếu kỹ năng · giới hạn"]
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
| **5** | CSEC2017 + 7.744 tệp + từ điển v0 254 từ/cụm từ | Định nghĩa KA/KU; dò từ v0 (2.906/7.744 bài khớp); bổ sung quy tắc ngữ cảnh/đa KU/OSINT→Human Security/Social Engineering → v4 hiện hành (5.248/7.744 bài có ≥1 KU gợi ý = **67,77% độ phủ**); các phiên bản cũ đã lưu trữ ngoài repo | `KA_KU_DEFINITIONS.md`, `KA_KU_REVIEW_GUIDE.md`, `keywords_reference.md`, `classified_all_v4.csv`, `v4_percentages.csv` | Đã có bản thăm dò; **67,77% là độ phủ, không phải độ đúng** |
| **6** | 7.744 ID v1; loại các mẫu/ID đã dùng | Chọn mẫu G2 **100 case mới**: seed `14020261221`, phân bổ năm 45/19/18/10/5/3 từ 7.370 ID đủ điều kiện (loại 374 ID trong corpus); cả 100 Jeopardy | `audit/kiem_dinh/g2_assisted_100_locked.csv`; bảng gợi ý/khóa trong `g2_assisted_100_*` | Đã tạo mẫu và khóa phiếu |
| **7** | 100 case + văn bản cục bộ + rubric 8 KA/55 KU | LLM đọc văn bản + rubric, gợi ý `text_quality`, KA, KU, `osint_signal`, `notes`, `evidence`; **người rà kiểm tra và chốt nhãn cuối**; mọi case gắn `assisted_review_2026-12-20` | `g2_assisted_100_locked.csv` (100 dòng, đã khóa), `g2_assisted_100_lock.txt` (SHA-256 `bca873e8...14f0d`) | Đã hoàn tất; là **assisted review**, không phải kiểm định chính thức |
| **8** | 100 nhãn người rà chốt + nhãn v4 | Chuẩn hóa cách viết (hoa/thường, `/`→`;`, lỗi gõ), so sánh tập KU cấp bài (đa nhãn), đếm TP/FP/FN và OSINT | `audit/kiem_dinh/g2_assisted_100_summary.md`, `g2_assisted_100_comparison.csv` | Đã hoàn tất đối chiếu **thăm dò có hỗ trợ AI**; không phải precision/recall chính thức |
| **9** | Kết quả bước 1, 5, 8 | Phân tích 3 mạch: (a) bài báo vs tái hiện; (b) dataset mới vs mốc tham khảo — **chỉ mô tả**; (c) nội bộ v4, năm, thể thức, chất lượng | `NT140.md`, `BAO_CAO_DU_AN.md`, biểu đồ `audit/g1/`, báo cáo G2/tập mù, G3/G4 | Đã có bản thăm dò; chưa kết luận xu hướng 2012–2020 vs 2021–2026 |
| **10** | Tất cả artifact trên | Đóng gói báo cáo, slide, hướng dẫn demo, checklist tái chạy; rà bản quyền và giới hạn | `NT140.md`, `README.md`, `KE_HOACH_DU_AN.md`, `HUONG_DAN_DEMO.md`, slide | Đã đồng bộ kết quả v4/G2/tập mù/G3/G4 vào báo cáo, slide và demo |

## 3. Kết quả đối chiếu hiện có

### G2 — tập phát triển 100 case (assisted review, in-sample)

| Tập so sánh | n | Khớp đúng tập KU | Khớp đúng tập KA | TP / FP / FN | Micro P / R / F1 |
|---|---:|---:|---:|---:|---:|
| Tất cả 100 case | 100 | **96 (96,0%)** | 97 (97,0%) | 136 / 3 / 1 | 0,978 / 0,993 / 0,986 |
| Chỉ 83 case `full_enough` | 83 | **80 (96,4%)** | 81 (97,6%) | 128 / 2 / 1 | 0,985 / 0,992 / 0,988 |

V4 đã được điều chỉnh sau khi xem các case này nên kết quả là **in-sample**, không phải kết quả chính thức; không suy rộng cho 7.744 bài.

### Tập mù mới 100 case — v4 so với nhãn AI tham chiếu

- Khóa v4 trước khi rút mẫu: seed `14120261221`, 7.239 ID đủ điều kiện (loại 505 ID đã dùng trước), 100/100 Jeopardy.
- Nhãn AI 10 batch không xem dự đoán v4; **chưa qua người rà chốt**, không phải kết quả chính thức.
- Kết quả: khớp đúng tập KU **36/100 (36,0%)**; khớp KA **44/100 (44,0%)**; TP/FP/FN **55/29/71**; micro P/R/F1 **0,655/0,437/0,524**; OSINT đồng thuận 94/100. 83 case AI `full_enough`: **26/83 (31,3%)** khớp KU, TP/FP/FN 51/27/64.
- Mức lệch 1 KU: 39/100 → **75/100 (75,0%)** khớp hoặc lệch 1 KU.

Chi tiết: `audit/kiem_dinh/g2_assisted_100_summary.md` và `audit/kiem_dinh/v4_blind_100/v4_blind_100_ai_vs_v4_summary.md`.

## 4. Ba mạch so sánh của đồ án (không được trộn)

| Mạch | Dữ liệu | Kết luận được phép |
|---|---|---|
| **A. Bài báo vs tái hiện** | Hai khung 2012–2020, cùng hướng RQ1–RQ3 nhưng có thể khác từ điển/mẫu/cách đếm | Đánh giá mức tương đồng/khác biệt của tái hiện; ghi rõ phần chưa kiểm chứng |
| **B. Dataset mới 2021–2026 vs bài báo/tái hiện** | 7.744 ứng viên & v4 thăm dò vs số công bố 2012–2020 | **Chỉ đối chiếu mô tả có giới hạn**; hai bên khác corpus, từ điển, đơn vị đo (tỷ lệ bài mang nhãn vs tỷ trọng lượt từ khóa chuẩn hóa). **Không** kết luận tăng/giảm sau 2020 nếu không có toàn văn kỳ cũ + cùng pipeline |
| **C. Nội bộ tập mới** | v0/v4, G2 100 case tập phát triển, tập mù mới 100 case với nhãn AI tham chiếu, năm/thể thức, G3/G4 | Đánh giá độ phủ, lỗi gán thêm/bỏ sót, giới hạn phương pháp; Attack-Defense chỉ mô tả (34 bài); G4 là 3 phiếu minh họa |

## 5. Cửa kiểm soát (gate) trước khi chốt

- [ ] **Gate 1 (tái hiện):** có artifact/log/bảng bài báo vs tái hiện; phần không kiểm chứng lại được đánh dấu rõ.
- [ ] **Gate 2 (dữ liệu):** giữ nguyên corpus v1 + manifest SHA-256; không push văn bản write-up; mọi thay đổi sau này tạo phiên bản corpus mới.
- [ ] **Gate 3 (phương pháp):** tách nhãn tự động v4, nhãn G2 100 case tập phát triển (assisted review), nhãn AI tham chiếu trên tập mù mới (chưa qua người rà chốt); OSINT→Human Security/Social Engineering; không ép KU cho bài thiếu chứng cứ.
- [ ] **Gate 4 (kết luận):** mọi số liệu có mẫu số, ngày chốt, nguồn; không gọi 67,77% là độ đúng; không kết luận xu hướng hai giai đoạn; ghi rõ 96/100 là in-sample và 36,0%/75,0% là đối chiếu thăm dò với nhãn AI chưa qua người rà chốt.
- [ ] **Gate 5 (đóng gói):** báo cáo, slide, demo, file dẫn chứng khớp nhau; liên kết không gãy.

## 6. Việc còn lại (ưu tiên)

1. **Đã xong (P0):** đồng bộ kết quả v4/G2/tập mù/G3/G4 vào báo cáo, slide và hướng dẫn demo; thống nhất câu chữ “assisted review, thăm dò, không kết luận xu hướng”.
2. **Đã xong (P0):** rà `NT140.md`, `README.md`, `PROJECT_FILES.md`; kiểm tra thuật ngữ/KA/KU và các câu khẳng định quá mức.
3. **Đã xong (P1):** 3 phiếu kỹ năng G4 (`g4_skill_sheets.md`); G3 chỉ mô tả 34 Attack–Defense và 7 ghi chú minh họa.
4. **P1:** nếu còn thời gian, cải tiến v4 trên **tập phát triển riêng** (không tối ưu trực tiếp trên 100 case tập mù mới); ưu tiên FN Cryptanalysis/Implementation/Digital Forensics/Social Engineering và FP Cryptography.
5. **P1:** nhờ người rà chốt nhãn AI trên tập mù mới trước khi dùng như kết quả chắc hơn; không sửa v4 trên chính tập này nếu vẫn gọi là tập mù.
6. **P2:** chốt bàn giao artifact tái hiện từ bạn cùng nhóm (danh sách ID 14.383, từ điển 1.162 từ, mã làm sạch/môi trường); mở rộng mẫu/kiểm chứng bổ sung trong giai đoạn sau.

## 7. File dẫn chứng chính

- Báo cáo tổng hợp: [`NT140.md`](../NT140.md)
- Kế hoạch 3 giai đoạn: [`KE_HOACH_DU_AN.md`](KE_HOACH_DU_AN.md)
- Hướng dẫn demo: [`HUONG_DAN_DEMO.md`](HUONG_DAN_DEMO.md)
- Định nghĩa/ranh giới KA/KU: [`KA_KU_DEFINITIONS.md`](KA_KU_DEFINITIONS.md), [`KA_KU_REVIEW_GUIDE.md`](KA_KU_REVIEW_GUIDE.md)
- Dữ liệu & manifest: `audit/du_lieu/quality_report.md`, `corpus_sha256_manifest_v1.csv`
- Phân loại: `audit/phan_loai/classified_all_v4.csv`, `v4_percentages.csv`
- Kiểm định G2: `audit/kiem_dinh/g2_assisted_100_summary.md`, `g2_assisted_100_locked.csv`, `g2_assisted_100_comparison.csv`, `g2_assisted_100_lock.txt`
- Tập mù mới 100 case (nhãn AI tham chiếu): `audit/kiem_dinh/v4_blind_100/`
- G1: `audit/g1/g1_exploratory_v4.md`, `g1_exploratory_v4.svg`
- G3/G4: `audit/g3/g3_overview.md`, `audit/g4/g4_skill_sheets.md`

# BÁO CÁO DỰ ÁN NT140

## Phân tích kiến thức và kỹ năng an ninh mạng trong write-up Capture the Flag theo CSEC2017

**Nhóm thực hiện:** Nhóm 9 — học phần NT140.R12.ANTT<br>
**Giảng viên hướng dẫn:** Nghi Hoàng Khoa<br>
**Bài báo nền tảng:** Švábenský, Čeleda, Vykopal và Brišáková, *Cybersecurity Knowledge and Skills Taught in Capture the Flag Challenges* (2020), DOI [10.1016/j.cose.2020.102154](https://doi.org/10.1016/j.cose.2020.102154)<br>
**Ngày chốt số liệu:** 20/12/2026<br>
**Trạng thái:** Đã có dữ liệu, phương pháp phân loại thăm dò v3 và **đối chiếu thăm dò có hỗ trợ AI trên 100 case mới (assisted review)**; chưa có kiểm định chính thức đầy đủ, chưa kết luận xu hướng so với giai đoạn 2012–2020.

> **Tóm tắt một câu:** Đồ án xây dựng một quy trình có thể kiểm toán để thu thập, làm sạch và phân loại write-up CTF 2021–2026 theo **8 Knowledge Areas (KA) / 55 Knowledge Units (KU)** của CSEC2017; kết quả phân loại v3 mới là **thăm dò**, và đối chiếu assisted review trên 100 case mới cho thấy v3 còn bỏ sót nhiều KU và chưa thể dùng làm kết luận độ chính xác chính thức.

---

## 1. Bối cảnh và vấn đề

Capture the Flag (CTF) là hình thức thực hành an ninh mạng qua các thử thách. Sau cuộc thi, người chơi thường công bố **write-up** mô tả cách giải. Tên thử thách như *Web, Pwn, Crypto, Rev, Forensics, Misc* hữu ích để tổ chức thi nhưng **không phải là đơn vị kiến thức** trong chương trình đào tạo.

Bài báo nền tảng khảo sát **15.963 write-up** trên CTFtime giai đoạn **01/01/2012–09/10/2020**, ánh xạ nội dung vào **8 KA/55 KU** của CSEC2017 bằng **1.623 từ khóa**, phân tích phân bố chung (RQ1), hai thể thức Jeopardy/Attack-Defense (RQ2) và theo năm (RQ3). Theo công bố của bài báo, *Data Security* và *Connection Security* là các KA nổi bật, *Cryptography* đứng đầu cấp KU; chỉ **8.688/15.963** bài có ít nhất một từ khóa khớp. Việc một chủ đề được nhắc trong write-up **không tự chứng minh người học đã đạt kỹ năng**.

**Vấn đề của đồ án:**

1. Dữ liệu bài báo dừng ở 2020; cần mô tả write-up giai đoạn **2021–2026**.
2. Không có toàn văn và bộ 1.623 từ khóa gốc trong repo (chỉ có 15.963 URL-only và JSON ví dụ 1 KA/1 KU) nên **không thể chạy lại đúng pipeline bài báo**.
3. Đếm từ khóa rời rạc dễ bị sai bởi từ đa nghĩa, phủ định, văn bản thiếu hoặc mã hóa: **độ phủ gợi ý không phải độ đúng**.
4. Vì vậy nhóm cần một **quy trình phân loại + kiểm định** có thể giải thích và ghi nhận giới hạn.

## 2. Mục tiêu, phạm vi và câu hỏi nghiên cứu

**Mục tiêu:**

- Tái hiện bài báo để có mốc tham khảo và đánh giá mức tương đồng/khác biệt.
- Xây dựng dataset write-up **2021–2026** có metadata, kiểm toán chất lượng, khóa phiên bản bằng SHA-256.
- Xây dựng bộ phân loại KA/KU **giải thích được**, cho phép đa KU, gộp OSINT vào Human Security / Social Engineering (không tạo KU thứ 56).
- Thiết kế kiểm định mù và phân tích lỗi của bộ phân loại trước khi kết luận.
- Giới hạn mọi kết luận so sánh với bài báo ở mức **mô tả có điều kiện**.

**Bốn hướng/ khoảng trống:**

| Mã | Câu hỏi | Trạng thái hiện tại |
|---|---|---|
| **G1** | Phân bố KA/KU trong write-up 2021–2026 và thay đổi so với 2012–2020? | Có bảng/biểu đồ v3 **thăm dò**; chưa kiểm định nhãn; **chưa kết luận tăng/giảm hai giai đoạn** |
| **G2** | Nhãn KA/KU của bộ phân loại có đúng không; sai kiểu gì? | Đã có **đối chiếu thăm dò có hỗ trợ AI trên 100 case mới (assisted review)**: 27/100 khớp đúng tập KU, 21/83 `full_enough`; khóa SHA-256. Không gọi là kiểm định chính thức; chưa đủ kiểm định chính thức |
| **G3** | Jeopardy và Attack-Defense khác nhau thế nào? | Tập 7.744 chỉ có **34 Attack-Defense**; chỉ mô tả, không khẳng định thống kê |
| **G4** | Có thể quan sát kỹ năng/thao tác nào từ write-up? | Có quy ước phân biệt kiến thức/kỹ năng; chưa hoàn tất 2–3 phiếu minh họa |

## 3. Phương pháp và kết quả theo ba giai đoạn

### 3.1. Giai đoạn 1 — Tái hiện bài báo 2012–2020

- Nhóm bạn cùng nhóm đã thực hiện phần tái hiện; repo có mã analyzer gốc (`dataset/src/writeup_analyzer.py`), 15.963 URL-only, hình/biểu đồ của bài báo và tài liệu phương pháp; đã có log `dataset_new/audit/tai_hien/analysis_output_64bit.txt` (SHA-256 `c05f07b3...a66d2`) và báo cáo chi tiết `BAO_CAO_TAI_HIEN_2012_2020.md`: 14.383 write-up, 1.162 từ khóa, đầy đủ RQ1–RQ3.
- **Giới hạn kiểm chứng:** repo không có toàn văn tập cũ và bộ 1.623 từ khóa gốc; `dataset/data/keywords.json` chỉ là ví dụ 1 KA/1 KU; log tái hiện dùng tập 14.383 bài/1.162 từ khóa nên **không khớp tuyệt đối** với bài báo (15.963 bài/1.623 từ). Chưa có danh sách ID 14.383, snapshot bộ từ khóa, mã tải/làm sạch và môi trường chạy trong repo.
- **Cần bàn giao thêm:** danh sách ID, snapshot/hash bộ từ khóa 1.162 từ, mã tải/làm sạch, lệnh chạy và phiên bản môi trường; kiểm tra false positive; giải thích chênh lệch 1.580 bài, 461 từ khóa, độ dài văn bản và p-value RQ2.
- Nguyên tắc so sánh: chỉ gọi là **tái hiện độc lập có giới hạn**; không tuyên bố trùng khớp tuyệt đối; không ghép số tái hiện với kết quả dataset mới 2021–2026 để nói xu hướng.

### 3.2. Giai đoạn 2 — Nâng cấp dataset, bộ quét và phương pháp phân loại

#### a) Dữ liệu mới 2021–2026

- Thu thập write-up theo trang CTFtime, ngưỡng ID ≥25000 (ID **không phải năm**; năm/thể thức lấy từ metadata sự kiện).
- `download_full_text.py` trích văn bản bằng BeautifulSoup, chỉ theo liên kết GitHub trực tiếp khi cần, lưu metadata + hash, không ghi đè bản tải về.
- `audit_corpus.py` phát hiện đoạn rác `ctftimecanary` và loại **trong bản dẫn xuất**, giữ nguyên bản gốc; không thực thi mã/lệnh trong write-up.

| Chỉ tiêu | Số lượng | Ý nghĩa/ giới hạn |
|---|---:|---|
| URL đã xử lý | **14.713** | Không phải toàn bộ write-up CTFtime có thể có |
| Có tệp văn bản (`ok`) | **11.836** | Có chữ lưu về; có thể còn tóm tắt/script-only/liên dẫn |
| `no_full_text` / ngoài khoảng năm / HTTP 404 | **2.004 / 832 / 41** | Trạng thái tải/metadata |
| Tệp `ok` chứa `ctftimecanary` đã nhận biết | **11.782/11.836** | Bỏ ở bản dẫn xuất; bản gốc giữ nguyên |
| Ứng viên thô sau kiểm toán | **7.746** | Đã đọc mẫu loại thêm 2 ID không phải lời giải |
| **Đầu vào corpus v1 đã chốt** | **7.744** | **7.710 Jeopardy / 34 Attack-Defense / 624 sự kiện** |

Phân bố theo năm của 7.744 tệp ưu tiên: 2021: **3.450**; 2022: **1.450**; 2023: **1.413**; 2024: **794**; 2025: **419**; 2026: **218** (2026 chưa trọn kỳ).

- **Khóa phiên bản:** `audit/du_lieu/corpus_sha256_manifest_v1.csv` ghi SHA-256 từng tệp trong 7.744 bản dẫn xuất (44.763.877 byte; 7.603 giá trị hash khác nhau → **141 tệp trùng nội dung** với tệp khác). Văn bản chỉ lưu cục bộ, **không push lên GitHub**.
- **Bộ quét:** có script tải, kiểm toán, tạo corpus ưu tiên, kiểm thử đơn vị cho downloader; hướng nâng cấp là bổ sung test hồi quy, log lỗi, giới hạn host/tần suất và không chạy crawler toàn tập chỉ để kiểm chứng bảng.

#### b) Định nghĩa KA/KU và phương pháp phân loại

- `KA_KU_DEFINITIONS.md`: định nghĩa tham khảo tiếng Việt cho **8 KA/55 KU** từ CSEC2017 (bản ACM v1.0, 31/12/2017), ghi rõ phần dịch mô tả KU và phần tổng hợp từ topic.
- `KA_KU_REVIEW_GUIDE.md`: hướng dẫn nhận diện, dấu hiệu cần thấy và lỗi thường gặp khi đọc write-up CTF.
- **v0 — dò từ khóa:** từ điển nhóm tự xây **254 từ/cụm từ** thuộc 8 KA/55 KU (không phải bộ 1.623 từ của bài báo). Kết quả: **2.906/7.744** bài khớp ≥1 từ (**37,53% độ phủ từ khóa**); 4.838 bài không khớp; 28/55 KU chưa có lượt khớp. Đây là **độ phủ từ khóa**, không phải precision/recall.
- **v3 — quy tắc ngữ cảnh + gộp OSINT:** từ điển v0 + quy tắc bổ sung trong mã Python, cho phép **đa KU**, gộp **OSINT** vào **Human Security / Social Engineering** (không tạo KU thứ 56), lưu tín hiệu `osint_signal`/evidence tự động, lưu từng ID. Kết quả: **4.594/7.744** bài có ≥1 KU gợi ý (**59,32% độ phủ gợi ý**); **3.150** bài chưa có KU; tín hiệu OSINT **166** bài (đã nằm trong Human Security/Social Engineering).
- **Quy ước mở rộng của nhóm (cần ghi rõ khi dùng):** đọc PCAP → `Digital Forensics`; giải Base64/hex/đổi cơ số để lấy flag → `Cryptography` theo nghĩa nhập môn; khám phá đường dẫn/nội dung web → `Implementation` theo nghĩa mở rộng. Đây **không phải định nghĩa gốc CSEC2017**.
- **V2:** bản thử thêm quy tắc trước đây **chưa được kiểm định/chốt** và đã được **lưu trữ ngoài repo**; không dùng thay v3 trong kết luận.
- **Vai trò AI:** không dùng AI/LLM gán nhãn hàng loạt 7.744 bài. Trợ lý chỉ hỗ trợ thảo luận một số ca ở bước phát triển; 17 ca nhóm trao đổi của v1 được đánh dấu riêng (`group_reviewed_not_independent`) và không áp dụng trong v3 (v3 tự động hoàn toàn), không dùng tính độ chính xác. Trong G2 100 case mới, LLM gợi ý nhãn theo rubric còn **người rà kiểm tra và chốt nhãn cuối**; mọi case gắn `assisted_review_2026-12-20`.

#### c) Kết quả phân loại thăm dò v3 (chưa kiểm định)

| KA | Số bài có KA gợi ý | % trên 7.744 bài |
|---|---:|---:|
| Data Security | 2.776 | 35,85% |
| Software Security | 1.106 | 14,28% |
| Component Security | 1.043 | 13,47% |
| Connection Security | 479 | 6,19% |
| System Security | 349 | 4,51% |
| Human Security | 243 | 3,14% |
| Organizational Security | 180 | 2,32% |
| Societal Security | 1 | 0,01% |

Bốn KU có số bài gợi ý nhiều nhất: **Cryptography 2.052 (26,50%)**, **Component Reverse Engineering 1.039 (13,42%)**, **Implementation 926 (11,96%)**, **Digital Forensics 678 (8,76%)**. Các tỷ lệ này dùng chung mẫu số 7.744, có thể đa nhãn, không cộng thành 100% và **không phải tỷ trọng lượt khớp từ khóa** như bài báo.

#### d) G1 — bảng thăm dò theo năm sự kiện (v3, chưa kiểm định)

| Năm | URL xác định năm | Tệp có văn bản `ok` | Bài ưu tiên v3 | Ưu tiên / URL có năm | Có ≥1 KU v3 | Có KU / ưu tiên |
|---|---:|---:|---:|---:|---:|---:|
| 2021 | 6.104 | 5.270 | 3.450 | 56,52% | 2.090 | 60,58% |
| 2022 | 2.917 | 2.313 | 1.450 | 49,71% | 846 | 58,34% |
| 2023 | 2.239 | 1.968 | 1.413 | 63,11% | 794 | 56,19% |
| 2024 | 1.325 | 1.106 | 794 | 59,92% | 458 | 57,68% |
| 2025 | 667 | 627 | 419 | 62,82% | 265 | 63,25% |
| 2026* | 611 | 552 | 218 | 35,68% | 141 | 64,68% |

\* 2026 chưa trọn kỳ. Mỗi điểm là số bài ưu tiên của năm có nhãn gợi ý / tổng bài ưu tiên cùng năm. Biến động có thể do độ phủ/ lỗi quy tắc; **không được đọc là xu hướng chủ đề đã được chứng minh**. Tỷ lệ này **không cùng phép đo** với tỷ trọng lượt từ khóa của bài báo.

### 3.3. Giai đoạn 3 — Kiểm định nhãn (G2) trên 100 case mới (assisted review)

#### a) Thiết kế mẫu và quy trình assisted review

- **Mẫu:** 100 ID mới rút ngẫu nhiên không lặp bằng seed `14020261221` từ **7.370 ID đủ điều kiện** trong corpus 7.744 (loại 374 ID đã dùng trước đó trong corpus), phân bổ năm **2021: 45; 2022: 19; 2023: 18; 2024: 10; 2025: 5; 2026: 3**; cả 100 là Jeopardy. Không dùng dự đoán v1/v2/v3 để chọn mẫu.
- **Quy trình assisted review:** LLM đọc văn bản + rubric 8 KA/55 KU và gợi ý `text_quality`, `KA`, `KU`, `osint_signal`, `notes`, `evidence`; người rà kiểm tra và chốt nhãn cuối; mọi case gắn `assisted_review_2026-12-20`. Quy ước OSINT của v3: OSINT → Human Security / Social Engineering + `osint_signal=yes`, không tạo KU thứ 56.
- **Khóa phiếu:** `dataset_new/audit/kiem_dinh/g2_assisted_100_locked.csv`, SHA-256 `bca873e874063819c71dbfe175b2e656ef6be8ed26302f96fb0c551a7ae14f0d`; bảng từng case `g2_assisted_100_comparison.csv`; tóm tắt `g2_assisted_100_summary.md`.
- **Nguyên tắc:** đây là **đối chiếu thăm dò có hỗ trợ AI (assisted review)**, không phải kết quả kiểm định chính thức; không dùng kết quả này để tinh chỉnh v3 rồi tái sử dụng cùng tập.

#### b) Kết quả đối chiếu v3

Đơn vị so sánh: **tập KU cấp bài** (đa nhãn); TP = cả hai cùng gán; FP = v3 gán thêm; FN = nhãn người rà chốt có nhưng v3 bỏ sót. So sánh sau khi chuẩn hóa chữ hoa/thường và khoảng trắng.

| Tập so sánh | n | Khớp đúng tập KU | Khớp đúng tập KA | TP / FP / FN | Micro Precision | Micro Recall | Micro F1 | OSINT signal đồng thuận |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Tất cả 100 case mới** | 100 | **27 (27,0%)** | 38 (38,0%) | **55 / 39 / 82** | **0,585** | **0,401** | **0,476** | 93/100 |
| **Chỉ 83 case `full_enough`** | 83 | **21 (25,3%)** | 31 (37,3%) | **54 / 32 / 75** | **0,628** | **0,419** | **0,502** | 76/83 |

- Người rà chốt có ≥1 KU: **88/100**; v3 gợi ý ≥1 KU: **60/100**.
- Chất lượng văn bản: **83 `full_enough`**, **8 `summary_or_link`**, **7 `unclear`**, **2 `unreadable_or_blocked`**.
- **OSINT:** đồng thuận tín hiệu 93/100; người rà chốt có OSINT 7 case, v3 bật tín hiệu 2 case.

#### c) Lỗi nổi bật của v3 trên 100 case mới

| KU | Người rà chốt | v3 gán | Cùng đồng ý | Người có–v3 thiếu (FN) | v3 có–người không (FP) |
|---|---:|---:|---:|---:|---:|
| Implementation | 47 | 11 | 11 | **36** | 0 |
| Cryptography | 21 | 29 | 19 | 2 | **10** |
| System Access | 11 | 1 | 0 | **11** | 1 |
| Data Integrity and Authentication | 4 | 8 | 1 | 3 | **7** |
| Cryptanalysis | 13 | 4 | 4 | **9** | 0 |
| Social Engineering | 7 | 2 | 1 | **6** | 1 |
| Component Reverse Engineering | 10 | 11 | 8 | 2 | **3** |
| Digital Forensics | 15 | 10 | 10 | **5** | 0 |
| Network Services | 0 | 5 | 0 | 0 | **5** |
| Analysis and Testing | 0 | 3 | 0 | 0 | **3** |
| Network Defense | 0 | 3 | 0 | 0 | **3** |

- v3 bỏ sót nhiều nhất `Implementation` (FN 36), `System Access` (11), `Cryptanalysis` (9), `Social Engineering` (6), `Digital Forensics` (5), `Data Integrity and Authentication` (3), `System Control` (3), `Component Reverse Engineering` (2), `Cryptography` (2).
- v3 gán thừa nhiều nhất `Cryptography` (FP 10), `Data Integrity and Authentication` (7), `Network Services` (5), `Component Reverse Engineering` (3), `Analysis and Testing` (3), `Network Defense` (3), `Personal Data Privacy and Security` (2).
- Hướng cải tiến: ưu tiên tín hiệu ngữ cảnh cho Implementation/System Access/Cryptanalysis/Social Engineering/Digital Forensics; thu hẹp tín hiệu Cryptography cho encoding/XOR đơn thuần; rà thủ công các rule mới trên **tập phát triển riêng**, không tối ưu trực tiếp trên 100 case đã khóa.

#### d) Giới hạn của kết quả G2

- Đây là **assisted review** (LLM gợi ý nhãn, người rà kiểm tra/chốt), không phải kết quả kiểm định chính thức; không gọi các chỉ số P/R/F1 là chính thức.
- `n=100` là mẫu thăm dò: sai số lấy mẫu worst-case 95% xấp xỉ **±10 điểm phần trăm** cho một tỷ lệ chung; không đủ mẫu cho precision/recall/F1 tin cậy theo từng KU; không kết luận theo năm (2025–2026 chỉ có 5 và 3 case).
- Nhãn cuối được chốt sau khi xem gợi ý LLM nên có thể chịu ảnh hưởng của gợi ý; cần thận trọng khi diễn giải và không suy rộng cho 7.744 bài.
- Không gọi 59,32% là độ đúng; không kết luận xu hướng KA/KU tăng/giảm so với 2012–2020.

## 4. So sánh và phân tích kết quả

### 4.1. Ba mạch so sánh tách biệt

| Mạch | Nội dung | Kết luận được phép |
|---|---|---|
| **A. Bài báo vs tái hiện** | Cùng hướng RQ1–RQ3 nhưng từ điển/mẫu/cách tính có thể khác; bộ 1.623 từ và toàn văn gốc không có | Đánh giá mức tương đồng/khác biệt của tái hiện; ghi rõ phần chưa kiểm chứng |
| **B. Dataset mới 2021–2026 vs bài báo/tái hiện** | 7.744 ứng viên, v3 thăm dò vs số công bố 2012–2020 | **Chỉ mô tả có giới hạn**; khác corpus, từ điển, đơn vị đo; **không** kết luận tăng/giảm sau 2020 |
| **C. Nội bộ tập mới** | v0/v3, 100 case mới (assisted review), năm/thể thức, chất lượng văn bản | Đánh giá độ phủ, lỗi gán thêm/bỏ sót, giới hạn phương pháp; G3 chỉ mô tả (34 Attack-Defense); G4 làm phiếu kỹ năng nếu còn thời gian |

### 4.2. Những điều đã làm được

- Chuyển từ danh sách URL sang **corpus phân tích có kiểm toán**: 7.744 tệp dẫn xuất, giữ nguyên bản gốc, manifest SHA-256 từng tệp.
- Xây dựng bộ **định nghĩa/ hướng dẫn 8 KA/55 KU** và từ điển thử nghiệm 254 từ + quy tắc v3 đa KU, gộp OSINT vào Human Security/Social Engineering, có bảng từng ID và dấu vết quy tắc.
- Tách bạch **nhãn tự động – nhãn nhóm trao đổi – nhãn người rà**; có quy trình chọn mẫu 100 case mới và hướng dẫn assisted review.
- Có **đối chiếu thăm dò có hỗ trợ AI trên 100 case mới** (assisted review) với bảng TP/FP/FN, phân tích lỗi và khóa SHA-256.
- Đóng gói báo cáo, slide gợi ý, demo, README, sơ đồ luồng và tài liệu giới hạn.

### 4.3. Những điều chưa làm được/ chưa nên khẳng định

- Chưa có **bộ nhãn tham chiếu vàng cho từng KU**; chưa đo độ đồng thuận giữa hai người rà; chưa có precision/recall/F1 chính thức.
- Chưa có **kết quả kiểm định chính thức cho v3**: đã có **assisted review 100 case mới** (27/100 khớp tập KU; người rà chốt sau gợi ý LLM) nhưng đây không phải kết quả kiểm định chính thức. v3 đã thay v1 làm phiên bản hiện hành, còn v1/v2 cũ được lưu trữ ngoài repo, không dùng làm kết quả hiện hành.
- Chưa có **G4** (2–3 phiếu kỹ năng đầy đủ) và chưa có kiểm định G3 (34 Attack-Defense quá ít).
- **Không kết luận** chủ đề KA/KU tăng/giảm so với 2012–2020; không khẳng định 59,32% là độ đúng; không suy rộng 100 case cho 7.744 bài; không gọi dữ liệu 2021–2026 là đại diện đầy đủ mọi CTF.

## 5. Kết luận

Nhóm đã xây dựng được **hạ tầng dữ liệu, phương pháp sàng lọc giải thích được và quy trình kiểm định** cho write-up CTF 2021–2026 theo CSEC2017. Kết quả phân loại v3 là **thước đo độ phủ thăm dò**, không phải kết luận khoa học cuối cùng. Đối chiếu assisted review trên 100 case mới cho thấy v3 còn **bỏ sót nhiều KU Implementation/System Access/Cryptanalysis/Social Engineering/Digital Forensics** và **gán thừa Cryptography/Data Integrity and Authentication/Network Services**; vì vậy cần phân tích lỗi và sửa quy tắc có kiểm soát trước khi đưa ra kết luận về phân bố hay xu hướng.

**Giá trị cốt lõi của đồ án hiện tại:** minh bạch dữ liệu, tách rõ độ phủ với độ đúng, giải thích được quyết định gán nhãn, và nêu đúng giới hạn của bằng chứng.

## 6. Việc tiếp theo (ưu tiên)

1. **P0:** Chốt kết quả v3 và G2 100 case mới (assisted review) vào báo cáo/slide/demo; giữ đúng câu chữ “thăm dò có hỗ trợ AI, chưa kết luận xu hướng”.
2. **P0:** Rà lại tài liệu, số liệu, liên kết; kiểm tra không còn câu khẳng định quá mức.
3. **P1:** Viết 5–8 ví dụ lỗi tiêu biểu từ `g2_assisted_100_comparison.csv` phục vụ thuyết trình.
4. **P1:** Hoàn thiện 2–3 phiếu kỹ năng G4; ghi rõ G3 chỉ mô tả.
5. **P2:** Nếu còn thời gian: chốt bàn giao artifact tái hiện từ bạn cùng nhóm; mở rộng mẫu/kiểm chứng bổ sung trong giai đoạn sau (không tối ưu trực tiếp trên 100 case đã khóa).

## 7. Phụ lục: Gợi ý bố cục slide báo cáo (14–15 slide)

| Slide | Nội dung chính | Điểm cần nhấn |
|---:|---|---|
| 1 | Trang bìa: đề tài, nhóm, GVHD, mốc 20/12/2026 | Nêu đây là báo cáo tiến độ/đồ án |
| 2 | Bối cảnh & câu hỏi nghiên cứu | CTF write-up → ánh xạ 8 KA/55 KU CSEC2017; tag CTF không phải KU |
| 3 | Bài báo gốc & 4 research gaps | 15.963 bài 2012–2020, 1.623 từ khóa; G1–G4; giới hạn dữ liệu gốc |
| 4 | Giai đoạn 1 — Tái hiện | Quy trình, artifact cần bàn giao, khác biệt có thể có; không trộn với dữ liệu mới |
| 5 | Giai đoạn 2 — Phễu dữ liệu 2021–2026 | 14.713 → 11.836 → 7.744; canary; 141 tệp trùng; manifest SHA-256 |
| 6 | Định nghĩa KA/KU & phương pháp v0/v3 | 254 từ + quy tắc ngữ cảnh; đa KU; OSINT→Human Security/Social Engineering; vai trò AI |
| 7 | Kết quả v0/v3 thăm dò | 2.906 (37,53%) vs 4.594 (59,32%); nhấn: **độ phủ ≠ độ đúng** |
| 8 | G1 — phân bố theo năm (thăm dò) | Bảng/biểu đồ; 2026 chưa trọn kỳ; không kết luận xu hướng |
| 9 | Mẫu 100 case mới & quy trình assisted review | Seed `14020261221`, 7.370 ID đủ điều kiện, phân bổ 45/19/18/10/5/3, cả 100 Jeopardy; LLM gợi ý, người rà chốt, khóa SHA-256 |
| 10 | Kết quả G2 100 case mới (assisted review) | 27/100 khớp tập KU; 83 `full_enough`: 21/83; TP/FP/FN 55/39/82; P/R/F1 0,585/0,401/0,476; nhấn mạnh là thăm dò |
| 11 | Phân tích lỗi | Bảng FN/FP tiêu biểu; vì sao v3 bỏ sót Implementation/System Access/Cryptanalysis/Social Engineering/Forensics và thêm FP Cryptography/Data Integrity and Authentication/Network Services |
| 12 | So sánh & giới hạn | Ba mạch so sánh; không kết luận trước–sau 2020; 34 Attack-Defense; n=100 thăm dò assisted review |
| 13 | Kết luận & việc tiếp theo | Giá trị cốt lõi; v3/G4; hồ sơ tái hiện; không kết luận quá mức |
| 14 | Q&A / câu hỏi dự kiến | Xem bảng Q&A trong `HUONG_DAN_DEMO.md` |

**Câu chốt khi trình bày:** “Nhóm đã có corpus 7.744 bài được kiểm toán và khóa phiên bản, bộ quy tắc KA/KU giải thích được, cùng bước đối chiếu thăm dò có hỗ trợ AI trên 100 case mới chỉ ra v3 còn sai ở đâu; chưa đủ căn cứ để kết luận phân bố toàn corpus hay xu hướng sau 2020.”

## 8. Nguồn và tệp dẫn chứng

- Báo cáo chi tiết: [`NT140.md`](NT140.md)
- Luồng đồ án: [`dataset_new/FLOW_DO_AN.md`](dataset_new/FLOW_DO_AN.md)
- Kế hoạch & demo: [`dataset_new/KE_HOACH_DU_AN.md`](dataset_new/KE_HOACH_DU_AN.md), [`dataset_new/HUONG_DAN_DEMO.md`](dataset_new/HUONG_DAN_DEMO.md)
- Định nghĩa KA/KU: [`dataset_new/KA_KU_DEFINITIONS.md`](dataset_new/KA_KU_DEFINITIONS.md), [`dataset_new/KA_KU_REVIEW_GUIDE.md`](dataset_new/KA_KU_REVIEW_GUIDE.md)
- Dữ liệu/kiểm toán: [`dataset_new/audit/du_lieu/quality_report.md`](dataset_new/audit/du_lieu/quality_report.md), [`corpus_sha256_manifest_v1.csv`](dataset_new/audit/du_lieu/corpus_sha256_manifest_v1.csv)
- Phân loại: [`classified_all_v3_exploratory.csv`](dataset_new/audit/phan_loai/classified_all_v3_exploratory.csv), [`v3_percentages.csv`](dataset_new/audit/phan_loai/v3_percentages.csv)
- G2 100 case mới (assisted review): [`g2_assisted_100_summary.md`](dataset_new/audit/kiem_dinh/g2_assisted_100_summary.md), [`g2_assisted_100_locked.csv`](dataset_new/audit/kiem_dinh/g2_assisted_100_locked.csv), [`g2_assisted_100_comparison.csv`](dataset_new/audit/kiem_dinh/g2_assisted_100_comparison.csv)
- G1: [`g1_exploratory_v3.md`](dataset_new/audit/g1/g1_exploratory_v3.md), [`g1_exploratory_v3.svg`](dataset_new/audit/g1/g1_exploratory_v3.svg)
- Bài báo gốc: DOI [10.1016/j.cose.2020.102154](https://doi.org/10.1016/j.cose.2020.102154); CSEC2017: [ACM PDF](https://www.acm.org/binaries/content/assets/education/curricula-recommendations/csec2017.pdf)

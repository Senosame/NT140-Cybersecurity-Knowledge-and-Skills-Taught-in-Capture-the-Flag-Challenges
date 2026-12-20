# BÁO CÁO TỔNG HỢP DỰ ÁN NT140

## Phân tích kiến thức và kỹ năng an ninh mạng trong write-up Capture the Flag theo CSEC2017

**Nhóm thực hiện:** Nhóm 9 — học phần NT140.R12.ANTT<br>
**Giảng viên hướng dẫn:** Nghi Hoàng Khoa<br>
**Bài báo nền tảng:** Švábenský, Čeleda, Vykopal và Brišáková (2020), *Cybersecurity Knowledge and Skills Taught in Capture the Flag Challenges*, Elsevier Computers & Security — DOI [10.1016/j.cose.2020.102154](https://doi.org/10.1016/j.cose.2020.102154)<br>
**Mốc số liệu:** 20/12/2026<br>
**Trạng thái:** Đã có báo cáo tái hiện 2012–2020 kèm log đầu ra; corpus 2021–2026 đã khóa SHA-256; bộ phân loại v3 là kết quả **thăm dò**; đã có **đối chiếu thăm dò 50 case** với nhãn người rà; chưa có kiểm định chính thức và chưa kết luận xu hướng trước–sau 2020.<br>
**Tài liệu chi tiết về tái hiện:** [`BAO_CAO_TAI_HIEN_2012_2020.md`](BAO_CAO_TAI_HIEN_2012_2020.md) — log gốc tại [`dataset_new/audit/tai_hien/analysis_output_64bit.txt`](dataset_new/audit/tai_hien/analysis_output_64bit.txt) (SHA-256 `c05f07b313cf63978ed5336a9eec7d1d2c07be48c151963465183142247a66d2`).

> **Tóm tắt điều hành:** Đồ án xây dựng quy trình có thể kiểm toán để thu thập, làm sạch và phân loại write-up CTF 2021–2026 theo **8 KA/55 KU CSEC2017**, đồng thời tái hiện bài báo 2012–2020 để có mốc đối chiếu. Trên **7.744 tệp dẫn xuất** (14.713 URL ban đầu), bộ phân loại v3 gợi ý ít nhất một KU cho **4.594 bài (59,32%)** — đây là **độ phủ gợi ý, không phải độ đúng**. Đối chiếu thăm dò trên **50 case** cho thấy v3 khớp đúng tập KU ở **15/50 case (30,0%)**; trên 37 case tạm xếp `full_enough` là **12/37 (32,4%)**. Phần tái hiện 2012–2020 chạy trên **14.383 write-up** với **1.162 từ khóa** (số công bố của bài báo là 15.963 write-up và 1.623 từ khóa), cho kết quả định tính tương đồng ở RQ1/RQ3 nhưng khác ở nhiều tỷ lệ và ở kiểm định RQ2 (p = 0,0534 so với 0,02 của bài báo). Các kết quả tái hiện **không được trộn** với dataset 2021–2026 và **không dùng để kết luận xu hướng chủ đề sau 2020**. Ngoài ra, đối chiếu thăm dò có hỗ trợ AI trên **100 case mới** (assisted review) cho **27/100 case khớp đúng tập KU** (21/83 `full_enough`); đây là kết quả thăm dò có hỗ trợ AI, **không phải kiểm định chính thức**.

**Ba câu chốt bắt buộc khi trình bày:**

1. **59,32% là độ phủ gợi ý của v3, không phải độ đúng.**
2. **Bộ 50 case là đối chiếu thăm dò; không gọi các chỉ số P/R/F1 là precision/recall chính thức.**
3. **Không kết luận chủ đề KA/KU tăng/giảm so với giai đoạn 2012–2020; không suy rộng 50 case cho 7.744 bài.**

---

## 1. Bối cảnh, mục tiêu và câu hỏi nghiên cứu

### 1.1. Bối cảnh

Capture the Flag (CTF) là hình thức thực hành an ninh mạng qua các thử thách. Sau cuộc thi, người chơi thường công bố **write-up** mô tả cách giải. Tên thử thách như *Web, Pwn, Crypto, Rev, Forensics, Misc* hữu ích để tổ chức thi nhưng **không phải đơn vị kiến thức** trong chương trình đào tạo.

Bài báo nền tảng khảo sát **15.963 write-up** trên CTFtime giai đoạn **01/01/2012–09/10/2020**, ánh xạ nội dung vào **8 Knowledge Areas (KA) / 55 Knowledge Units (KU)** của CSEC2017 bằng **1.623 từ khóa**, phân tích phân bố chung (RQ1), hai thể thức Jeopardy/Attack–Defense (RQ2) và theo năm (RQ3). Bài báo báo cáo chỉ **8.688/15.963 bài (54,43%)** có ít nhất một từ khóa khớp và đọc thủ công 80 bài để kiểm tra dấu hiệu dương tính giả. Việc một chủ đề được nhắc trong write-up **không tự chứng minh người học đã đạt kỹ năng**.

**Vấn đề của đồ án:**

1. Dữ liệu bài báo dừng ở 2020; cần mô tả write-up giai đoạn **2021–2026**.
2. Toàn văn và bộ 1.623 từ khóa gốc không được phát hành trong repo (chỉ có 15.963 URL-only và JSON ví dụ 1 KA/1 KU), nên **không thể chạy lại đúng pipeline bài báo**.
3. Đếm từ khóa rời rạc dễ bị sai bởi từ đa nghĩa, phủ định, văn bản thiếu hoặc mã hóa: **độ phủ gợi ý không phải độ đúng**.
4. Vì vậy nhóm cần một **quy trình phân loại + kiểm định** có thể giải thích và ghi nhận giới hạn.

### 1.2. Mục tiêu

- Tái hiện bài báo 2012–2020 để có mốc tham khảo và đánh giá mức tương đồng/khác biệt.
- Xây dựng dataset write-up **2021–2026** có metadata, kiểm toán chất lượng, khóa phiên bản bằng SHA-256.
- Xây dựng bộ phân loại KA/KU **giải thích được**, cho phép đa KU, gộp OSINT vào Human Security / Social Engineering (không tạo KU thứ 56) và lưu tín hiệu `osint_signal` để truy vết.
- Thiết kế kiểm định mù và phân tích lỗi của bộ phân loại trước khi kết luận.
- Giới hạn mọi kết luận so sánh với bài báo ở mức **mô tả có điều kiện**.

### 1.3. Bốn khoảng trống nghiên cứu và trạng thái hiện tại

| Mã | Câu hỏi | Trạng thái hiện tại |
|---|---|---|
| **G1** | Phân bố KA/KU trong write-up 2021–2026 và thay đổi so với 2012–2020? | Có bảng/biểu đồ v3 **thăm dò**; chưa kiểm định nhãn; **chưa kết luận tăng/giảm hai giai đoạn** |
| **G2** | Nhãn KA/KU của bộ phân loại có đúng không; sai kiểu gì? | Đã có **đối chiếu thăm dò 50 case chẩn đoán cũ** và **đối chiếu thăm dò có hỗ trợ AI trên 100 case mới (assisted review)**: 27/100 case khớp đúng tập KU, 21/83 `full_enough`. Không gọi là kiểm định chính thức; phiếu mù 50 case vẫn để trống cho kiểm định chính thức sau; chưa đủ kiểm định chính thức |
| **G3** | Jeopardy và Attack–Defense khác nhau thế nào? | Tập 7.744 chỉ có **34 Attack–Defense**; chỉ mô tả, không khẳng định thống kê |
| **G4** | Có thể quan sát kỹ năng/thao tác nào từ write-up? | Có quy ước phân biệt kiến thức/kỹ năng; **chưa hoàn tất 2–3 phiếu minh họa** |

### 1.4. Phạm vi và nguyên tắc diễn giải

- **Khung tham chiếu:** CSEC2017 — **8 KA / 55 KU**; định nghĩa tham khảo tiếng Việt trong `dataset_new/KA_KU_DEFINITIONS.md`, hướng dẫn nhận diện trong `dataset_new/KA_KU_REVIEW_GUIDE.md`.
- **Phạm vi dữ liệu chính:** write-up CTF 2021–2026 (7.744 tệp dẫn xuất đã chốt cho corpus v1). **Tập tái hiện:** 2012–2020 (14.383 write-up theo log).
- **Đa KU:** một write-up có thể mang nhiều KU/KA.
- **OSINT:** được gộp vào **Human Security / Social Engineering** từ v3 (không phải KU thứ 56); vẫn lưu `osint_signal` để truy vết.
- **Không** dùng từ khóa đơn lẻ hay tên loại đề để thay thế việc gán nhãn theo ngữ cảnh.
- **Không** suy rộng kết quả v3 hay bộ 50 case cho toàn bộ write-up CTF trên CTFtime.

### 1.5. Bốn gap còn hợp lý không nếu dùng assisted review?

**Có** — câu hỏi nghiên cứu không đổi, nhưng mức tuyên bố đóng góp phải hạ cho đúng bằng chứng:

- **G1** vẫn hợp lý như câu hỏi mô tả/phân bố thăm dò; chỉ trình bày **độ phủ gợi ý của v3**, không gọi là phân bố thực và không kết luận tăng/giảm giai đoạn 2012–2020 so với 2021–2026.
- **G2** vẫn là gap trung tâm và mạnh nhất; **assisted review chỉ tạo thí nghiệm thăm dò/chẩn đoán lỗi có hỗ trợ AI, không đóng gap bằng kiểm định chính thức**. Đóng góp hiện tại là quy trình mù, rubric 8 KA/55 KU, phân tích FN/FP và ghi dấu `assisted_review`; kiểm định chính thức v3 trên mẫu mù mới vẫn là việc tiếp theo.
- **G3** vẫn hợp lý nhưng chưa trả lời được do corpus 7.744 chỉ có **34 Attack–Defense**; đây là giới hạn dữ liệu, chỉ mô tả và nêu hướng phát triển.
- **G4** vẫn hợp lý và chưa triển khai; cần **2–3 phiếu kỹ năng** có đề + lời giải + thao tác + tiêu chí, không suy thành hiệu quả học tập.

Nếu dùng LLM gợi ý nhãn cho 50 case mới, gọi kết quả là **“đối chiếu thăm dò có hỗ trợ AI (assisted review)”**, không gọi “kiểm định chính thức trên mẫu mù”; mọi case có gợi ý phải ghi `assisted_review_<ngày>` vào `notes`.

---

## 2. Tóm tắt bài báo gốc và ba mạch so sánh

### 2.1. Số liệu bài báo gốc (mốc tham chiếu 2012–2020)

| Hạng mục | Số liệu / phương pháp |
|---|---|
| Dữ liệu | **15.963 write-up** CTFtime, **01/01/2012–09/10/2020** (15.879 Jeopardy / 84 Attack–Defense) |
| Từ điển | **1.623 từ khóa** theo 8 KA/55 KU CSEC2017 |
| Đo lường | Đếm lượt khớp từ khóa, chuẩn hóa **NTF** theo từng bài → cộng lên KU/KA |
| Kết quả RQ1 | **232.160 lượt khớp**, khoảng **14,5 lượt/bài**; **1.012/1.623 từ khóa** không xuất hiện; **8.688/15.963 bài (54,43%)** có ≥1 từ khóa |
| RQ1 — KA nổi bật | Data Security 27,56%; Connection Security 19,72%; System Security 12,71% |
| RQ1 — KU nổi bật | Cryptography 14,9%; Component Design 8,8%; Implementation 7,1%; System Control 7,0%; Digital Forensics 6,5% |
| RQ2 — Jeopardy vs Attack–Defense | Mann–Whitney U = **1184**, p = **0,02** (55 giá trị NTF cấp KU) |
| RQ3 — theo năm 2012–2020 | KU: χ² = **25,88**, p = **0,0011**; KA: χ² = **0,26**, p = **0,9999** |
| Kiểm tra thủ công | Đọc **80 bài** (khoảng 1% số bài có từ khóa); bài báo báo cáo không phát hiện dương tính giả |
| Hạn chế bài báo | Chỉ tải được 15.963/23.517 write-up; chỉ 54% bài có từ khóa; không công bố toàn văn và bộ từ khóa gốc |

### 2.2. Ba mạch so sánh tách biệt

| Mạch | Nội dung | Kết luận được phép |
|---|---|---|
| **A. Bài báo vs tái hiện** | Hai lần chạy trên khung 2012–2020, cùng hướng RQ1–RQ3 nhưng khác corpus, từ điển, cách làm sạch và có thể khác cách tính | Đánh giá mức tương đồng/khác biệt của bản tái hiện; nêu rõ phần chưa kiểm chứng |
| **B. Dataset 2021–2026 vs bài báo/tái hiện** | 7.744 ứng viên & v3 thăm dò so với mốc 2012–2020 | **Chỉ mô tả có giới hạn**; khác corpus, từ điển, đơn vị đo (nhãn đa KU theo bài so với NTF); **không** kết luận tăng/giảm sau 2020 |
| **C. Nội bộ tập mới 2021–2026** | v0/v3, 50 case đối chiếu, năm/thể thức, chất lượng văn bản | Đánh giá độ phủ, FP/FN, lỗi quy tắc, giới hạn phương pháp; G3 chỉ mô tả (34 Attack–Defense); G4 làm phiếu kỹ năng nếu còn thời gian |

---

## 3. Giai đoạn 1 — Tái hiện bài báo 2012–2020

### 3.1. Artifact và trạng thái kiểm chứng

Đã có **log đầu ra phân tích tái hiện**: `analysis_output_64bit.txt`, UTF-16 LE, 97.566 byte, 1.045 dòng, SHA-256 `c05f07b313cf63978ed5336a9eec7d1d2c07be48c151963465183142247a66d2`. Log khớp định dạng của `dataset/src/writeup_analyzer.py` và chứa đủ các khối RQ1–RQ3, bảng 55 KU/8 KA và các kiểm định thống kê. Báo cáo tái hiện chi tiết (đầy đủ bảng 55 KU, 8 KA theo năm, đối chiếu bài báo) ở [`BAO_CAO_TAI_HIEN_2012_2020.md`](BAO_CAO_TAI_HIEN_2012_2020.md).

**Có thể kiểm chứng từ log:** các số tổng hợp và tính nhất quán nội bộ (tổng bài theo năm/thể thức, tổng lượt khớp, tổng 55 KU/8 KA ≈ 100%). **Chưa có trong repo:** danh sách ID của 14.383 write-up, toàn văn, snapshot bộ từ khóa 1.162 từ, mã tải/làm sạch, lệnh chạy và phiên bản môi trường. Vì vậy đây là **tái hiện độc lập có log**, chưa phải tái hiện có thể kiểm chứng lại từ đầu đến cuối.

### 3.2. Đầu vào so với bài báo

| Chỉ tiêu | Bài báo gốc | Tái hiện (log) | Ghi chú |
|---|---:|---:|---|
| Tổng write-up | 15.963 | **14.383** | Ít hơn 1.580 bài (−9,90%) |
| Jeopardy / Attack–Defense | 15.879 / 84 | **14.301 / 82** | Chủ yếu thiếu ở Jeopardy |
| Bộ từ khóa | 1.623 | **1.162** | Ít hơn 461 từ (−28,40%) |
| Từ khóa xuất hiện ≥1 lần | 611 (37,65%) | **466 (40,10%)** | 696 từ không xuất hiện (59,90%) |
| Tổng lượt khớp | 232.160 | **143.504** | −88.656 lượt (−38,19%) |
| Lượt khớp / write-up | ~14,5 | **9,98** | Mật độ khớp thấp hơn |
| Bài có ≥1 từ khóa | 8.688 (54,43%) | **9.590 (66,68%)** | Tỷ lệ bài có từ khóa cao hơn |
| Độ dài trung bình / trung vị | 3.979 / 309 ký tự | **6.689,43 / 1.970 ký tự** | Khác lớn; cần kiểm tra khâu làm sạch/dữ liệu |

**Lưu ý về mẫu số NTF:** mã `writeup_analyzer.py` loại các hàng không có từ khóa khớp trước khi gộp KU/KA, nên các tỷ trọng in ra được chuẩn hóa trên **số write-up có ít nhất một từ khóa** (RQ1: 9.590 bài; Jeopardy: 9.530; Attack–Defense: 60), không phải trên toàn bộ 14.383 bài. Tổng 55 KU/8 KA nhờ vậy xấp xỉ 100%. Bài báo mô tả chia cho M là tổng số write-up; điểm này cần ghi rõ khi trình bày và đối chiếu thêm với hồ sơ tái hiện.

### 3.3. Kết quả RQ1 — phân bố KA/KU toàn tập tái hiện

| Knowledge Area | Tái hiện (%) | Bài báo (%) | Nhận xét nhanh |
|---|---:|---:|---|
| Data Security | **34,00** | 27,56 | Đứng đầu ở cả hai |
| Connection Security | **23,35** | 19,72 | Đứng thứ hai ở cả hai |
| Organizational Security | **14,95** | 9,87 | Tái hiện xếp thứ 3; bài báo thứ 5 |
| Software Security | **14,91** | 10,04 | Gần ngang Organizational trong tái hiện |
| System Security | **7,67** | 12,71 | Thấp hơn bài báo |
| Human Security | **2,68** | 8,23 | Thấp hơn bài báo |
| Component Security | **1,65** | 8,91 | Thấp hơn nhiều so với bài báo |
| Societal Security | **0,80** | 2,96 | Thấp nhất ở cả hai |

**KU hàng đầu trong tái hiện:** Cryptography **20,83%**; Implementation **13,21%**; Physical Media **11,04%**; Analytical Tools **5,90%**; Secure Communication Protocols **5,33%**. So với bài báo: Cryptography vẫn dẫn đầu (14,9%) và Implementation vẫn trong top 3 (7,1%), nhưng **Component Design** của bài báo (hạng 2, 8,8%) chỉ xếp hạng 18 trong tái hiện (1,02%); **Physical Media** lên hạng 3 trong tái hiện nhưng không có trong top 10 bài báo. Tất cả **55/55 KU** đều có giá trị dương trong tái hiện, trong khi bài báo ghi nhận 1 KU không xuất hiện (*Physical Interfaces and Connectors*).

### 3.4. Kết quả RQ2 — Jeopardy và Attack–Defense

| Thể thức | Số bài | Lượt khớp | Lượt/bài | Bài có ≥1 từ khóa | Tỷ lệ bài có từ khóa |
|---|---:|---:|---:|---:|---:|
| Jeopardy | 14.301 | 142.229 | 9,95 | 9.530 | 66,64% |
| Attack–Defense | 82 | 1.275 | 15,55 | 60 | 73,17% |
| Toàn bộ | 14.383 | 143.504 | 9,98 | 9.590 | 66,68% |

- Trong tái hiện, **Data Security** dẫn đầu ở cả Jeopardy (34,03%) và Attack–Defense (29,65%); Connection Security đứng thứ hai (23,35% và 23,21%). Ở Attack–Defense, Software Security (19,09%) và Human Security (10,17%) cao hơn Jeopardy (14,88% và 2,63%).
- Trong bài báo, Attack–Defense có Connection Security vượt trội (32,68%) và Data Security thứ hai (16,83%); đây là khác biệt định tính giữa hai lần đo, cần đọc cùng với cỡ mẫu chỉ **82 bài** (60 bài có từ khóa) của tái hiện.
- **Mann–Whitney U trên 55 KU:** tái hiện **U = 1243,0; p = 0,0534** (không đạt ngưỡng 0,05), bài báo **U = 1184; p = 0,02**. Không nên nói “hai thể thức giống nhau”; chỉ nên nói lần chạy này chưa bác bỏ giả thuyết ở ngưỡng 0,05.

### 3.5. Kết quả RQ3 — phân bố theo năm 2012–2020

| Năm | Số bài | Lượt khớp | Bài có ≥1 từ khóa | Tỷ lệ có từ khóa |
|---|---:|---:|---:|---:|
| 2012 | 98 | 128 | 24 | 24,49% |
| 2013 | 142 | 403 | 45 | 31,69% |
| 2014 | 118 | 427 | 54 | 45,76% |
| 2015 | 418 | 2.894 | 289 | 69,14% |
| 2016 | 1.838 | 13.690 | 1.093 | 59,47% |
| 2017 | 2.140 | 15.642 | 1.287 | 60,14% |
| 2018 | 3.306 | 48.064 | 2.473 | 74,80% |
| 2019 | 3.051 | 29.418 | 2.107 | 69,06% |
| 2020 | 3.272 | 32.838 | 2.218 | 67,79% |

- **Kruskal–Wallis cho 55 KU qua 9 năm:** χ² = **37,6125**; p = **8,876×10⁻⁶** (bài báo: χ² = 25,88; p = 0,0011) — có khác biệt thống kê theo năm.
- **Kruskal–Wallis cho 8 KA qua 9 năm:** χ² = **0,13356**; p = **0,9999992** (bài báo: χ² = 0,26; p = 0,9999) — không phát hiện khác biệt có ý nghĩa thống kê.
- **Cryptography** đứng đầu 7/9 năm; năm 2012 là **Secure Communication Protocols**, năm 2014 là **Implementation**. Các năm 2012–2014 có ít bài và tỷ lệ có từ khóa thấp nên dao động mạnh.
- Dòng tiêu đề trong log ghi `2012-2019`, nhưng mã thực tế chạy đến **2020** và log có đủ 9 khối năm; báo cáo dùng kết quả 2012–2020.

### 3.6. Cách đọc kết quả tái hiện

- **Điểm tương đồng định tính:** Data Security/Connection Security dẫn đầu; Cryptography là KU phổ biến nhất; KU khác biệt theo năm còn KA không khác biệt có ý nghĩa — nhất quán với bài báo.
- **Không phải bản sao khớp tuyệt đối:** corpus ít hơn 1.580 bài, từ điển ít hơn 461 từ, thứ hạng nhiều KU khác biệt, độ dài văn bản khác lớn, và kiểm định RQ2 cho kết quả p khác. Các khác biệt này phản ánh sự khác nhau về đầu vào/từ điển/cách xử lý, **không phải xu hướng thời gian**.
- **Không trộn với dataset 2021–2026:** đây là mạch A; không dùng số tái hiện thay cho kết quả v3, không ghép hai giai đoạn để nói tăng/giảm.

---

## 4. Giai đoạn 2 — Dataset 2021–2026, kiểm toán và bộ phân loại v0/v3

### 4.1. Phễu dữ liệu 2021–2026

> **14.713 URL** → **11.836 tệp có văn bản (`ok`)** → **7.746 ứng viên thô sau kiểm toán** → **7.744 tệp dẫn xuất chốt cho corpus v1**

| Chỉ tiêu | Số lượng | Ý nghĩa / giới hạn |
|---|---:|---|
| URL đã xử lý | **14.713** | Không phải toàn bộ write-up CTFtime có thể có |
| Có tệp văn bản (`ok`) | **11.836** | Có chữ lưu về; có thể còn tóm tắt/script-only/liên dẫn |
| `no_full_text` / ngoài khoảng năm / HTTP 404 | **2.004 / 832 / 41** | Trạng thái tải/metadata |
| Tệp `ok` chứa `ctftimecanary` đã nhận biết | **11.782/11.836** | Bỏ ở bản dẫn xuất, giữ nguyên bản tải về; không thực thi nội dung |
| Ứng viên thô sau kiểm toán | **7.746** | Đã đọc mẫu loại thêm 2 ID không phải lời giải |
| **Đầu vào corpus v1 đã chốt** | **7.744** | **7.710 Jeopardy / 34 Attack–Defense / 624 sự kiện** |

- **Phân bố theo năm** của 7.744 tệp ưu tiên: 2021: **3.450**; 2022: **1.450**; 2023: **1.413**; 2024: **794**; 2025: **419**; 2026: **218** (2026 chưa trọn kỳ).
- **Khóa phiên bản:** `dataset_new/audit/du_lieu/corpus_sha256_manifest_v1.csv` ghi SHA-256 từng tệp trong 7.744 bản dẫn xuất (44.763.877 byte); **7.603 giá trị hash khác nhau** → **141 tệp trùng nội dung** với tệp khác.
- **Bản quyền:** toàn văn chỉ lưu cục bộ, **không push lên GitHub**; repo chỉ chứa metadata, danh sách ID, mã, bảng tổng hợp và manifest băm.
- **Chất lượng:** `ok` chưa chứng minh bài là lời giải đầy đủ; có thể là tóm tắt, chỉ script hoặc liên dẫn. Các năm thiếu nội dung không đều; 2026 chưa trọn kỳ. 141 tệp trùng nội dung vẫn được tính trong thống kê v3 (ghi nhận là hạn chế).

### 4.2. Khung KA/KU, quy ước mở rộng và vai trò AI

- **Khung tham chiếu:** CSEC2017 — **8 KA / 55 KU**; `KA_KU_DEFINITIONS.md` cung cấp định nghĩa tham khảo tiếng Việt; `KA_KU_REVIEW_GUIDE.md` hướng dẫn dấu hiệu nhận diện và ranh giới gán nhãn.
- **v0 — dò từ khóa:** từ điển nhóm tự xây **254 từ/cụm từ**, **không phải** bộ 1.623 từ của bài báo; chỉ gán theo từ khóa rời.
- **v3 — thêm quy tắc ngữ cảnh:** từ điển v0 + quy tắc bổ sung trong mã Python; cho phép **đa KU**, lưu tín hiệu/evidence tự động, lưu từng ID; gộp **OSINT** vào **Human Security / Social Engineering** (không tạo KU thứ 56) và lưu `osint_signal` để truy vết.
- **Quy ước mở rộng của nhóm (không phải định nghĩa gốc CSEC2017):** đọc PCAP → `Digital Forensics`; giải Base64/hex/đổi cơ số để lấy flag → `Cryptography` theo nghĩa nhập môn; khám phá đường dẫn/nội dung web → `Implementation` theo nghĩa mở rộng.
- **Vai trò AI:** không dùng AI/LLM gán nhãn hàng loạt 7.744 bài. Trợ lý chỉ hỗ trợ thảo luận một số ca ở bước phát triển; **17 ca nhóm trao đổi** của v1 được đánh dấu riêng (`group_reviewed_not_independent`) và không áp dụng trong v3 (v3 tự động hoàn toàn), không dùng tính độ chính xác. **50 nhãn KA/KU/OSINT của phiếu kiểm định là do người rà tự điền** (theo quy ước cũ OSINT tách riêng; v3 gộp OSINT vào Social Engineering).
- **Bản thử v2 cũ:** chưa kiểm định, đã lưu trữ ngoài repo; không dùng trong kết luận.

### 4.3. Kết quả v0/v3 và phân bố thăm dò 2021–2026

| Phiên bản | Kết quả trên 7.744 bài | Cách đọc |
|---|---:|---|
| **v0** — dò từ | **2.906** bài khớp ≥1 từ (**37,53%**); 28/55 KU không có lượt khớp | Độ phủ từ khóa, không phải độ đúng |
| **v3** — quy tắc ngữ cảnh + OSINT→Human Security/Social Engineering | **4.594** bài có ≥1 KU gợi ý (**59,32%**); **3.150** bài chưa có KU; tín hiệu OSINT **166** bài (đã nằm trong Human Security/Social Engineering) | Độ phủ gợi ý, không phải độ đúng |

**Phân bố 8 KA theo v3 (số bài gợi ý / % trên 7.744):**

| KA | Số bài có KA gợi ý | % trên 7.744 bài |
|---|---:|---:|
| Data Security | **2.776** | **35,85%** |
| Software Security | **1.106** | **14,28%** |
| Component Security | **1.043** | **13,47%** |
| Connection Security | **479** | **6,19%** |
| System Security | **349** | **4,51%** |
| Human Security | **243** | **3,14%** |
| Organizational Security | **180** | **2,32%** |
| Societal Security | **1** | **0,01%** |

**Bốn KU có số bài gợi ý nhiều nhất:** Cryptography **2.052 (26,50%)**; Component Reverse Engineering **1.039 (13,42%)**; Implementation **926 (11,96%)**; Digital Forensics **678 (8,76%)**. Các tỷ lệ này dùng chung mẫu số 7.744, có thể đa nhãn, **không cộng thành 100%** và **không phải tỷ trọng lượt khớp từ khóa** như bài báo.

### 4.4. G1 — bảng thăm dò theo năm (v3, chưa kiểm định)

| Năm | URL xác định năm | Tệp có văn bản `ok` | Bài ưu tiên v3 | Ưu tiên / URL có năm | Có ≥1 KU v3 | Có KU / ưu tiên |
|---|---:|---:|---:|---:|---:|---:|
| 2021 | 6.104 | 5.270 | 3.450 | 56,52% | 2.090 | 60,58% |
| 2022 | 2.917 | 2.313 | 1.450 | 49,71% | 846 | 58,34% |
| 2023 | 2.239 | 1.968 | 1.413 | 63,11% | 794 | 56,19% |
| 2024 | 1.325 | 1.106 | 794 | 59,92% | 458 | 57,68% |
| 2025 | 667 | 627 | 419 | 62,82% | 265 | 63,25% |
| 2026* | 611 | 552 | 218 | 35,68% | 141 | 64,68% |

\* 2026 chưa trọn kỳ. Mỗi điểm là **số bài ưu tiên của năm có nhãn gợi ý / tổng bài ưu tiên cùng năm**; chưa kiểm định nhãn. Tỷ lệ này **không cùng phép đo** với tỷ trọng lượt khớp từ khóa của bài báo; biến động có thể do độ phủ văn bản hoặc lỗi quy tắc, **không được đọc là xu hướng chủ đề đã được chứng minh**. Biểu đồ: `dataset_new/audit/g1/g1_exploratory_v3.svg`.

**G3 — thể thức:** trong 7.744 tệp ưu tiên chỉ có **34 Attack–Defense** (còn lại 7.710 Jeopardy); không đủ cơ sở phân tích thống kê hai thể thức. G3 hiện chỉ ở mức **mô tả và ghi nhận giới hạn**.

### 4.5. Giới hạn của kết quả v3

- v3 là **bộ quy tắc thăm dò**, chưa được kiểm định chính thức; v3 tự động hoàn toàn (không áp dụng 17 nhãn nhóm lịch sử của v1).
- 3.150/7.744 bài chưa có KU; nguyên nhân có thể do văn bản ngắn/thiếu hoặc quy tắc bỏ sót. OSINT (166 bài) đã được gộp vào Human Security / Social Engineering, không còn lớp chỉ-OSINT.
- Các tỷ lệ KA/KU có mẫu số 7.744 bài ưu tiên, không phải toàn bộ write-up CTF 2021–2026.
- Chưa thể dùng v3 để kết luận phân bố “thực” của chủ đề hay so sánh trực tiếp với bài báo/tái hiện.

---

## 5. Giai đoạn 3 — Kiểm định mù và đối chiếu thăm dò (G2)

### 5.1. Thiết kế mẫu kiểm định 100 case

- Chọn cố định bằng seed `14020261217` từ **7.520 ID đủ điều kiện** sau khi loại **239 ID** đã xuất hiện trong các mẫu/phiếu/thảo luận trước.
- Phân bổ theo tỷ lệ năm sự kiện của corpus: **2021: 45; 2022: 19; 2023: 18; 2024: 10; 2025: 5; 2026: 3**; tổng 100 ID, **tất cả Jeopardy**.
- Người rà tự đọc văn bản, điền `text_quality`, KA, KU, `CTF_skill` (OSINT) theo quy ước lúc rà, không xem dự đoán v3/v2 trước khi khóa.
- Hướng dẫn và script: `dataset_new/audit/kiem_dinh/blind_validation_100_guide.md`, `dataset_new/make_blind_validation_sample_100.py`; danh sách 239 ID loại trừ: `blind_validation_100_excluded_ids.csv`.
- Lịch sử mẫu 120 v2 và 25 case cũ đã được lưu trữ ngoài repo, không dùng trong kết luận.

### 5.2. Bộ 50 case hiện có

- Người rà đã tự điền **50 case** của phiếu 100 case (2021: 23; 2022: 9; 2023: 12; 2024: 2; 2025: 4; **2026: 0**; tất cả Jeopardy). Các case đã điền **không cân theo năm** và đến thời điểm chốt không có case 2026.
- `text_quality` còn là văn bản tự do; tạm chia **37 `full_enough`**, **10 `summary_or_link`**, **3 `script/unclear`**; cả 50 case **chưa điền `evidence`/`notes`**.
- So sánh chuẩn hóa cách viết hoa/thường, dấu `/`→`;`, vài lỗi gõ; **không sửa nhãn gốc** trong `blind_validation_100.csv`.
- Nhãn người rà gán ≥1 KU cho **41/50 case**; v3 gợi ý ≥1 KU cho **29/50 case**. OSINT: đồng thuận tín hiệu **44/50** (người rà 7 case, v3 bật tín hiệu 1 case; v3 đã gộp OSINT vào Social Engineering nên case này được tính là FP KU theo quy ước cũ/mới). KA khớp đúng **22/50** (toàn bộ) và **19/37** (`full_enough`).

### 5.3. Kết quả đối chiếu v3

Đơn vị so sánh: **tập hợp KU tại cấp bài** (đa nhãn). TP = cả v3 và người cùng gán; FP = v3 gán thêm; FN = người gán nhưng v3 bỏ sót.

| Tập so sánh | n | Khớp đúng tập KU | TP / FP / FN | Micro Precision | Micro Recall | Micro F1 |
|---|---:|---:|---:|---:|---:|---:|
| **Tất cả 50 case đã điền** | 50 | **15 (30,0%)** | **18 / 23 / 34** | **0,439** | **0,346** | **0,387** |
| **Chỉ 37 case `full_enough`** | 37 | **12 (32,4%)** | **16 / 18 / 25** | **0,471** | **0,390** | **0,427** |

**Lưu ý bắt buộc:** đây là **đối chiếu thăm dò** giữa v3 và nhãn của một người rà, không phải precision/recall/F1 chính thức; không được nói “v3 chính xác 30%”. Đây không phải tập tập kiểm định chính thức vì v3 được phát triển sau khi nhóm đã xem các nhóm lỗi của v1 trên cùng 50 case.

### 5.4. Phân tích lỗi nổi bật của v3 (trên 50 case)

| KU | Người rà gán | v3 gán | Cùng đồng ý | Người có–v3 thiếu (FN) | v3 có–người không (FP) |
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

- v3 **vẫn bỏ sót nhiều KU** ở nhóm Implementation (web/pwn), Cryptanalysis và Digital Forensics (các bài web/pwn/forensic thường bị trống hoặc gán sang KU khác).
- v3 **vẫn gán thừa Cryptography** (8 case v3-only) và đã giảm FP `Component Reverse Engineering` còn 1 case; đồng thời tăng FP ở một số KU mới (`Identity Management` 3, `Distributed Systems Architecture` 2) và một case `Social Engineering` do quy ước OSINT cũ/mới.
- Nhãn người rà chưa được chuẩn hóa hoàn toàn (khác cách viết, một số bài dùng `Design` hoặc `Cryptography` cho chosen-plaintext), và một số case có tag CTF ghi vào `CTF_skill`; vì vậy đây chỉ là **tín hiệu định hướng sửa quy tắc**, không phải kết luận cuối cùng.
- Hướng cải tiến: ưu tiên tín hiệu ngữ cảnh cho Implementation/Cryptanalysis/Digital Forensics; thu hẹp tín hiệu Cryptography cho encoding/XOR đơn thuần; rà thủ công các rule mới và kiểm định trên **tập giữ riêng mới**.

### 5.5. Giới hạn của kiểm định 50 case

- Bộ 50 case **không cân theo năm**, không có case 2026, 2024 chỉ có 2 case; không cho ước lượng hay suy rộng cho 7.744 bài.
- Chỉ một người rà, chưa đo đồng thuận giữa hai người; nhãn chưa chuẩn hóa hoàn toàn; `text_quality` chưa chuẩn hóa về 4 mã; chưa điền `evidence`/`notes`.
- Các chỉ số P/R/F1 chỉ là **chỉ số đồng thuận thăm dò** với nhãn người rà, không phải độ chính xác của bộ phân loại.
- Nhóm đã chốt dùng kết quả hiện có của **50 case** thay vì chờ đủ 100; phần 50 case còn lại không bắt buộc phải điền thêm.

### 5.6. Mẫu mù 50 case mới cho kiểm định chính thức v3 và quy ước assisted review (20/12/2026)

- **Thiết kế:** phiếu [`dataset_new/audit/kiem_dinh/blind_validation_v3_holdout_50.csv`](dataset_new/audit/kiem_dinh/blind_validation_v3_holdout_50.csv) lấy 50 ID rút ngẫu nhiên (seed `14020261220`) từ **7.420 ID đủ điều kiện** trong corpus 7.744, sau khi loại **324 ID** đã dùng trước đó (thuộc 339 ID lịch sử); phân bổ năm **22/9/9/5/3/2** (2021–2026); cả 50 là Jeopardy; phiếu hiện để trống chú giải. Hướng dẫn: [`blind_validation_v3_holdout_50_guide.md`](dataset_new/audit/kiem_dinh/blind_validation_v3_holdout_50_guide.md); script: `make_blind_validation_v3_holdout_50.py`; sổ phân loại một file (local, có toàn văn nên không push): `phan_loai_mu_50_v3_workbook.md` tại thư mục cha của repo.
- **Mục đích:** tạo nhãn tham chiếu độc lập cho v3 trên mẫu chưa từng dùng; không dùng mẫu này để tinh chỉnh v3. Với `n=50`, đây vẫn chỉ là ước lượng thăm dò (sai số worst-case 95% khoảng ±14 điểm %) và không đủ precision/recall/F1 theo từng KU.
- **Nếu dùng LLM gợi ý nhãn (assisted review):** người rà vẫn quyết định cuối; LLM chỉ gợi ý `KA/KU/osint_signal` từ văn bản + rubric, không xem trước kết quả v3; mọi case có gợi ý phải ghi `assisted_review_<ngày>` vào `notes`; nên tách bản `_assisted` riêng. Nếu cả 50 case đều được gợi ý trước khi khóa thì **không còn tập kiểm định chính thức** và kết quả chỉ được gọi là **“đối chiếu thăm dò có hỗ trợ AI”**. Nếu chỉ một phần được hỗ trợ, báo cáo tách riêng phần không hỗ trợ và phần có hỗ trợ.
- **Hệ quả cho báo cáo:** dù có assisted review, v3 vẫn chưa được kiểm định chính thức chính thức; không gọi 59,32% là độ đúng, không gọi các chỉ số trên 50 case là precision/recall/F1 chính thức, không suy rộng cho 7.744 bài và không kết luận xu hướng 2012–2020 vs 2021–2026.

### 5.7. Kết quả G2 — 100 case mới theo assisted review (20/12/2026)

- **Mẫu:** 100 ID mới, rút ngẫu nhiên không lặp bằng seed `14020261221` từ **7.370 ID đủ điều kiện** trong corpus 7.744 (loại 374 ID trong corpus: 339 ID lịch sử và 50 ID của phiếu mù 50 case đang để trống); phân bổ năm **45/19/18/10/5/3**; cả 100 là Jeopardy. Phiếu mù 50 case (`blind_validation_v3_holdout_50.csv`) vẫn **để trống, chưa dùng LLM**, dành cho kiểm định chính thức sau.
- **Cách làm:** LLM đọc văn bản + rubric và gợi ý `text_quality`, `KA`, `KU`, `osint_signal`, `notes`, `evidence`; người rà đã kiểm tra và chốt nhãn; mọi case gắn `assisted_review_2026-12-20`. Đây là **đối chiếu thăm dò có hỗ trợ AI (assisted review)**, không phải kiểm định chính thức trên mẫu mù.
- **Khóa phiếu:** [`dataset_new/audit/kiem_dinh/g2_assisted_100_locked.csv`](dataset_new/audit/kiem_dinh/g2_assisted_100_locked.csv), SHA-256 `bca873e874063819c71dbfe175b2e656ef6be8ed26302f96fb0c551a7ae14f0d`; bảng từng case [`g2_assisted_100_comparison.csv`](dataset_new/audit/kiem_dinh/g2_assisted_100_comparison.csv); tóm tắt [`g2_assisted_100_summary.md`](dataset_new/audit/kiem_dinh/g2_assisted_100_summary.md).

| Tập so sánh | n | Khớp đúng tập KU | Khớp đúng tập KA | TP / FP / FN | Micro P | Micro R | Micro F1 | OSINT signal đồng thuận |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Tất cả 100 case mới** | 100 | **27 (27,0%)** | 38 (38,0%) | **55 / 39 / 82** | **0,585** | **0,401** | **0,476** | 93/100 |
| **Chỉ 83 case `full_enough`** | 83 | **21 (25,3%)** | 31 (37,3%) | **54 / 32 / 75** | **0,628** | **0,419** | **0,502** | 76/83 |

- Người rà chốt có ≥1 KU: **88/100**; v3 gợi ý ≥1 KU: **60/100**. Chất lượng văn bản: **83 `full_enough`**, **8 `summary_or_link`**, **7 `unclear`**, **2 `unreadable_or_blocked`**.
- **Lỗi nổi bật:** v3 bỏ sót `Implementation` (FN 36), `System Access` (11), `Cryptanalysis` (9), `Social Engineering` (6), `Digital Forensics` (5), `Data Integrity and Authentication` (3), `System Control` (3), `Component Reverse Engineering` (2), `Cryptography` (2); v3 gán thừa `Cryptography` (FP 10), `Data Integrity and Authentication` (7), `Network Services` (5), `Component Reverse Engineering` (3), `Analysis and Testing` (3), `Network Defense` (3), `Personal Data Privacy and Security` (2).
- **Giới hạn:** n=100 chỉ là mẫu thăm dò (sai số worst-case 95% khoảng ±10 điểm % cho một tỷ lệ chung), không đủ P/R/F1 tin cậy theo từng KU, không kết luận theo năm (2025–2026 chỉ 5/3 case); nhãn cuối có thể chịu ảnh hưởng của gợi ý LLM; **không** so trực tiếp với 50 case chẩn đoán cũ để nói v3 tăng/giảm độ chính xác; **không** gọi là precision/recall/F1 chính thức, không suy rộng cho 7.744 bài, không kết luận xu hướng 2012–2020 vs 2021–2026.

---

## 6. Những gì đã làm được và các phần còn thiếu

### 6.1. Đã hoàn thành

- Chuyển từ danh sách URL sang **corpus phân tích có kiểm toán**: 7.744 tệp dẫn xuất, giữ nguyên bản gốc, manifest SHA-256 từng tệp, ghi nhận 141 tệp trùng nội dung; không đưa toàn văn lên GitHub.
- Có **kết quả tái hiện 2012–2020** từ log `analysis_output_64bit.txt` và báo cáo chi tiết `BAO_CAO_TAI_HIEN_2012_2020.md`: 14.383 bài, 1.162 từ khóa, đầy đủ RQ1–RQ3 và so sánh với bài báo.
- Có định nghĩa và hướng dẫn **8 KA/55 KU**, bộ phân loại **v0/v3** giải thích được, đa KU, OSINT→Human Security/Social Engineering, có bảng từng ID và dấu vết quy tắc.
- Có **thiết kế kiểm định mù 100 case** (seed, 7.520 ID đủ điều kiện, phân bổ năm), **đối chiếu thăm dò 50 case chẩn đoán cũ** với bảng TP/FP/FN, **phiếu mù mới 50 case** (seed `14020261220`, 7.420 ID đủ điều kiện, phân bổ 22/9/9/5/3/2, hiện để trống), và **đối chiếu thăm dò có hỗ trợ AI trên 100 case mới** (assisted review, seed `14020261221`, khóa SHA-256) với bảng TP/FP/FN và tóm tắt lỗi.
- Có báo cáo, bảng/biểu đồ G1 thăm dò, tài liệu demo, README, sơ đồ luồng và tài liệu giới hạn; đã tách lịch sử các mẫu thử cũ khỏi repo.

### 6.2. Còn thiếu — phân loại theo mức ưu tiên

#### A. Phải đồng bộ trước khi nộp/bảo vệ

| Hạng mục còn thiếu | Hiện trạng | Việc cần làm / cách trình bày |
|---|---|---|
| **Dựng lại slide từ báo cáo mới** | `slidev5.md` (ngoài repo, bạn cùng nhóm giữ) và các ghi chú slide cũ chưa cập nhật số v3/tái hiện mới; không tự sửa trực tiếp `slidev5.md` | Dùng báo cáo này và dàn ý ở [Phụ lục A](#phụ-lục-a--dàn-ý-15-slide) để bạn cùng nhóm dựng lại; dùng số v3 (4.594/7.744; 15/50; 12/37) và số tái hiện từ log; giữ hai mạch số liệu tách biệt |
| **Đồng bộ tài liệu repo về trạng thái tái hiện** | Đã cập nhật các báo cáo/README chính để dẫn `BAO_CAO_TAI_HIEN_2012_2020.md` và log `dataset_new/audit/tai_hien/analysis_output_64bit.txt`; vẫn nên rà lần cuối các liên kết và câu chữ trước khi nộp | Giữ ghi chú “đã có log đầu ra, còn thiếu ID/từ điển/mã làm sạch để tái kiểm chứng đầy đủ”; rà `PROJECT_FILES.md`/slide trước khi nộp |
| **Chốt hồ sơ tái hiện từ bạn cùng nhóm** | Mới có log tổng hợp; **thiếu** danh sách ID 14.383 bài, snapshot/hash bộ từ khóa 1.162 từ, mã tải/làm sạch, lệnh chạy, phiên bản Python/SciPy/NumPy/Pandas và kiểm tra false positive | Yêu cầu bàn giao hoặc ghi rõ không còn; đối chiếu 1.580 bài thiếu so với Bảng 2 bài báo, 461 từ khóa thiếu, chênh lệch độ dài văn bản và p-value RQ2; không gọi là “tái hiện khớp tuyệt đối” khi chưa có các artifact này |
| **Tập demo và ảnh dự phòng** | Kịch bản demo đã có trong `dataset_new/HUONG_DAN_DEMO.md`; cần chạy thử cuối và chụp ảnh output | Chạy thử các lệnh demo, chụp output bảng 50 case, biểu đồ G1, phễu dữ liệu; chuẩn bị sẵn tab tài liệu khi bảo vệ |
| **Câu chữ và số liệu trên slide** | Có nguy cơ dùng lại câu cũ như “v3 chính xác 30%”, “AI phân loại 7.744 bài”, hoặc ghép số tái hiện 2012–2020 với dataset 2021–2026 | Dùng checklist số liệu và danh sách câu không được nói tại [Phụ lục C](#phụ-lục-c--checklist-số-liệu-và-câu-không-được-nói) |

#### B. Nội dung nghiên cứu còn thiếu / giới hạn đã biết

| Hạng mục | Trạng thái | Cách xử lý khi báo cáo/bảo vệ |
|---|---|---|
| **G4 — quan sát kỹ năng/thao tác** | **Chưa có** 2–3 phiếu kỹ năng minh họa (đề + lời giải + thao tác + tiêu chí) | Nêu rõ G4 là hướng phát triển; không tuyên bố đã đo được kỹ năng từ write-up |
| **G3 — so sánh Jeopardy/Attack–Defense** | Tập 7.744 chỉ có **34 Attack–Defense**; chưa có phân tích riêng/kiểm định | Chỉ trình bày mô tả và giới hạn; không khẳng định khác biệt thống kê giữa hai thể thức ở tập mới |
| **Kiểm định chính thức cho v3** | Đã có **assisted review trên 100 case mới** (27/100 khớp tập KU; khóa SHA-256) — **không phải tập kiểm định chính thức**; **phiếu mù 50 case vẫn để trống**, chưa dùng LLM; v2 và v1 cũ đã lưu trữ ngoài repo | Nếu người rà độc lập điền đủ 50 case và khóa phiếu: báo cáo “kiểm định chính thức bước đầu, thăm dò n=50”. Nếu có LLM gợi ý nhãn: ghi `assisted_review_<ngày>`, gọi là “đối chiếu thăm dò có hỗ trợ AI”, không phải tập kiểm định chính thức; không đưa ra kết luận phân bố chính thức |
| **Giới hạn của bộ 50 case** | 50 case, không cân năm (2026: 0), một người rà, nhãn chưa chuẩn hóa hoàn toàn, `text_quality` tự do, chưa có `evidence`/`notes`, chưa đo đồng thuận giữa 2 người | Luôn gọi là **đối chiếu thăm dò**; nêu rõ khi Q&A; không suy rộng cho 7.744 bài; theo quyết định nhóm không đặt nhiệm vụ bổ sung `evidence`/`notes` |
| **Kết luận xu hướng trước–sau 2020** | Không thể thực hiện đầy đủ vì thiếu toàn văn tập cũ và bộ 1.623 từ khóa gốc; tái hiện dùng 14.383 bài/1.162 từ | Không kết luận tăng/giảm; chỉ đặt hai bảng mô tả cạnh nhau kèm giới hạn khác phép đo |
| **Dữ liệu 2026 và 141 tệp trùng** | 2026 chưa trọn kỳ (218 bài ưu tiên); 141 tệp trùng nội dung vẫn được tính trong thống kê v3 | Ghi nhận là hạn chế của corpus; không suy rộng; nếu có dịp làm corpus phiên bản mới phải tách phiên bản và không trộn với corpus v1 |
| **Mẫu 100 case còn 50 case trống** | Không bắt buộc theo quyết định dùng bộ 50 case hiện có | Nếu không điền thêm, nêu rõ đây là bộ 50 case đã chốt; không gọi là mẫu 100 case đầy đủ |

#### C. Việc chỉ làm nếu còn thời gian (tùy chọn, không chặn nộp)

- Hoàn thiện thêm **2–3 phiếu G4** (nếu muốn trả lời trọn vẹn G4).
- Điền phiếu mù mới 50 case (người rà độc lập) hoặc ghi rõ nếu dùng LLM assist; đây là mẫu mới nên không dùng để sửa quy tắc v3 trên chính nó.
- Bổ sung người rà thứ hai hoặc mẫu cân theo năm cho một kiểm định mới (không sửa/nhãn lại 50 case đã dùng).
- Tinh chỉnh v3 sau khi có mẫu kiểm định mới (không tối ưu trực tiếp trên 50 case đã dùng).
- Hoàn thiện 50 case còn lại nếu muốn có mẫu 100 case; không dùng để tối ưu quy tắc trực tiếp trên chính mẫu kiểm định.

---

## 7. Kết luận và thông điệp chính

1. **Giá trị hiện tại của đồ án** là hạ tầng dữ liệu có kiểm toán, quy trình sàng lọc minh bạch, báo cáo tái hiện có log và bước kiểm định thăm dò chỉ ra lỗi của v3 — chưa phải kết luận khoa học cuối cùng về phân bố chủ đề CTF.
2. **Tái hiện 2012–2020** cho kết quả định tính tương đồng với bài báo (Data/Connection dẫn đầu, Cryptography đứng đầu KU, KU biến đổi theo năm còn KA ổn định hơn), nhưng không khớp tuyệt đối do corpus ít hơn 1.580 bài, bộ từ khóa ít hơn 461 từ và nhiều khác biệt tỷ lệ/kiểm định khác.
3. **Trên dataset 2021–2026**, v3 gợi ý KU cho 4.594/7.744 bài (59,32%) — là **độ phủ gợi ý**; 50 case đối chiếu thăm dò có 15/50 khớp đúng tập KU (12/37 trên `full_enough`), cho thấy v3 còn bỏ sót nhiều KU và còn gán thừa Cryptography/Identity Management/Distributed Systems Architecture.
4. **Điều không được khẳng định:** không gọi 59,32% là độ đúng; không gọi các P/R/F1 trên 50 case là chính thức; không suy rộng 50 case cho 7.744 bài; không kết luận chủ đề tăng/giảm so với 2012–2020; không nói AI phân loại đúng 7.744 bài.
5. **Việc còn lại trọng tâm:** đồng bộ slide/tài liệu với số liệu mới; bàn giao hồ sơ tái hiện (ID, từ điển, mã, môi trường); giữ nguyên hai mạch số liệu tách biệt; nêu rõ G3/G4 và việc kiểm định chính thức v3 còn thiếu. Các giới hạn của bộ 50 case và dữ liệu phải được nói rõ trong phần Q&A.

---

## Phụ lục A — Dàn ý 15 slide

**Thời lượng gợi ý:** ~18–20 phút cho 14 slide nội dung + 1 slide Q&A (có thể rút còn ~15 phút bằng cách gộp slide 3–4 và slide 8–9). Mỗi slide nên có **1 thông điệp chính**, không đưa quá nhiều bảng.

| Slide | Nội dung chính | Số liệu / điểm nhấn bắt buộc |
|---:|---|---|
| 1 | Trang bìa: đề tài, nhóm 9, GVHD, bài báo 2020, mốc 20/12/2026 | Nêu đây là báo cáo tổng hợp tiến độ đồ án |
| 2 | Bối cảnh & câu hỏi nghiên cứu | Write-up CTF → 8 KA/55 KU CSEC2017; tag CTF không phải KU; 2 câu hỏi: KA/KU nào? ánh xạ có đáng tin không? |
| 3 | Bài báo gốc & 4 khoảng trống G1–G4 | 15.963 bài 2012–09/10/2020; 1.623 từ khóa; 8.688/15.963 bài có từ khóa; tóm tắt RQ1–RQ3; G1–G4 |
| 4 | Quy trình đồ án 3 giai đoạn | Tái hiện 2012–2020 → dataset/phương pháp 2021–2026 → kiểm định & so sánh; nguyên tắc “độ phủ ≠ độ đúng” |
| 5 | Giai đoạn 1 — Tái hiện 2012–2020 | 14.383 bài (14.301/82); 1.162 từ khóa; 466 từ xuất hiện/696 không; 9.590 bài (66,68%) có từ khóa; Data 34,00%, Connection 23,35%, Cryptography 20,83%; RQ2 U=1243 p=0,0534; RQ3 χ² KU=37,61 p≈8,9×10⁻⁶, KA p≈1; **không khớp tuyệt đối bài báo** |
| 6 | Dataset 2021–2026 & kiểm toán | 14.713 URL → 11.836 `ok` → 7.744 (7.710/34; 624 sự kiện); 141 tệp trùng hash; canary 11.782/11.836; toàn văn không đưa lên GitHub; 2026 chưa trọn kỳ |
| 7 | Định nghĩa KA/KU & phương pháp v0/v3 | 8 KA/55 KU; v0 254 từ của nhóm (không phải 1.623 từ bài báo); v3 quy tắc ngữ cảnh, đa KU; OSINT→Human Security/Social Engineering; v3 tự động hoàn toàn |
| 8 | Kết quả v0/v3 thăm dò | v0: 2.906/7.744 (37,53%); v3: 4.594/7.744 (59,32%); 3.150 bài chưa có KU; tín hiệu OSINT 166 bài đã gộp vào Human Security / Social Engineering; top KA Data 35,85%, Software 14,28%, Component 13,47%; **độ phủ ≠ độ đúng** |
| 9 | G1 theo năm & G3 giới hạn | Bảng 2021–2026 (3.450/1.450/1.413/794/419/218); 2026* chưa trọn kỳ; không kết luận xu hướng; chỉ 34 Attack–Defense → G3 chỉ mô tả |
| 10 | Thiết kế kiểm định mù 100 case | Seed `14020261217`; 7.520 ID đủ điều kiện sau loại 239; phân bổ 45/19/18/10/5/3; đã điền 50 case (23/9/12/2/4/0); nguyên tắc mù |
| 11 | Kết quả đối chiếu 50 case | 15/50 khớp đúng tập KU (30,0%); TP/FP/FN 18/23/34; P/R/F1 0,439/0,346/0,387; 37 `full_enough`: 12/37 (32,4%), 16/18/25, 0,471/0,390/0,427; OSINT đồng thuận 44/50; **chỉ là thăm dò** |
| 12 | Phân tích lỗi v3 | Bảng FN/FP: Implementation FN 11; Cryptography FP 8; Cryptanalysis FN 8; Digital Forensics FN 7; Identity Management FP 3; Distributed Systems Architecture FP 2; CRE FP 1; hướng cải tiến trên tập giữ riêng |
| 13 | Ba mạch so sánh & giới hạn | Bảng A/B/C; khác corpus/từ điển/đơn vị đo; không kết luận trước–sau 2020; 50 case không cân năm (2026: 0), chưa `evidence`/`notes`; G3/G4/v3 còn thiếu |
| 14 | Kết luận & việc còn thiếu | Đã làm: corpus, v0/v3, tái hiện có log, kiểm định thăm dò; còn thiếu: đồng bộ slide/tài liệu, hồ sơ tái hiện (ID/từ điển/mã), G4, kiểm định chính thức v3; không kết luận quá mức |
| 15 | Q&A / tài liệu tham khảo | DOI bài báo; CSEC2017; các file `BAO_CAO_TONG_HOP_DU_AN.md`, `BAO_CAO_TAI_HIEN_2012_2020.md`, `dataset_new/FLOW_DO_AN.md`, `dataset_new/HUONG_DAN_DEMO.md`, `validation_50_filled_summary.md`; bảng Q&A dự kiến |

**Gợi ý dựng slide:**

- Slide 5 (tái hiện) và slide 11–12 (50 case) nên dùng màu/khung khác nhau để tránh người xem nhầm hai bộ số liệu.
- Mọi con số trên slide phải ghi rõ nguồn/nền: “tái hiện 2012–2020” hoặc “v3 2021–2026 thăm dò” hoặc “đối chiếu thăm dò 50 case”.
- Không chiếu toàn văn write-up tải về; demo theo `dataset_new/HUONG_DAN_DEMO.md`.
- Ba câu chốt nên xuất hiện ở slide 5/11/13 hoặc slide kết luận: **độ phủ ≠ độ đúng**, **50 case là thăm dò**, **không kết luận xu hướng trước–sau 2020**.

---

## Phụ lục B — Checklist số liệu trước khi dựng slide

- [ ] **Tái hiện 2012–2020:** 14.383 bài (14.301 Jeopardy / 82 Attack–Defense); 1.162 từ khóa; 466 xuất hiện / 696 không; 143.504 lượt khớp; 9.590 bài (66,68%) có ≥1 từ khóa; Data 34,00%, Connection 23,35%, Cryptography 20,83%; RQ2 U = 1243,0; p = 0,0534; RQ3 KU χ² = 37,6125, p = 8,876×10⁻⁶; KA χ² = 0,13356, p = 0,9999992.
- [ ] **Không nhầm 1.162 với “số từ khóa xuất hiện”:** 1.162 là kích thước bộ từ khóa tái hiện; chỉ 466 từ xuất hiện.
- [ ] **Dataset 2021–2026:** 14.713 → 11.836 → 7.744; 7.710 Jeopardy / 34 Attack–Defense; 624 sự kiện; 7.603 hash khác nhau → 141 tệp trùng; 2026: 218 bài ưu tiên (chưa trọn kỳ).
- [ ] **v0/v3:** v0 2.906/7.744 (37,53%); v3 4.594/7.744 (59,32%); 3.150 bài chưa có KU; tín hiệu OSINT 166 bài đã gộp vào Human Security / Social Engineering.
- [ ] **Kiểm định mù:** seed `14020261217`; 7.520 ID đủ điều kiện sau loại 239 ID; phân bổ 45/19/18/10/5/3; đã điền 50 case (23/9/12/2/4/0); 37 `full_enough`, 10 `summary_or_link`, 3 `script/unclear`.
- [ ] **50 case chẩn đoán cũ:** 15/50 khớp tập KU (30,0%); TP/FP/FN 18/23/34; P/R/F1 0,439/0,346/0,387; 37 `full_enough`: 12/37 (32,4%), 16/18/25, 0,471/0,390/0,427; KA 22/50 (19/37); OSINT signal đồng thuận 44/50 (v3 đã gộp OSINT vào Social Engineering); người rà có KU 41/50, v3 có KU 29/50.
- [ ] **100 case mới — assisted review:** 27/100 khớp tập KU (27,0%); TP/FP/FN 55/39/82; P/R/F1 0,585/0,401/0,476; 83 `full_enough`: 21/83 (25,3%), 54/32/75, 0,628/0,419/0,502; KA 38/100 (31/83); OSINT đồng thuận 93/100; người rà chốt có KU 88/100, v3 có KU 60/100; khóa SHA-256 `bca873e8...14f0d`. **Không gọi đây là kiểm định chính thức.**
- [ ] **Ghi rõ giới hạn:** 50 case không cân năm (2026: 0), một người rà, chưa chuẩn hóa `text_quality` về 4 mã, chưa điền `evidence`/`notes`; không gọi là precision/recall chính thức.
- [ ] **Không đưa lên slide các câu:** “v3 chính xác 30%”, “59,32% là độ đúng”, “đã kiểm định chính thức”, “AI phân loại đúng 7.744 bài”, “tái hiện khớp hoàn toàn bài báo”, “KA/KU tăng/giảm so với 2020”.
- [ ] **Không trộn số liệu** tái hiện 2012–2020 với dataset 2021–2026; không ghép hai giai đoạn thành biểu đồ xu hướng.
- [ ] **Không sửa trực tiếp `slidev5.md`** của bạn cùng nhóm nếu chưa được yêu cầu; giao nội dung qua báo cáo/dàn ý này.
- [ ] **Không push toàn văn write-up/ZIP** lên GitHub; chỉ dùng log tổng hợp, metadata, manifest và bảng tổng hợp.

---

## Phụ lục C — Nguồn và tệp dẫn chứng

- **Bài báo gốc:** DOI [10.1016/j.cose.2020.102154](https://doi.org/10.1016/j.cose.2020.102154); PDF tham khảo cục bộ `../2101.01421.pdf` (ngoài repo).
- **Khung CSEC2017:** ACM Cybersecurity Curricula 2017 — [PDF](https://www.acm.org/binaries/content/assets/education/curricula-recommendations/csec2017.pdf).
- **Báo cáo tổng hợp này:** [`BAO_CAO_TONG_HOP_DU_AN.md`](BAO_CAO_TONG_HOP_DU_AN.md) (file đang đọc).
- **Tái hiện 2012–2020:** [`BAO_CAO_TAI_HIEN_2012_2020.md`](BAO_CAO_TAI_HIEN_2012_2020.md); log gốc [`dataset_new/audit/tai_hien/analysis_output_64bit.txt`](dataset_new/audit/tai_hien/analysis_output_64bit.txt); mã phân tích [`dataset/src/writeup_analyzer.py`](dataset/src/writeup_analyzer.py); dữ liệu gốc bài báo: `dataset/data_urls_only/writeups/` (15.963 URL-only) và `dataset/data/keywords.json` (chỉ là ví dụ 1 KA/1 KU).
- **Dataset 2021–2026 & kiểm toán:** [`dataset_new/audit/du_lieu/quality_report.md`](dataset_new/audit/du_lieu/quality_report.md), `corpus_sha256_manifest_v1.csv`, `dataset_new/README.md`.
- **Định nghĩa & hướng dẫn gán nhãn:** [`dataset_new/KA_KU_DEFINITIONS.md`](dataset_new/KA_KU_DEFINITIONS.md), [`dataset_new/KA_KU_REVIEW_GUIDE.md`](dataset_new/KA_KU_REVIEW_GUIDE.md).
- **Phân loại & G1:** [`dataset_new/audit/phan_loai/classified_all_v3_exploratory.md`](dataset_new/audit/phan_loai/classified_all_v3_exploratory.md), `v3_percentages.csv`; [`dataset_new/audit/g1/g1_exploratory_v3.md`](dataset_new/audit/g1/g1_exploratory_v3.md), `g1_exploratory_v3.svg`.
- **Kiểm định 50 case chẩn đoán cũ:** [`dataset_new/audit/kiem_dinh/validation_50_filled_summary.md`](dataset_new/audit/kiem_dinh/validation_50_filled_summary.md), `validation_50_filled_comparison.csv`, `blind_validation_100.csv`, `blind_validation_100_guide.md`.
- **G2 — 100 case mới (assisted review):** [`dataset_new/audit/kiem_dinh/g2_assisted_100_summary.md`](dataset_new/audit/kiem_dinh/g2_assisted_100_summary.md), `g2_assisted_100_locked.csv`, `g2_assisted_100_comparison.csv`, `g2_assisted_100_lock.txt`; phiếu mù 50 case để trống: `blind_validation_v3_holdout_50.csv`, `blind_validation_v3_holdout_50_guide.md`.
- **Luồng, kế hoạch, demo:** [`dataset_new/FLOW_DO_AN.md`](dataset_new/FLOW_DO_AN.md), [`dataset_new/KE_HOACH_DU_AN.md`](dataset_new/KE_HOACH_DU_AN.md), [`dataset_new/HUONG_DAN_DEMO.md`](dataset_new/HUONG_DAN_DEMO.md).
- **Tài liệu tổng hợp liên quan (đã đồng bộ trạng thái tái hiện và v3):** [`BAO_CAO_DU_AN.md`](BAO_CAO_DU_AN.md), [`NT140.md`](NT140.md), [`README.md`](README.md), [`PROJECT_FILES.md`](PROJECT_FILES.md).

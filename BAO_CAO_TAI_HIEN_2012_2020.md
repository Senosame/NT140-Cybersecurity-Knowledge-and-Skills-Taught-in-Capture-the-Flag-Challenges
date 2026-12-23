# BÁO CÁO TÁI HIỆN BÀI BÁO 2012–2020

## Phân tích phân bố kiến thức an ninh mạng trong write-up CTF theo CSEC2017

**Nhóm thực hiện:** Nhóm 9 — học phần NT140.R12.ANTT<br>
**Giảng viên hướng dẫn:** Nghi Hoàng Khoa<br>
**Bài báo nền tảng:** Švábenský, Čeleda, Vykopal và Brišáková (2020), *Cybersecurity Knowledge and Skills Taught in Capture the Flag Challenges*, Elsevier Computers & Security — DOI [10.1016/j.cose.2020.102154](https://doi.org/10.1016/j.cose.2020.102154)<br>
**Nguồn kết quả:** `analysis_output_64bit.txt` — bản ghi đầu ra của lần chạy phân tích tái hiện, định dạng UTF-16 LE, 97.566 byte, 1.045 dòng; SHA-256: `c05f07b313cf63978ed5336a9eec7d1d2c07be48c151963465183142247a66d2`. Bản sao trong repo: [`dataset_new/audit/tai_hien/analysis_output_64bit.txt`](dataset_new/audit/tai_hien/analysis_output_64bit.txt).<br>
**Mã phân tích tham chiếu:** [`dataset/src/writeup_analyzer.py`](dataset/src/writeup_analyzer.py) — định dạng đầu ra của log khớp với các mục `1RQ`, `2RQ`, `3RQ`, bảng KU/KA và các kiểm định thống kê của mã này.<br>
**Ngày lập báo cáo:** 20/12/2026<br>
**Phạm vi:** write-up CTF giai đoạn 2012–2020 theo 8 KA/55 KU CSEC2017.

> **Tóm tắt:** Lần chạy tái hiện phân tích **14.383 write-up** (14.301 Jeopardy, 82 Attack–Defense) bằng bộ từ khóa tái hiện **1.162 từ khóa**, ghi nhận **143.504 lượt khớp từ khóa**; **9.590 bài (66,68%)** có ít nhất một từ khóa và **466/1.162 từ khóa** xuất hiện ít nhất một lần. Kết quả **RQ1** xếp *Data Security* (34,00%) và *Connection Security* (23,35%) lên đầu, *Cryptography* (20,83%) là KU dẫn đầu. **RQ2** cho thấy Attack–Defense có mật độ khớp từ khóa/bài cao hơn (15,55 so với 9,95), nhưng kiểm định Mann–Whitney cho U = 1243,0; p = 0,0534 — không đạt ngưỡng 0,05 trong lần chạy này. **RQ3** cho thấy phân bố KU khác biệt có ý nghĩa thống kê theo năm (χ² = 37,61; p = 8,88×10⁻⁶) trong khi phân bố KA thì không (χ² = 0,134; p = 0,999999). Đây là **kết quả tái hiện độc lập, không khớp tuyệt đối với bài báo gốc**: corpus ít hơn 1.580 bài, bộ từ khóa ít hơn 461 từ so với 1.623 từ của bài báo, nên các khác biệt về tỷ lệ chỉ mô tả hai lần đo khác nhau, **không dùng để kết luận xu hướng chủ đề** và **không trộn với dataset 2021–2026** của đồ án.

---

## 1. Mục tiêu, nguồn dữ liệu và giới hạn kiểm chứng

### 1.1. Mục tiêu của báo cáo

Báo cáo trình bày đầy đủ kết quả lần chạy tái hiện bài báo năm 2020 trên tập write-up CTF giai đoạn 2012–2020, gồm:

1. Thống kê đầu vào của tập tái hiện (số write-up theo thể thức, theo năm, độ dài văn bản, bộ từ khóa).
2. Kết quả ba câu hỏi nghiên cứu của bài báo: **RQ1** — phân bố KA/KU toàn tập; **RQ2** — so sánh Jeopardy và Attack–Defense; **RQ3** — phân bố theo năm 2012–2020.
3. Đối chiếu kết quả tái hiện với số công bố của bài báo và nêu rõ giới hạn diễn giải.
4. Danh mục những artifact cần bàn giao để chuyển từ “tái hiện độc lập có log” sang “tái hiện có thể kiểm chứng lại”.

### 1.2. Nguồn kết quả và những gì có thể kiểm chứng

Báo cáo chỉ dựa trên một tệp đầu ra duy nhất: `analysis_output_64bit.txt`. Tệp là văn bản UTF-16 LE (có BOM), xuống dòng CRLF; khi đọc sai mã hóa ở UTF-8 sẽ thấy các ký tự đan xen `NUL`. Sau khi giải mã đúng, tệp có 1.045 dòng và chứa đầy đủ các khối:

- Thống kê số lượng và độ dài write-up.
- `1RQ` — bảng 55 KU và 8 KA cho toàn bộ write-up.
- `2RQ` — bảng 55 KU và 8 KA cho Jeopardy, cho Attack–Defense, và kết quả kiểm định Mann–Whitney U.
- `3RQ` — bảng 55 KU và 8 KA cho từng năm 2012–2020, và hai kết quả kiểm định Kruskal–Wallis.

**Những gì log không chứa và chưa thể kiểm chứng từ workspace:**

| Thành phần | Trạng thái trong artifact hiện có |
|---|---|
| Toàn văn 14.383 write-up đầu vào | Không có trong log và không có trong repo; không thể tự đếm lại |
| Danh sách ID write-up của tập tái hiện | Không có trong log |
| Bộ từ khóa 1.162 từ (tệp `keywords.json` đã dùng) | Không có snapshot hay liên kết trong log; không thể đối chiếu từng từ với bài báo |
| Mã tải, làm sạch, chọn mẫu của tập tái hiện | Không có trong workspace |
| Lệnh chạy, phiên bản Python/thư viện, thời điểm chạy | Không có trong log |
| Ma trận điểm theo từng bài (M × N) | Không có trong log; chỉ có kết quả tổng hợp |
| Bước kiểm tra thủ công 80 bài của bài báo | Không có trong log; **không phải** kết quả của lần chạy này |

Vì vậy, mọi số liệu trong báo cáo được gọi là **“theo log tái hiện”**. Có thể kiểm tra tính nhất quán nội bộ của log (các phép cộng/kiểm tra ở mục 1.3), nhưng không thể từ log xác nhận lại độ chính xác của bước tải dữ liệu, bộ từ khóa hay mã phân tích.

### 1.3. Kiểm tra tính nhất quán nội bộ của log

Một số phép kiểm tra cho thấy các bảng trong log khớp nhau:

- Tổng số bài theo năm: 98 + 142 + 118 + 418 + 1.838 + 2.140 + 3.306 + 3.051 + 3.272 = **14.383**, đúng bằng tổng ở phần đầu log.
- Tổng theo thể thức: 14.301 + 82 = **14.383**.
- Tổng lượt khớp của hai thể thức: 142.229 + 1.275 = **143.504**, đúng bằng RQ1.
- Tổng số bài có từ khóa của hai thể thức: 9.530 + 60 = **9.590**, đúng bằng RQ1.
- Tổng lượt khớp theo từng năm: **143.504**; tổng số bài có từ khóa theo từng năm: **9.590**.
- Tổng tỷ trọng 55 KU trong RQ1, RQ2 (Jeopardy, Attack–Defense) và từng năm đều xấp xỉ **1,0** (100%); tổng 8 KA cũng xấp xỉ 100% (sai lệch nhỏ do làm tròn).

Các phép kiểm tra này xác nhận bước **đọc log** là đúng cấu trúc, không xác nhận chất lượng của dữ liệu đầu vào hay của mô hình từ khóa.

---

## 2. Phương pháp của lần chạy tái hiện

### 2.1. Quy trình tính điểm theo bài báo và mã nguồn tham chiếu

Theo bài báo (mục 4.3) và `dataset/src/writeup_analyzer.py`, quy trình gồm các bước:

1. **Đếm từ khóa:** với mỗi write-up, đếm số lần xuất hiện của từng từ khóa (không phân biệt hoa/thường). Với từ viết tắt ngắn, mã kiểm tra biên từ để tránh khớp chuỗi con; với từ không viết tắt, mã tìm chuỗi con trong văn bản. Kết quả là ma trận M × N (M write-up, N từ khóa).
2. **Chuẩn hóa theo từng bài — NTF:** mỗi hàng được chia cho tổng số lượt khớp của chính bài đó, để các bài dài không lấn át bài ngắn. Nhờ vậy NTF cộng trong mỗi bài bằng 1. Hàm `normalize()` trong mã loại các hàng có tổng bằng 0, nên ma trận đưa vào bước gộp chỉ còn các write-up có ít nhất một từ khóa khớp.
3. **Gộp theo KU/KA:** cộng NTF của các từ khóa thuộc từng KU; cộng KU thành KA; sau đó chia cho số hàng của ma trận, tức **số write-up có ít nhất một từ khóa trong tập đang xét** (RQ1: 9.590 bài; Jeopardy: 9.530; Attack–Defense: 60; theo từng năm: cột “Bài có ≥1 từ khóa” ở mục 3.4). Tổng 55 KU và tổng 8 KA vì vậy in ra xấp xỉ 100% trên nhóm bài có từ khóa.
4. **Biểu diễn:** các giá trị KU/KA in ra là **tỷ trọng lượt khớp từ khóa đã chuẩn hóa (NTF)** trong nhóm write-up có từ khóa, thể hiện bằng %; tổng trên 55 KU hoặc 8 KA bằng 100%. Đây **không phải** tỷ lệ bài có một KU/KA, cũng không phải độ chính xác của phân loại.

> **Lưu ý về mẫu số chuẩn hóa:** bài báo (mục 4.3.4) mô tả việc chia cho M là tổng số write-up; trong khi đó, mã nguồn công bố (`normalize()` loại hàng 0 trước khi gộp) và log tái hiện cho thấy mẫu số thực tế là số write-up **có từ khóa** (9.590 ở RQ1). Nếu lấy 14.383 làm mẫu số, tổng 8 KA sẽ chỉ còn khoảng 66,68% chứ không phải 100%. Cần ghi rõ cách tính này khi đối chiếu với bài báo và khi trình bày tỷ lệ.

### 2.2. Các kiểm định thống kê trong log

- **Anderson–Darling:** mã chạy trên ma trận để kiểm tra phân phối chuẩn trước khi chọn kiểm định phi tham số; in ra trị thống kê và giá trị tới hạn, không in p-value. Bài báo cho biết kiểm định bác bỏ mạnh giả thuyết phân phối chuẩn.
- **Mann–Whitney U:** so sánh 55 giá trị NTF cấp KU giữa nhóm Jeopardy và nhóm Attack–Defense (mỗi thể thức là một mẫu).
- **Kruskal–Wallis:** so sánh phân bố các năm 2012–2020, mỗi năm là một mẫu; mã chạy lần lượt cho 55 giá trị KU và 8 giá trị KA.

### 2.3. Một lưu ý về nhãn năm trong log

Dòng tiêu đề `3RQ - distribution over the years 2012-2019` trong log là chuỗi in cố định trong `writeup_analyzer.py`; trong khi đó, mã thực tế gọi `start_analysis(2012, 2020)` và vòng lặp chạy qua **cả năm 2020**. Kiểm tra dữ liệu trong log cho thấy có đủ 9 khối năm `2012, 2013, ..., 2020`. Báo cáo vì vậy dùng kết quả thực tế của **9 năm 2012–2020**, không dùng con số 2019 làm giới hạn. Nguồn dữ liệu gốc của bài báo chốt tại **09/10/2020**; log chỉ ghi theo năm nên không thể xác nhận mốc cắt ngày tháng của tập tái hiện.

---

## 3. Dữ liệu đầu vào của lần chạy tái hiện

### 3.1. Số lượng write-up theo thể thức

Log ghi nhận đầu vào gồm **14.383 write-up**: **14.301 Jeopardy** và **82 Attack–Defense**. So với Bảng 2 của bài báo (15.963 write-up), tập tái hiện ít hơn **1.580 bài (giảm 9,90%)**; phần thiếu tập trung chủ yếu ở Jeopardy.

| Thể thức | Bài báo gốc | Tái hiện | Chênh lệch |
|---|---:|---:|---:|
| Jeopardy | 15.879 | 14.301 | -1.578 (-9,94%) |
| Attack–Defense | 84 | 82 | -2 (-2,38%) |
| Tổng | 15.963 | 14.383 | -1.580 (-9,90%) |

*Nguồn bài báo: Bảng 2 (§4.2), giai đoạn 01/01/2012–09/10/2020.*

### 3.2. Độ dài văn bản

Log in thống kê độ dài (số ký tự) của tập tái hiện. Bài báo chỉ công bố độ dài trung bình và trung vị cho toàn tập trong phần giới hạn (§5.4): **trung bình 3.979 ký tự, trung vị 309 ký tự** — thấp hơn nhiều so với tập tái hiện. Log tái hiện không kèm phân bố độ dài theo năm hay theo nguồn tải, nên không thể xác định nguyên nhân chênh lệch.

| Tập | Min | Max | Trung bình | Trung vị |
|---|---:|---:|---:|---:|
| Toàn bộ | 4 | 703.338 | 6.689,43 | 1.970,0 |
| Jeopardy | 4 | 703.338 | 6.687,27 | 1.955,0 |
| Attack–Defense | 8 | 25.085 | 7.066,61 | 6.169,0 |

### 3.3. Số write-up theo năm

Bảng dưới so sánh số bài theo năm của tập tái hiện với Bảng 2 của bài báo. Năm 2020 trong bài báo là năm chưa trọn vẹn (chốt 09/10/2020); log tái hiện không ghi mốc cắt ngày tháng cụ thể.

| Năm | Bài báo (Jeop / AD) | Tổng gốc | Tổng tái hiện | Chênh lệch |
|---|---:|---:|---:|---:|
| 2012 | 90 / 9 | 99 | 98 | -1 (-1,0%) |
| 2013 | 145 / 3 | 148 | 142 | -6 (-4,1%) |
| 2014 | 118 / 1 | 119 | 118 | -1 (-0,8%) |
| 2015 | 419 / 0 | 419 | 418 | -1 (-0,2%) |
| 2016 | 1.927 / 4 | 1.931 | 1.838 | -93 (-4,8%) |
| 2017 | 2.499 / 15 | 2.514 | 2.140 | -374 (-14,9%) |
| 2018 | 3.919 / 21 | 3.940 | 3.306 | -634 (-16,1%) |
| 2019 | 3.153 / 17 | 3.170 | 3.051 | -119 (-3,8%) |
| 2020 | 3.609 / 14 | 3.623 | 3.272 | -351 (-9,7%) |

*Ghi chú: dấu “−” là tập tái hiện có ít bài hơn bài báo. Với 2012–2014, số bài rất nhỏ (dưới 150 bài/năm), nên tỷ lệ theo năm cần đọc thận trọng.*

### 3.4. Độ phủ từ khóa

- Bộ từ khóa của lần chạy tái hiện có **1.162 từ khóa**. Trong đó **466 từ (40,10%)** xuất hiện ít nhất một lần và **696 từ (59,90%)** không xuất hiện trong bất kỳ bài nào.
- Tổng số lượt khớp: **143.504**, tương đương **9,98 lượt/bài**.
- Số bài có ít nhất một từ khóa: **9.590/14.383 (66,68%)**.
- So với bài báo: bài báo dùng **1.623 từ khóa**, trong đó **611 từ (37,65%)** xuất hiện và **1.012 từ (62,35%)** không xuất hiện; tổng **232.160 lượt khớp**, khoảng **14,5 lượt/bài**; **8.688/15.963 (54,43%)** bài có ít nhất một từ khóa.

Bảng theo năm:

| Năm | Số bài | Bài có ≥1 từ khóa | Tỷ lệ | Lượt khớp | Lượt/bài | Từ khóa không xuất hiện (trong 1.162) |
|---|---:|---:|---:|---:|---:|---:|
| 2012 | 98 | 24 | 24,49% | 128 | 1,31 | 1.131 |
| 2013 | 142 | 45 | 31,69% | 403 | 2,84 | 1.105 |
| 2014 | 118 | 54 | 45,76% | 427 | 3,62 | 1.090 |
| 2015 | 418 | 289 | 69,14% | 2.894 | 6,92 | 1.004 |
| 2016 | 1.838 | 1.093 | 59,47% | 13.690 | 7,45 | 931 |
| 2017 | 2.140 | 1.287 | 60,14% | 15.642 | 7,31 | 903 |
| 2018 | 3.306 | 2.473 | 74,80% | 48.064 | 14,54 | 834 |
| 2019 | 3.051 | 2.107 | 69,06% | 29.418 | 9,64 | 877 |
| 2020 | 3.272 | 2.218 | 67,79% | 32.838 | 10,04 | 817 |

**Nhận xét:** Tỷ lệ bài có từ khóa trong tập tái hiện cao hơn bài báo (66,68% so với 54,43%), trong khi số lượt khớp trung bình mỗi bài lại thấp hơn (9,98 so với khoảng 14,5) và tổng lượt khớp ít hơn 88.656 lượt. Điều này cho thấy tập tái hiện không chỉ đơn giản là “bài báo bớt đi 1.580 bài”, mà còn khác về **bộ từ khóa** (1.162 so với 1.623 từ) và/hoặc **nội dung/cách làm sạch văn bản** — những khác biệt cần được kiểm tra khi bàn giao artifact.

---

## 4. RQ1 — Phân bố KA/KU trên toàn bộ tập tái hiện

### 4.1. Phân bố 8 Knowledge Areas

Bảng dưới đặt cạnh nhau kết quả tái hiện và số liệu bài báo (Hình 7). Cả hai đều là tỷ trọng NTF (theo mã nguồn, tính trên nhóm write-up có ít nhất một từ khóa khớp), nhưng khác corpus và khác bộ từ khóa, nên **không trừ hai cột để suy luận thay đổi**.

| Knowledge Area | Tái hiện (%) | Hạng tái hiện | Bài báo (%) | Hạng bài báo |
|---|---:|---:|---:|---:|
| Data Security | 34,00 | 1 | 27,56 | 1 |
| Software Security | 14,91 | 4 | 10,04 | 4 |
| Component Security | 1,65 | 7 | 8,91 | 6 |
| Connection Security | 23,35 | 2 | 19,72 | 2 |
| System Security | 7,67 | 5 | 12,71 | 3 |
| Human Security | 2,68 | 6 | 8,23 | 7 |
| Organizational Security | 14,95 | 3 | 9,87 | 5 |
| Societal Security | 0,80 | 8 | 2,96 | 8 |

**Các quan sát chính:**

- Hai KA đứng đầu ở cả hai phép đo là **Data Security** và **Connection Security**. Trong tập tái hiện, hai KA này chiếm **57,35%** tổng NTF (34,00% + 23,35%), cao hơn tổng 47,28% của bài báo (27,56% + 19,72%).
- **Organizational Security** đứng thứ 3 trong tái hiện (14,95%) nhưng thứ 5 trong bài báo (9,87%); **Software Security** gần như ngang bằng (14,91% so với 14,95%), cần tránh diễn giải quá mức thứ hạng chênh 0,04 điểm %.
- **System Security** (7,67% so với 12,71%), **Component Security** (1,65% so với 8,91%) và **Human Security** (2,68% so với 8,23%) thấp hơn đáng kể trong tập tái hiện.
- **Societal Security** thấp nhất ở cả hai (0,80% so với 2,96%).

Các khác biệt này có thể đến từ bộ từ khóa khác (1.162 so với 1.623 từ), thành phần corpus khác, hoặc khác biệt trong khâu làm sạch/chuẩn hóa văn bản; **không thể quy kết cho một nguyên nhân cụ thể chỉ từ log**.

### 4.2. Mười lăm Knowledge Units hàng đầu

| Hạng | Knowledge Unit | Knowledge Area (theo mã analyzer) | Tái hiện (%) | Bài báo (%) |
|---:|---|---|---:|---:|
| 1 | Cryptography | Data Security | 20,83 | 14,9 |
| 2 | Implementation | Software Security | 13,21 | 7,1 |
| 3 | Physical Media | Connection Security | 11,04 | — (ngoài top 10) |
| 4 | Analytical Tools | Organizational Security | 5,90 | — (ngoài top 10) |
| 5 | Secure Communication Protocols | Data Security | 5,33 | — (ngoài top 10) |
| 6 | System Control | System Security | 5,30 | 7,0 |
| 7 | Business Continuity, Disaster Recovery, and Incident Management | Organizational Security | 4,46 | 3,8 |
| 8 | Digital Forensics | Data Security | 4,36 | 6,5 |
| 9 | Network Services | Connection Security | 3,67 | 5,3 |
| 10 | Systems Administration | Organizational Security | 3,58 | — (ngoài top 10) |
| 11 | Network Defense | Connection Security | 2,53 | — (ngoài top 10) |
| 12 | Network Architecture | Connection Security | 2,37 | — (ngoài top 10) |
| 13 | Common Systems Architecture | System Security | 2,07 | — (ngoài top 10) |
| 14 | Data Integrity and Authentication | Data Security | 1,96 | — (ngoài top 10) |
| 15 | Network Implementations | Connection Security | 1,78 | 5,3 |

*Giá trị bài báo lấy từ Bảng 3 (10 KU hàng đầu); “—” nghĩa là KU không có trong top 10 của bài báo. Tên KA được suy ra từ thứ tự nhóm KU trong `writeup_analyzer.py`.*

**Các điểm tương đồng và khác biệt đáng chú ý:**

- **Cryptography** vẫn là KU đứng đầu ở cả hai (20,83% so với 14,9%); **Implementation** cũng ở top 3 (hạng 2 với 13,21% so với hạng 3 với 7,1%).
- **Physical Media** đứng thứ 3 trong tái hiện (11,04%) nhưng không có trong top 10 bài báo; **Analytical Tools** hạng 4 (5,90%) và **Systems Administration** hạng 10 (3,58%) cũng thuộc top 10 của tái hiện nhưng không có trong top 10 bài báo.
- Ngược lại, một số KU nổi bật của bài báo thấp hơn nhiều trong tập tái hiện (bảng dưới).

Bảng đối chiếu top 10 KU của bài báo với vị trí trong tập tái hiện:

| KU trong top 10 bài báo | Bài báo (%) | Hạng tái hiện | Tái hiện (%) |
|---|---:|---:|---:|
| Cryptography | 14,9 | 1 | 20,83 |
| Component Design | 8,8 | 18 | 1,02 |
| Implementation | 7,1 | 2 | 13,21 |
| System Control | 7,0 | 6 | 5,30 |
| Digital Forensics | 6,5 | 8 | 4,36 |
| Distributed Systems Architecture | 5,8 | 16 | 1,34 |
| Network Services | 5,3 | 9 | 3,67 |
| Network Implementations | 5,3 | 15 | 1,78 |
| Identity Management | 3,9 | 17 | 1,21 |
| Business Continuity, Disaster Recovery, and Incident Management | 3,8 | 7 | 4,46 |

Đáng chú ý nhất là **Component Design**: bài báo xếp hạng 2 với 8,8%, còn tập tái hiện xếp hạng 18 với 1,02%. **Distributed Systems Architecture**, **Network Implementations**, **Identity Management** cũng giảm hạng mạnh trong tập tái hiện.

### 4.3. Độ phủ 55 KU

Tất cả **55/55 KU** đều có giá trị NTF dương trong tập tái hiện (KU thấp nhất là *Component Reverse Engineering*, 0,000861%). Trong khi đó, bài báo cho biết **một KU không xuất hiện**: *Physical Interfaces and Connectors*. Trong tập tái hiện, KU này có 0,0230% (hạng 46). Sự khác biệt này một lần nữa cho thấy bộ từ khóa tái hiện không đồng nhất với bộ từ khóa gốc.

Bảng đầy đủ 55 KU (kèm giá trị Jeopardy và Attack–Defense) ở [Phụ lục A](#phụ-lục-a--toàn-bộ-55-knowledge-units).

---

## 5. RQ2 — So sánh Jeopardy và Attack–Defense

### 5.1. Quy mô và độ phủ từ khóa

| Thể thức | Số bài | Lượt khớp | Lượt/bài | Bài có ≥1 từ khóa | Tỷ lệ bài có từ khóa | Từ khóa không xuất hiện (trong 1.162) |
|---|---:|---:|---:|---:|---:|---:|
| Jeopardy | 14.301 | 142.229 | 9,95 | 9.530 | 66,64% | 698 |
| Attack–Defense | 82 | 1.275 | 15,55 | 60 | 73,17% | 1.062 |
| Toàn bộ | 14.383 | 143.504 | 9,98 | 9.590 | 66,68% | 696 |

- Nhóm **Attack–Defense** chỉ có **82 bài**, trong đó **60 bài (73,17%)** có từ khóa; mật độ khớp cao hơn Jeopardy (15,55 so với 9,95 lượt/bài) nhưng chỉ có **100/1.162 từ khóa** xuất hiện (so với 464/1.162 ở Jeopardy). Cỡ mẫu nhỏ khiến mọi so sánh thống kê theo thể thức cần đọc thận trọng.

### 5.2. Phân bố Knowledge Area theo thể thức

| Knowledge Area | Jeopardy — tái hiện (%) | Attack–Defense — tái hiện (%) | Jeopardy — bài báo (%) | Attack–Defense — bài báo (%) |
|---|---:|---:|---:|---:|
| Data Security | 34,03 | 29,65 | 27,61 | 16,83 |
| Software Security | 14,88 | 19,09 | 10,02 | 14,72 |
| Component Security | 1,65 | 0,58 | 8,94 | 2,08 |
| Connection Security | 23,35 | 23,21 | 19,66 | 32,68 |
| System Security | 7,67 | 6,86 | 12,72 | 10,96 |
| Human Security | 2,63 | 10,17 | 8,23 | 9,18 |
| Organizational Security | 14,98 | 9,85 | 9,86 | 11,38 |
| Societal Security | 0,80 | 0,58 | 2,96 | 2,17 |

*Số bài báo: Hình 8 (15.879 Jeopardy và 84 Attack–Defense).*

**Quan sát:**

- Trong tập tái hiện, **Data Security** dẫn đầu ở cả hai thể thức (Jeopardy 34,03%; Attack–Defense 29,65%), tiếp theo là **Connection Security** (23,35% và 23,21%). **Software Security** cao hơn rõ ở Attack–Defense (19,09% so với 14,88%), còn **Organizational Security** thấp hơn ở Attack–Defense (9,85% so với 14,98%).
- Trong bài báo, Attack–Defense được cho là có **Connection Security** vượt trội (32,68%) và **Data Security** đứng thứ hai (16,83%); trong tập tái hiện, Connection Security chỉ ngang Jeopardy (~23,2%) và thấp hơn Data Security. Đây là một khác biệt định tính giữa hai lần đo, có thể do khác bộ từ khóa và thành phần 82 bài Attack–Defense; không thể khẳng định thể thức nào thực sự khác biệt hơn từ một mẫu nhỏ như vậy.

### 5.3. Mười Knowledge Unit hàng đầu theo từng thể thức

| Hạng | Jeopardy — KU | Jeopardy (%) | Attack–Defense — KU | Attack–Defense (%) |
|---:|---|---:|---|---:|
| 1 | Cryptography | 20,86 | Implementation | 18,28 |
| 2 | Implementation | 13,18 | Cryptography | 15,96 |
| 3 | Physical Media | 11,07 | Network Services | 11,21 |
| 4 | Analytical Tools | 5,93 | Secure Communication Protocols | 7,26 |
| 5 | Secure Communication Protocols | 5,32 | Physical Media | 6,05 |
| 6 | System Control | 5,30 | Systems Administration | 5,92 |
| 7 | Business Continuity, Disaster Recovery, and Incident Management | 4,47 | Social Engineering | 5,07 |
| 8 | Digital Forensics | 4,37 | System Control | 4,07 |
| 9 | Network Services | 3,62 | Digital Forensics | 3,13 |
| 10 | Systems Administration | 3,57 | Identity Management | 2,83 |

Ở Jeopardy, **Cryptography** và **Implementation** vẫn dẫn đầu (20,86% và 13,18%); ở Attack–Defense, **Implementation** đứng đầu (18,28%), kế đến là **Cryptography** (15,96%) và **Network Services** (11,21%). Việc **Network Services** và **Systems Administration** tăng mạnh ở Attack–Defense trong tập tái hiện phù hợp trực giác về bài thi vận hành/hệ thống, nhưng do mẫu chỉ có 82 bài, cần xem đây là quan sát mô tả.

### 5.4. Kiểm định Mann–Whitney U

| Kiểm định | Kết quả tái hiện | Kết quả bài báo | Cách đọc |
|---|---|---|---|
| Mann–Whitney U trên 55 giá trị NTF cấp KU (Jeopardy vs Attack–Defense) | **U = 1243,0; p = 0,053376** | U = 1184; p = 0,02 | Bài báo báo cáo khác biệt có ý nghĩa ở α = 0,05; lần chạy tái hiện có p > 0,05 (sát ngưỡng), chưa bác bỏ giả thuyết phân bố bằng nhau |

Cần lưu ý: p = 0,0534 không có nghĩa “hai thể thức giống hệt nhau”; chỉ có nghĩa trong lần chạy này, ở ngưỡng 0,05, kiểm định không đủ mạnh để kết luận khác biệt. Sự khác biệt so với p = 0,02 của bài báo có thể do cỡ mẫu, bộ từ khóa và phân bố NTF khác; không nên so sánh p-value như một bằng chứng về sự thay đổi thực tế.

---

## 6. RQ3 — Phân bố KA/KU theo năm 2012–2020

### 6.1. Bảng KA theo năm

Bảng dưới là toàn bộ 8 KA theo 9 năm trong log (đơn vị: % tỷ trọng NTF; tổng mỗi hàng xấp xỉ 100% do làm tròn).

| Năm | Số bài | Lượt khớp | Lượt/bài | Bài có ≥1 từ khóa | Tỷ lệ có từ khóa | Data Security | Software Security | Component Security | Connection Security | System Security | Human Security | Organizational Security | Societal Security |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2012 | 98 | 128 | 1,31 | 24 | 24,49% | 32,49 | 14,26 | 0,60 | 22,10 | 7,26 | 5,83 | 17,46 | 0,00 |
| 2013 | 142 | 403 | 2,84 | 45 | 31,69% | 40,88 | 15,53 | 1,11 | 17,46 | 5,74 | 1,13 | 17,87 | 0,28 |
| 2014 | 118 | 427 | 3,62 | 54 | 45,76% | 29,39 | 14,52 | 0,05 | 23,49 | 7,20 | 6,04 | 17,92 | 1,40 |
| 2015 | 418 | 2.894 | 6,92 | 289 | 69,14% | 34,59 | 15,37 | 0,38 | 20,14 | 7,17 | 2,89 | 18,96 | 0,50 |
| 2016 | 1.838 | 13.690 | 7,45 | 1.093 | 59,47% | 33,78 | 12,67 | 1,24 | 22,44 | 9,75 | 2,64 | 16,40 | 1,08 |
| 2017 | 2.140 | 15.642 | 7,31 | 1.287 | 60,14% | 35,79 | 14,36 | 2,37 | 23,43 | 6,82 | 2,17 | 13,76 | 1,30 |
| 2018 | 3.306 | 48.064 | 14,54 | 2.473 | 74,80% | 33,90 | 14,53 | 1,63 | 23,47 | 9,00 | 2,81 | 13,84 | 0,82 |
| 2019 | 3.051 | 29.418 | 9,64 | 2.107 | 69,06% | 33,86 | 16,56 | 1,80 | 22,90 | 6,57 | 2,42 | 15,28 | 0,62 |
| 2020 | 3.272 | 32.838 | 10,04 | 2.218 | 67,79% | 33,26 | 15,13 | 1,52 | 24,60 | 6,81 | 2,96 | 15,18 | 0,55 |

**Quan sát:**

- **Data Security** và **Connection Security** là hai KA đứng đầu ở hầu hết các năm. Data Security dao động khoảng 29,39%–40,88%; Connection Security khoảng 17,46%–24,60%.
- **Organizational Security** cao hơn rõ ở các năm đầu (17,46% năm 2012; 17,87% năm 2013; 17,92% năm 2014; 18,96% năm 2015) so với giai đoạn 2016–2020 (13,76%–16,40%).
- **Component Security** rất thấp trong tất cả các năm (0,05%–2,37%); **Societal Security** cũng luôn dưới 1,5%.
- Các năm 2012–2014 có ít bài (98, 142, 118) và tỷ lệ bài có từ khóa thấp (24,49%–45,76%), nên tỷ lệ từng năm dễ dao động mạnh.

### 6.2. Ba KU hàng đầu theo năm

| Năm | KU hạng 1 | KU hạng 2 | KU hạng 3 |
|---|---|---|---|
| 2012 | Secure Communication Protocols — 14,31% | Network Services — 13,63% | Digital Forensics — 12,98% |
| 2013 | Cryptography — 34,10% | Implementation — 14,80% | Analytical Tools — 9,96% |
| 2014 | Implementation — 14,12% | Digital Forensics — 14,11% | Cryptography — 11,74% |
| 2015 | Cryptography — 22,58% | Implementation — 14,43% | Analytical Tools — 8,13% |
| 2016 | Cryptography — 21,17% | Implementation — 11,18% | Analytical Tools — 7,46% |
| 2017 | Cryptography — 21,62% | Implementation — 12,72% | Physical Media — 10,02% |
| 2018 | Cryptography — 19,75% | Implementation — 12,76% | Physical Media — 12,70% |
| 2019 | Cryptography — 20,79% | Implementation — 14,28% | Physical Media — 11,27% |
| 2020 | Cryptography — 21,33% | Implementation — 13,77% | Physical Media — 12,66% |

- **Cryptography** đứng đầu ở 7/9 năm (2013, 2015–2020). Năm 2012, KU dẫn đầu là **Secure Communication Protocols** (14,31%); năm 2014 là **Implementation** (14,12%), sát sau là **Digital Forensics** (14,11%).
- **Implementation** luôn có mặt trong top 3 từ 2013 trở đi; **Physical Media** vào top 3 từ 2017–2020.

### 6.3. Kiểm định Kruskal–Wallis

| Kiểm định | Kết quả tái hiện | Kết quả bài báo | Cách đọc |
|---|---|---|---|
| Kruskal–Wallis cho 55 giá trị KU qua 9 năm | **χ² = 37,6125; p = 8,876×10⁻⁶** | χ² = 25,88; p = 0,0011 | Cả hai đều bác bỏ giả thuyết các năm có cùng trung vị phân bố KU ở α = 0,05 |
| Kruskal–Wallis cho 8 giá trị KA qua 9 năm | **χ² = 0,13356; p = 0,9999992** | χ² = 0,26; p = 0,9999 | Cả hai đều không bác bỏ giả thuyết; chưa phát hiện khác biệt có ý nghĩa thống kê giữa các năm |

**Cách đọc:** Kết quả Kruskal–Wallis cho KU có ý nghĩa thống kê nhưng không cho biết năm nào khác năm nào; với 9 năm và 55 KU, cần thận trọng khi diễn giải. Kết quả này nhất quán về mặt định tính với bài báo: **có khác biệt thống kê ở cấp KU theo năm, nhưng không phát hiện khác biệt ở cấp KA**. Không được dùng bảng này để nói về giai đoạn sau 2020.

---

## 7. Đối chiếu tổng hợp với bài báo gốc

### 7.1. Bảng đối chiếu các chỉ tiêu chính

| Chỉ tiêu | Bài báo gốc (2012–2020) | Tái hiện (theo log) | Chênh lệch / nhận xét |
|---|---:|---:|---|
| Số write-up | 15.963 | 14.383 | −1.580 (−9,90%) |
| Jeopardy / Attack–Defense | 15.879 / 84 | 14.301 / 82 | −1.578 / −2 |
| Bộ từ khóa | 1.623 | 1.162 | −461 (−28,40%) |
| Từ khóa xuất hiện ít nhất một lần | 611 (37,65%) | 466 (40,10%) | −145 từ; tỷ lệ +2,45 điểm % |
| Từ khóa không xuất hiện | 1.012 (62,35%) | 696 (59,90%) | −316 từ |
| Tổng lượt khớp | 232.160 | 143.504 | −88.656 (−38,19%) |
| Lượt khớp / write-up | ~14,5 | 9,98 | −4,57 |
| Bài có ≥1 từ khóa | 8.688 (54,43%) | 9.590 (66,68%) | +12,25 điểm % |
| Độ dài trung bình / trung vị | 3.979 / 309 ký tự | 6.689,43 / 1.970 ký tự | Khác lớn; cần kiểm tra cách làm sạch/dữ liệu |
| RQ1 — top 3 KA | Data, Connection, System | Data, Connection, Organizational (Software sát sau) | Top 2 trùng; hạng 3 khác |
| RQ1 — KU đứng đầu | Cryptography (14,9%) | Cryptography (20,83%) | Cùng KU đứng đầu; mức khác |
| RQ2 — Mann–Whitney KU | U = 1184; p = 0,02 | U = 1243,0; p = 0,0534 | Bài báo có ý nghĩa ở 0,05; tái hiện không đạt ngưỡng |
| RQ3 — Kruskal–Wallis KU | χ² = 25,88; p = 0,0011 | χ² = 37,61; p = 8,88×10⁻⁶ | Cùng kết luận định tính: có khác biệt theo năm |
| RQ3 — Kruskal–Wallis KA | χ² = 0,26; p = 0,9999 | χ² = 0,134; p = 0,999999 | Cùng kết luận: không phát hiện khác biệt có ý nghĩa thống kê |
| KU không xuất hiện | 1 KU (*Physical Interfaces and Connectors*) | 0 KU (tất cả 55 KU đều dương) | Khác biệt về độ phủ từ khóa |

### 7.2. Những điểm tương đồng

1. **Cấu trúc tổng thể tương tự:** Data Security và Connection Security dẫn đầu; Cryptography là KU phổ biến nhất; Implementation nằm trong top 3.
2. **Xu hướng thống kê theo năm tương tự:** KU có khác biệt theo năm, còn KA không phát hiện khác biệt có ý nghĩa thống kê; đây là hai kết luận định tính trùng với bài báo.
3. **Cùng khung lý thuyết và cách đo:** 8 KA/55 KU CSEC2017; NTF chuẩn hóa theo từng bài; dùng kiểm định phi tham số do dữ liệu lệch.

### 7.3. Những điểm khác biệt và cách diễn giải

- **Không phải cùng đầu vào:** tập tái hiện ít hơn 1.580 write-up; phân bố theo năm cũng khác (ví dụ 2018 thiếu 634 bài, 2017 thiếu 374 bài, 2020 thiếu 351 bài).
- **Không phải cùng bộ từ khóa:** 1.162 từ so với 1.623 từ; một số KU như *Component Design*, *Distributed Systems Architecture*, *Network Implementations*, *Identity Management* giảm hạng mạnh, trong khi *Physical Media*, *Analytical Tools*, *Systems Administration* tăng hạng. Đây là dấu hiệu trực tiếp cho thấy từ điển khác có thể làm thay đổi thứ hạng KU.
- **Khác về độ dài văn bản:** trung bình/trung vị cao hơn nhiều so với bài báo, có thể do khác nguồn/nội dung tải, cách làm sạch, hoặc thành phần bài dài; log không đủ thông tin để kết luận.
- **Khác kết quả kiểm định RQ2:** p = 0,0534 so với p = 0,02. Với p sát ngưỡng và mẫu Attack–Defense nhỏ, không nên khẳng định “Attack–Defense khác/không khác” như một kết luận chắc chắn từ một lần chạy.
- **Không dùng các khác biệt này để nói chủ đề CTF đã thay đổi:** cả hai đều đo cùng giai đoạn 2012–2020; khác biệt phản ánh sự khác nhau giữa hai lần xử lý dữ liệu/từ điển, không phải xu hướng thời gian.

### 7.4. Quan hệ với dataset 2021–2026 của đồ án

Báo cáo này **chỉ** thuộc mạch **A — bài báo gốc vs bản tái hiện 2012–2020**. Không sử dụng các số liệu trên để:

- thay thế hoặc trộn với kết quả **dataset 2021–2026** (7.744 tệp dẫn xuất, phân loại thăm dò v11) trong `dataset_new/`;
- kết luận KA/KU tăng/giảm giữa 2012–2020 và 2021–2026 (khác corpus, khác từ điển, khác đơn vị đo: NTF trên từng bài so với nhãn đa KU trên từng bài);
- suy rộng cho toàn bộ write-up CTF sau 2020 hoặc cho mọi bài trên CTFtime.

---

## 8. Hạn chế và khuyến nghị

### 8.1. Hạn chế của báo cáo và lần chạy tái hiện

1. **Chưa có artifact gốc để kiểm chứng lại:** chỉ có log tổng hợp; thiếu danh sách ID, toàn văn, snapshot bộ từ khóa, mã tải/làm sạch và thông tin phiên bản môi trường.
2. **Bộ từ khóa không phải bộ gốc:** 1.162 từ so với 1.623 từ của bài báo; không rõ quy trình xây dựng, phạm vi từ và cách xử lý viết tắt/stem. Đây là nguồn sai lệch tiềm tàng lớn nhất đối với RQ1/RQ2.
3. **Corpus khác:** ít hơn 1.580 bài; khác biệt lớn về độ dài văn bản; có thể còn khác biệt về thời điểm tải, làm sạch, nguồn nội dung (CTFtime/GitHub) và thành phần thể thức.
4. **Chưa có kiểm tra thủ công false positive:** bài báo có kiểm tra 80 bài (trong 8.688 bài có từ khóa) và báo không có false positive; lần chạy tái hiện không kèm bước này. Phương pháp so khớp chuỗi con có thể tạo dương tính giả với từ đa nghĩa.
5. **Cỡ mẫu Attack–Defense nhỏ:** 82 bài, 60 bài có từ khóa; kiểm định Mann–Whitney và tỷ lệ KA của Attack–Defense không ổn định.
6. **Một số năm rất ít bài:** 2012–2014 chỉ 98–142 bài/năm, tỷ lệ bài có từ khóa dưới 50% ở 2012–2014; biến động theo năm cần đọc thận trọng. Ngoài ra, năm 2020 trong bài báo chưa trọn năm; log tái hiện không ghi rõ mốc cắt ngày.
7. **Kiểm định thống kê chỉ ở mức mặc định của analyzer:** không có kiểm tra giả định chi tiết, không hiệu chỉnh đa kiểm định, không báo cáo khoảng tin cậy/effect size; p-value phụ thuộc cỡ mẫu và không nên dùng như kết luận nhân quả.
8. **Ý nghĩa khái niệm:** “từ khóa xuất hiện trong write-up” không đồng nghĩa người học đã đạt kiến thức/kỹ năng đó; đây là hạn chế chung của phương pháp đếm từ khóa mà bài báo cũng thừa nhận.

### 8.2. Khuyến nghị trước khi đưa vào báo cáo chính thức

1. **Bàn giao đầy đủ hồ sơ tái hiện:** đề nghị bạn cùng nhóm cung cấp (hoặc ghi rõ không còn) các thành phần:
   - danh sách ID/write-up đầu vào và mã tải/làm sạch;
   - tệp `keywords.json` đã dùng (hoặc hash + mô tả cách xây dựng 1.162 từ) và mã phân tích phiên bản đã chạy;
   - lệnh chạy, thời điểm chạy, phiên bản Python/SciPy/NumPy/Pandas/termgraph;
   - nhật ký tải/lỗi và quy trình chọn mẫu theo năm/thể thức.
2. **Kiểm tra các khác biệt bất thường:** đối chiếu 1.580 bài thiếu so với Bảng 2 của bài báo theo năm; kiểm tra các bài dài bất thường (max 703.338 ký tự) và quy tắc làm sạch để giải thích độ dài trung bình/trung vị cao hơn bài báo.
3. **Đối chiếu bộ từ khóa và mẫu số chuẩn hóa:** nếu có thể, so sánh 1.162 từ với 1.623 từ gốc (hoặc mô tả vì sao thiếu 461 từ); ghi rõ đây là bộ từ khóa tái hiện, không gọi là “bộ từ khóa của bài báo”. Đồng thời xác nhận với bạn cùng nhóm cách tính mẫu số NTF (mã công bố dùng số bài có từ khóa; bài báo mô tả M là tổng số write-up) để trình bày nhất quán.
4. **Bổ sung kiểm tra thủ công:** chọn ngẫu nhiên một mẫu write-up có từ khóa để ước lượng false positive/độ tin cậy của khớp từ khóa trong tập tái hiện; không tuyên bố “không có false positive” nếu chưa làm bước này.
5. **Trình bày tách bạch:** trong báo cáo/slide, đặt kết quả tái hiện 2012–2020 thành **một mạch riêng** (“bài báo vs tái hiện”), kèm bảng ghi rõ 14.383 bài / 1.162 từ / 9.590 bài có từ khóa; không ghép với dataset 2021–2026 hoặc kết luận G2 100 case mới (assisted review).
6. **Không lặp lại các câu quá mức:** không nói “tái hiện khớp bài báo”, “đã kiểm chứng lại toàn bộ số liệu bài báo”, “chủ đề giảm/tăng so với trước 2020”, hay “tỷ lệ 34% là tỷ lệ bài có nhãn Data Security”. Luôn nói rõ đây là **tỷ trọng NTF**.

---

## 9. Kết luận

1. **Đã có kết quả tái hiện có thể đọc và kiểm tra nội bộ:** log `analysis_output_64bit.txt` ghi lại đầy đủ đầu vào 14.383 write-up, bộ từ khóa 1.162 từ, kết quả RQ1–RQ3 và các kiểm định thống kê; các tổng kiểm tra giữa các bảng khớp nhau.
2. **Kết quả định tính chính:** Data Security và Connection Security dẫn đầu; Cryptography là KU phổ biến nhất; KU khác biệt theo năm có ý nghĩa thống kê còn KA thì không — các điểm này nhất quán với bài báo.
3. **Không phải bản sao khớp tuyệt đối:** tập tái hiện ít hơn 1.580 bài, bộ từ khóa ít hơn 461 từ, nhiều tỷ lệ và thứ hạng KU khác biệt; kết quả Mann–Whitney RQ2 không đạt ngưỡng 0,05 (p = 0,0534) so với p = 0,02 của bài báo.
4. **Giá trị sử dụng:** báo cáo đủ chi tiết để đưa vào phụ lục/phần “Giai đoạn 1 — Tái hiện” của báo cáo đồ án, **với điều kiện** ghi rõ nguồn log, giới hạn artifact và không dùng để suy luận xu hướng 2021–2026.
5. **Việc cần làm tiếp:** bàn giao/đối chiếu danh sách ID, bộ từ khóa, mã làm sạch và thông tin môi trường; kiểm tra mẫu false positive; sau đó mới có thể gọi đây là tái hiện có thể kiểm chứng lại đầy đủ.

---

## Phụ lục A — Toàn bộ 55 Knowledge Units

Đơn vị: % tỷ trọng NTF (tổng mỗi cột xấp xỉ 100%). Thứ tự theo hạng trong RQ1 (toàn bộ write-up). Cột “KA” suy ra từ nhóm KU trong `writeup_analyzer.py`.

| Hạng RQ1 | Knowledge Unit | Knowledge Area | Toàn bộ (%) | Jeopardy (%) | Attack–Defense (%) |
|---:|---|---|---:|---:|---:|
| 1 | Cryptography | Data Security | 20,8270 | 20,8577 | 15,9587 |
| 2 | Implementation | Software Security | 13,2090 | 13,1771 | 18,2766 |
| 3 | Physical Media | Connection Security | 11,0407 | 11,0722 | 6,0525 |
| 4 | Analytical Tools | Organizational Security | 5,8998 | 5,9262 | 1,6983 |
| 5 | Secure Communication Protocols | Data Security | 5,3319 | 5,3198 | 7,2562 |
| 6 | System Control | System Security | 5,2957 | 5,3034 | 4,0723 |
| 7 | Business Continuity, Disaster Recovery, and Incident Management | Organizational Security | 4,4553 | 4,4711 | 1,9429 |
| 8 | Digital Forensics | Data Security | 4,3616 | 4,3693 | 3,1302 |
| 9 | Network Services | Connection Security | 3,6716 | 3,6241 | 11,2084 |
| 10 | Systems Administration | Organizational Security | 3,5838 | 3,5691 | 5,9244 |
| 11 | Network Defense | Connection Security | 2,5288 | 2,5340 | 1,6919 |
| 12 | Network Architecture | Connection Security | 2,3732 | 2,3763 | 1,8798 |
| 13 | Common Systems Architecture | System Security | 2,0718 | 2,0804 | 0,7065 |
| 14 | Data Integrity and Authentication | Data Security | 1,9575 | 1,9549 | 2,3688 |
| 15 | Network Implementations | Connection Security | 1,7792 | 1,7811 | 1,4745 |
| 16 | Distributed Systems Architecture | Connection Security | 1,3415 | 1,3470 | 0,4702 |
| 17 | Identity Management | Human Security | 1,2148 | 1,2046 | 2,8332 |
| 18 | Component Design | Component Security | 1,0151 | 1,0178 | 0,5808 |
| 19 | Social Engineering | Human Security | 0,7659 | 0,7388 | 5,0711 |
| 20 | Hardware Architecture | Connection Security | 0,5949 | 0,5963 | 0,3788 |
| 21 | Personnel Security | Organizational Security | 0,5927 | 0,5951 | 0,2181 |
| 22 | Cyber Ethics | Societal Security | 0,5434 | 0,5431 | 0,5801 |
| 23 | Information Storage Security | Data Security | 0,5266 | 0,5258 | 0,6550 |
| 24 | Cryptanalysis | Data Security | 0,4764 | 0,4794 | 0,0000 |
| 25 | Fundamental Principles | Software Security | 0,4591 | 0,4607 | 0,2112 |
| 26 | Access Control | Data Security | 0,4358 | 0,4368 | 0,2797 |
| 27 | Social and Behavioral Privacy | Human Security | 0,4279 | 0,4259 | 0,7461 |
| 28 | Analysis and Testing | Software Security | 0,3578 | 0,3599 | 0,0242 |
| 29 | Documentation | Software Security | 0,3531 | 0,3548 | 0,0758 |
| 30 | Component Testing | Component Security | 0,3173 | 0,3193 | 0,0000 |
| 31 | Component Procurement | Component Security | 0,3128 | 0,3148 | 0,0000 |
| 32 | Design | Software Security | 0,2797 | 0,2804 | 0,1754 |
| 33 | System Management | System Security | 0,2632 | 0,2517 | 2,0847 |
| 34 | Cybercrime | Societal Security | 0,1923 | 0,1935 | 0,0000 |
| 35 | Personal Data Privacy and Security | Human Security | 0,1788 | 0,1703 | 1,5182 |
| 36 | Deployment and Maintenance | Software Security | 0,1685 | 0,1678 | 0,2831 |
| 37 | Security Program Management | Organizational Security | 0,1504 | 0,1509 | 0,0709 |
| 38 | Security Operations | Organizational Security | 0,1426 | 0,1435 | 0,0000 |
| 39 | Risk Management | Organizational Security | 0,0977 | 0,0983 | 0,0000 |
| 40 | Data Privacy | Data Security | 0,0880 | 0,0885 | 0,0000 |
| 41 | Ethics | Software Security | 0,0810 | 0,0813 | 0,0439 |
| 42 | Cyber Policy | Societal Security | 0,0482 | 0,0485 | 0,0000 |
| 43 | Usable Security and Privacy | Human Security | 0,0442 | 0,0445 | 0,0000 |
| 44 | Awareness and Understanding | Human Security | 0,0244 | 0,0246 | 0,0000 |
| 45 | System Access | System Security | 0,0232 | 0,0234 | 0,0000 |
| 46 | Physical Interfaces and Connectors | Connection Security | 0,0230 | 0,0228 | 0,0575 |
| 47 | Security Governance and Policy | Organizational Security | 0,0209 | 0,0211 | 0,0000 |
| 48 | Personal Compliance with Cybersecurity ... | Human Security | 0,0192 | 0,0193 | 0,0000 |
| 49 | Cybersecurity Planning | Organizational Security | 0,0073 | 0,0073 | 0,0000 |
| 50 | Privacy | Societal Security | 0,0073 | 0,0073 | 0,0000 |
| 51 | System Testing | System Security | 0,0055 | 0,0056 | 0,0000 |
| 52 | System Thinking | System Security | 0,0053 | 0,0053 | 0,0000 |
| 53 | Cyber Law | Societal Security | 0,0043 | 0,0043 | 0,0000 |
| 54 | System Retirement | System Security | 0,0020 | 0,0020 | 0,0000 |
| 55 | Component Reverse Engineering | Component Security | 0,0009 | 0,0009 | 0,0000 |

---

## Phụ lục B — Trích các dòng khóa từ log gốc

Trích nguyên văn sau khi giải mã UTF-16 LE (bỏ qua các dòng trắng và dòng kẻ trang trí; dấu `...` là chỗ lược bỏ bảng KU/KA chi tiết):

```text
All ready and set.
len all: 14383 len jeop: 14301 len ad: 82
                min     max         mean  median
All               4  703338  6689.431412  1970.0
Jeopardy          4  703338  6687.268722  1955.0
Attack-Defense    8   25085  7066.609756  6169.0
...
1RQ - Term Frequency for all KUs and KAs.
Calculating TF values for all writeups...
	We identified 143504 keywords in 14383 writeups.
	Keywords / writeups ratio is: 9.97733435305569
	We have 9590 writeups containing keywords.
	Out of 1162 keywords, 696 were not found in any of the writeups.
...
Calculating TF values for Jeopardy writeups...
	We identified 142229 keywords in 14301 writeups.
	Keywords / writeups ratio is: 9.945388434375218
	We have 9530 writeups containing keywords.
	Out of 1162 keywords, 698 were not found in any of the writeups.
...
Calculating TF values for Attack-Defense writeups...
	We identified 1275 keywords in 82 writeups.
	Keywords / writeups ratio is: 15.548780487804878
	We have 60 writeups containing keywords.
	Out of 1162 keywords, 1062 were not found in any of the writeups.
...
Mann-Whitney U test results:
U = 1243.0 p = 0.05337617229306482
3RQ - distribution over the years 2012-2019
...
Kruskal-Wallis test results:
x^2 = 37.612518101145675 p = 8.876078204122642e-06
Kruskal-Wallis test results:
x^2 = 0.13356164383560554 p = 0.9999992143670552

Analysis finished.
```

**Ghi chú kỹ thuật khi đọc lại log:**

- Tệp gốc dùng UTF-16 LE kèm BOM; đọc bằng UTF-8 sẽ lỗi hoặc thấy ký tự NUL đan xen.
- Dòng `3RQ - distribution over the years 2012-2019` là chuỗi in cố định của mã; kết quả thực tế trong log gồm cả năm 2020 (9 khối năm từ 2012 đến 2020).
- Các dòng `x^2` tương ứng: dòng đầu là Kruskal–Wallis cho 55 KU theo năm; dòng sau là cho 8 KA theo năm.

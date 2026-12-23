# BÁO CÁO DỰ ÁN NT140

## Phân tích kiến thức và kỹ năng an ninh mạng trong write-up Capture the Flag theo CSEC2017

**Nhóm thực hiện:** Nhóm 9 — học phần NT140.R12.ANTT  
**Giảng viên hướng dẫn:** Nghi Hoàng Khoa  
**Bài báo nền tảng:** Švábenský, Čeleda, Vykopal và Brišáková, *Cybersecurity Knowledge and Skills Taught in Capture the Flag Challenges* (2020), DOI [10.1016/j.cose.2020.102154](https://doi.org/10.1016/j.cose.2020.102154)  
**Ngày cập nhật:** 23/12/2026  
**Phiên bản phân loại chốt Phần 2:** **v11** (`team_rules_v11_2026-12-22`, 122 luật ngữ cảnh)  
**Trạng thái:** kết quả phân loại là **đối chiếu thăm dò có kiểm toán**, chưa phải kiểm định chính thức; nhãn tham chiếu G3/100 ID cuối là nhãn AI chưa qua người rà chốt (`ai_full_review_not_human_verified`).

> **Tóm tắt điều hành:** Đồ án gồm hai phần tách bạch về dữ liệu và đơn vị đo. **Phần 1 (2012–2020):** tái hiện độc lập quy trình bài báo trên **14.383/15.963 write-up** (90,10%) với từ điển tái dựng **1.162 từ khóa** và analyzer gốc; kiểm toán 2.076 tệp không nội dung (14,43%), chứng minh độ nhạy của `payload` (làm giảm 11,12% tổng lượt khớp và đảo kết luận Mann–Whitney ở ngưỡng 5%). **Phần 2 (2021–2026):** xây dựng corpus **7.744 tệp dẫn xuất ưu tiên**, bộ quy tắc **v11 (122 luật ngữ cảnh)**, quét mô tả G1 **5.464/7.744 (70,56%)**, G2 in-sample **97/100**, G3 in-sample **30/34**, và kết quả chốt trên **100 ID cuối đã khóa: 34/100 khớp trọn tập KU** (28/93 bài có nhãn KU; 25/82 `full_enough`), TP/FP/FN **71/28/69**, micro F1 **59,41%**; **0/100 ID đổi nhãn** giữa v9/v10/v11.

### Ba câu chốt bắt buộc khi trình bày

1. **70,56% là độ phủ gợi ý của v11**, không phải độ đúng; 67,77% là độ phủ của mốc v4.
2. **G2 97/100 là in-sample**; kết quả 100 ID cuối (34/100) là đối chiếu thăm dò với nhãn AI chưa qua người rà chốt, không phải độ chính xác chính thức.
3. **Không suy rộng cho 7.744 bài, không kết luận xu hướng 2012–2020 so với 2021–2026.**

---

# PHẦN 1: TÁI HIỆN ĐỘC LẬP VÀ ĐÁNH GIÁ PHƯƠNG PHÁP GỐC (2012–2020)

## 1. Giới thiệu và Đặt vấn đề

### 1.1. Bối cảnh và lý do chọn đề tài

Khoảng trống nhân lực an toàn thông tin (ATTT) toàn cầu đòi hỏi các cơ sở giáo dục, tổ chức nghề nghiệp và doanh nghiệp liên tục mở rộng chương trình đào tạo chuyên sâu. Bên cạnh giáo dục chính quy với các khung chương trình chuẩn như ACM/IEEE Computing Curricula 2020 (CC2020) và Cybersecurity Curricular Guidelines 2017 (CSEC2017), các cuộc thi **Capture the Flag (CTF)** ngày càng trở nên phổ biến như một hình thức thực hành phi chính quy giúp người học rèn luyện kỹ năng tấn công – phòng thủ trong môi trường trò chơi trực tuyến. Tuy nhiên, tên loại đề quen thuộc như *Web, Pwn, Crypto, Rev, Forensics, Misc* **không phải** đơn vị kiến thức chuẩn trong chương trình đào tạo, nên mối liên hệ giữa những kỹ năng thực tế mà CTF rèn luyện với chuẩn đầu ra chính quy cần được định lượng rõ ràng.

Bài báo gốc *Cybersecurity Knowledge and Skills Taught in Capture the Flag Challenges* của Valdemar Švábenský, Pavel Čeleda, Jan Vykopal và Silvia Brišáková (Đại học Masaryk, Cộng hòa Séc; công bố trên *Elsevier Computers & Security*, 2020; DOI `10.1016/j.cose.2020.102154`; bản preprint `arXiv:2101.01421`) là một trong những nghiên cứu tiên phong giải quyết câu hỏi này bằng cách khai thác dữ liệu từ **15.963 bài giải (writeup)** của các giải CTF giai đoạn 2012–2020 và ánh xạ chúng vào khung chương trình CSEC2017.

### 1.2. Mục tiêu và phạm vi của Phần 1

Phần 1 thực hiện **tái hiện độc lập** quy trình thu thập, phân tích và kiểm định kết quả của bài báo Švábenský và cộng sự (2020) cho đúng giai đoạn nghiên cứu gốc **01/01/2012 – 09/10/2020**, nhằm trả lời ba câu hỏi nghiên cứu (RQ) của bài báo:

* **RQ1:** Phân bố các chủ đề an toàn thông tin trong các thử thách CTF như thế nào?
* **RQ2:** Phân bố chủ đề khác nhau ra sao giữa hai thể thức CTF phổ biến là Jeopardy và Attack-Defense?
* **RQ3:** Phân bố chủ đề đã biến động như thế nào qua giai đoạn 2012–2020?

> **Phạm vi tách bạch của Phần 1:** Do gói dữ liệu công khai trên Zenodo (`https://zenodo.org/records/4160585`) của tác giả không chứa toàn văn writeup (vì lý do bản quyền), không cung cấp bộ 1.623 từ khóa gốc và chỉ đính kèm bộ tải dạng khung (placeholder), Phần 1 được thiết kế như một **tái hiện độc lập** chứ không phải chạy lại nguyên vẹn toàn bộ pipeline gốc. Toàn bộ số liệu chốt trong Phần 1 được đối chiếu thống nhất theo bản chốt ngày 03/12/2026 (`input_snapshot_2026-12-03.json`) và các tệp log phân tích tương ứng (chi tiết phụ lục 55 KU và trích xuất log gốc lưu tại `BAO_CAO_TAI_HIEN_2012_2020.md`). Phần cải thiện phương pháp và mở rộng dữ liệu giai đoạn **2021–2026** được tách bạch hoàn toàn sang **Phần 2** (không trộn lẫn số liệu).

---

## 2. Cơ sở lý thuyết và Công cụ nghiên cứu

### 2.1. Capture the Flag (CTF), Writeups và cổng CTFtime.org

CTF trong an toàn thông tin là chuỗi thử thách thực hành mà người chơi hoặc đội thi cần giải quyết các bài toán kỹ thuật (như khai thác lỗ hổng web, dịch ngược mã nhị phân, phá mã, phân tích điều tra số) để tìm ra một chuỗi ký tự gọi là *flag*. Hai thể thức phổ biến nhất là:

* **Jeopardy:** Thử thách được chia theo từng mảng độc lập (như mật mã, dịch ngược, khai thác nhị phân *pwn*) với điểm số khác nhau tùy độ khó; người chơi giải cục bộ hoặc tương tác với máy chủ từ xa.
* **Attack-Defense:** Mỗi đội vận hành một bản sao mạng máy tính giống hệt nhau chứa các dịch vụ có lỗ hổng; các đội vừa phải vá lỗi để bảo vệ hệ thống của mình, vừa khai thác lỗ hổng trên hệ thống đối phương qua mạng trong khi duy trì tính sẵn sàng của dịch vụ.

*CTFtime.org* là cổng thông tin cộng đồng lớn nhất về CTF từ năm 2012, lưu trữ lịch sử sự kiện, đề bài và các bài hướng dẫn lời giải chi tiết gọi là **writeup**. Trong giai đoạn 01/01/2012 – 09/10/2020, CTFtime ghi nhận 969 sự kiện (86% Jeopardy, 12% Attack-Defense, 2% Hack Quest; 71% tổ chức trực tuyến và 29% tại chỗ), 12.952 thử thách và 23.517 writeup.

### 2.2. Khung chương trình CSEC2017 và cầu nối trả lời ý chính đề tài

Để trả lời câu hỏi trung tâm của nghiên cứu — *"Những kiến thức và kỹ năng an toàn thông tin nào được giảng dạy qua các thử thách CTF?"* — nghiên cứu sử dụng **CSEC2017** (Cybersecurity Curricular Guidelines do Joint Task Force on Cybersecurity Education của ACM/IEEE ban hành) làm **hệ quy chiếu chuẩn hóa**. Dự án **không chứng minh** mối liên hệ giữa CSEC2017 với kiến thức/kỹ năng ATTT, bởi CSEC2017 *chính là bản đồ chuẩn do chuyên gia định nghĩa sẵn* về toàn bộ kiến thức và kỹ năng ATTT cần đào tạo. Phần được đo lường thực nghiệm bằng dữ liệu là **cầu nối từ CTF đến CSEC2017 thông qua writeup**:

> **Sơ đồ cầu nối phương pháp luận:**  
> **Thử thách CTF** *(phi chính quy, ít lưu đề gốc)* $\longrightarrow$ **Writeups trên CTFtime** *(dữ liệu mô tả cách giải thực tế)* $\longrightarrow$ **Ánh xạ từ khóa vào CSEC2017** *(8 KA / 55 KU / 287 KT)* $\longrightarrow$ **Bản đồ kiến thức & kỹ năng ATTT được rèn luyện trong CTF**

CSEC2017 tổ chức tri thức ATTT theo cấu trúc phân cấp 3 tầng gồm **8 Knowledge Areas (KA)**, **55 Knowledge Units (KU)** và **287 Knowledge Topics (KT)**:

1. **Data Security:** mật mã học, điều tra số, toàn vẹn dữ liệu và xác thực.
2. **Software Security:** lập trình an toàn, kiểm thử và vòng đời phát triển phần mềm.
3. **Component Security:** bảo mật linh kiện tích hợp, thiết kế và dịch ngược thành phần.
4. **Connection Security:** dịch vụ mạng, giao thức, tấn công và phòng thủ mạng.
5. **System Security:** bảo mật hệ thống tổng thể, kiểm soát truy cập và kiểm thử xâm nhập.
6. **Human Security:** bảo vệ danh tính, dữ liệu cá nhân, kỹ nghệ xã hội (*social engineering*) và nhận thức ATTT.
7. **Organizational Security:** quản trị rủi ro, chính sách bảo mật, quản trị hệ thống và ứng cứu sự cố ở cấp tổ chức.
8. **Societal Security:** tội phạm mạng, luật pháp, đạo đức và chính sách ở cấp quốc gia/toàn cầu.

### 2.3. Mô hình phân tích văn bản và các kiểm định thống kê

Quy trình phân tích định lượng của bài báo gốc gồm bốn bước kỹ thuật:

1. **Biểu diễn Bag-of-Words và Tần suất từ khóa (TF):** Bỏ qua thứ tự từ, đếm số lần xuất hiện $c_{ij}$ của từng từ khóa $k_j$ (trong bộ $N$ từ khóa gán cố định vào từng KT $\rightarrow$ KU $\rightarrow$ KA) trên từng writeup $w_i$ để tạo ma trận thưa $C = (c_{ij})$ kích thước $M \times N$.
2. **Chuẩn hóa tần suất theo từng bài (NTF):** Để triệt tiêu thiên lệch từ các bài viết quá dài, chia mỗi giá trị $c_{ij}$ cho tổng số lượt khớp của chính writeup $w_i$ ($\sum_j c_{ij}$), đưa tổng NTF của mỗi bài có khớp về đúng 1.
3. **Tổng hợp điểm KU và KA:** Với mỗi writeup, điểm của một KU là tổng NTF các từ khóa thuộc KU đó; điểm KU và KA toàn tập là trung bình cộng trên các bài có ít nhất một lượt khớp (đảm bảo tổng 8 KA bằng 100%). Do đó, tỷ lệ phần trăm của KA/KU là **điểm tần suất chuẩn hóa trung bình**, khác với tỷ lệ tính trên tổng lượt khớp thô.
4. **Kiểm định thống kê phi tham số:** Dùng kiểm định **Anderson–Darling** kiểm tra tính chuẩn của dữ liệu (bác bỏ mạnh giả thuyết phân phối chuẩn), sau đó áp dụng **Mann–Whitney U** cho RQ2 (so sánh hai mẫu gồm 55 điểm KU của Jeopardy và Attack-Defense; không áp dụng cho KA vì cỡ mẫu 8 nhỏ hơn ngưỡng tối thiểu 20) và **Kruskal–Wallis** cho RQ3 (so sánh phân bố qua 9 năm 2012–2020 cho cả 55 KU và 8 KA).

---

## 3. Quy trình tái hiện độc lập

### 3.1. Điều kiện đầu vào và lý do cần tái hiện độc lập

Do quy định bản quyền trên CTFtime, tác giả bài báo gốc không phát hành kho toàn văn 15.963 writeup mà chỉ công bố cấu trúc thư mục chứa tệp URL (`data_urls_only/writeups/<năm>/<Jeopardy|Attack-Defense>/<id>.txt`) cùng mã nguồn phân tích `writeup_analyzer.py` và lược đồ cấu trúc `schema.json`. Bộ 1.623 từ khóa trích từ CSEC2017 không được công bố và mã tải `writeup_downloader.py` chỉ là bản giữ chỗ. Do đó, nhóm thực hiện tái hiện độc lập theo ba khâu kiểm soát chặt chẽ: thu thập lại toàn văn, tái dựng từ điển CSEC2017 và chạy lại đúng mã phân tích gốc.

### 3.2. Thu thập dữ liệu và chốt đầu vào

Nhóm xây dựng bộ tải `writeup_downloader1.py` đọc toàn bộ **15.963 tệp URL gốc** để tải lại văn bản về cấu trúc thư mục tương ứng (`data/writeups/...`). Công cụ phân tách HTML bằng `PageParser`/`HTMLParser` (bỏ các thẻ `script`, `style`, `nav`, `header`, `footer`, `form`, `noscript`, `svg`), làm sạch URL bằng `clean_text()` và giữ các tệp văn bản dài $\ge 2$ ký tự nhằm bám sát quy tắc loại bài $< 2$ ký tự ở Mục 4.2 bài báo gốc. Kết quả thu được **14.383 tệp toàn văn đọc được UTF-8** (đạt **90,10%** danh sách nguồn; gồm 14.301 Jeopardy và 82 Attack-Defense; thiếu 1.580 bài; 0 lỗi đọc UTF-8). Toàn bộ 14.383 tệp cùng mã băm SHA-256, dung lượng, số ký tự và hash của từ điển/mã nguồn được đóng băng tại `input_snapshot_2026-12-03.json` (lưu tại workspace tái hiện ngoài repo vì lý do bản quyền).

> *Lưu ý minh bạch:* Việc tải và đọc thành công UTF-8 chỉ xác nhận tệp tồn tại và mở được theo ngưỡng $\ge 2$ ký tự, không đồng nghĩa mọi tệp đều chứa nội dung lời giải đầy đủ; phần kiểm toán chất lượng corpus sẽ được lượng hóa chi tiết ở Mục 5.1.

### 3.3. Tái dựng bộ từ khóa từ CSEC2017

Nhóm đọc trực tiếp cột *Description/Curricular Guidance* của tài liệu CSEC2017 để trích xuất thuật ngữ và ánh xạ vào đúng cấu trúc 8 KA, 55 KU, 287 KT mà `writeup_analyzer.py` yêu cầu (kiểm tra hợp lệ bằng `schema.json` gốc). Bộ từ khóa chốt (`keywords2.2.json` / `data/keywords.json`) gồm **1.162 từ khóa** (hồ sơ rà soát `keywords2.2_audit.json` ghi nhận 991 từ nền tảng và 171 từ bổ sung). Vì không có bộ 1.623 từ khóa gốc để đối chiếu từng mục, sự khác biệt về độ phủ, dạng từ và cách gán KU là nguồn sai lệch có hệ thống cần theo dõi xuyên suốt quá trình phân tích.

### 3.4. Chạy bộ phân tích gốc và cơ chế thực thi trong `writeup_analyzer.py`

Nhóm giữ nguyên hoàn toàn logic `writeup_analyzer.py` của tác giả và tái tạo đúng môi trường phần mềm gốc: **Python 3.7.9 64-bit** cùng `numpy 1.17.5`, `pandas 0.25.1`, `scipy 1.3.1` và `termgraph 0.2.1`. Khi kiểm tra trực tiếp mã nguồn công khai của tác giả, nhóm ghi nhận luồng xử lý 5 bước (`count_keywords` $\rightarrow$ `find_keyword_matches` $\rightarrow$ `normalize` $\rightarrow$ `build_KU_TFs_matrix` $\rightarrow$ `build_KU_and_KA_TF_sums`) cùng hai chi tiết triển khai cốt lõi khác với mô tả khái quát trong văn bản bài báo:

* **Khớp chuỗi con và kiểm tra biên lỏng thay vì bộ tách gốc từ (stemmer):** Mục 4.3.2 bài báo mô tả tách gốc từ theo thuật toán Lovins, nhưng mã `writeup_analyzer.py` thực tế chuyển toàn bộ văn bản về chữ thường (`writeup_str.lower()`), sau đó tách thành hai nhánh:
  * *Nhánh viết tắt ngắn* (`any(letter.isupper() ...)` và `len(keyword) < 5`, hàm `check_if_abbreviation`): tìm vị trí bằng `re.finditer()` rồi chỉ kiểm tra ký tự liền trước và liền sau **không phải chữ cái** (`not .isalpha()`). Vì chữ số (`0–9`), dấu chấm (`.`) và dấu gạch ngang (`-`) đều có `isalpha() == False`, cơ chế này giải thích trực tiếp vì sao `BC`, `DR`, `IR` dễ khớp nhầm vào chuỗi hex, `Dr.` hoặc cờ dòng lệnh.
  * *Nhánh từ khóa còn lại:* đếm trực tiếp số lần xuất hiện qua `re.finditer(keyword.lower(), writeup_str)` — khớp **chuỗi con trần**, không kiểm tra ranh giới từ và không có bước tách gốc từ. Đây là nguyên nhân trực tiếp khiến chuỗi ngắn như `hub` khớp hàng nghìn lần ngay bên trong `github` trên các trang HTML điều hướng.
* **Mẫu số chuẩn hóa NTF:** Mục 4.3.4 bài báo viết chia cho tổng số writeup $M$, nhưng hàm `normalize()` trong mã gốc thực tế loại bỏ trước các dòng `row_sum == 0`, do đó phép chia `len(matrix)` ở `build_KU_and_KA_TF_sums()` chỉ lấy trung bình trên **các bài có ít nhất một lượt khớp**, khớp với việc tổng 8 KA trong Hình 7 bài báo bằng đúng 100%.

Hai lượt chạy chính được lưu log đầy đủ (đều kết thúc bằng `Analysis finished.`): lượt cơ sở dùng 1.162 từ khóa (`analysis_output_64bit.txt`) và lượt phân tích độ nhạy bỏ từ `payload` dùng 1.161 từ khóa (`analysis_output_no_payload.txt`). Ngoài ra, log của tác giả in nhãn tiêu đề cố định `"3RQ - distribution over the years 2012-2019"` nhưng thực tế mã nguồn vẫn chạy và kiểm định đầy đủ cả 9 năm **2012–2020** (đồng thời hàm `count_keywords()` mở và đọc lại tệp `keywords.json` trong mỗi vòng lặp tệp).

---

## 4. Kết quả tái hiện và Đối chiếu với bài báo gốc

### 4.1. Tổng quan dữ liệu đầu vào và đầu ra

| Hạng mục đối chiếu (giai đoạn 2012–2020) | Bài báo gốc | Tái hiện cơ sở (`keywords.json`) |
| :--- | ---: | ---: |
| **Danh sách nguồn tham chiếu** | 15.963 writeup | 15.963 tệp URL |
| **Writeup đọc được / đưa vào phân tích** | 15.963 (15.879 Jeop + 84 AD) | 14.383 (14.301 Jeop + 82 AD; 90,10%) |
| **Thiếu toàn văn** | — | 1.580 (0 lỗi đọc UTF-8) |
| **Độ dài writeup (trung vị / trung bình)** | 309 / 3.979 ký tự | 1.970 / 6.689 ký tự |
| **Quy mô từ điển (8 KA / 55 KU / 287 KT)** | 1.623 từ khóa | 1.162 từ khóa |
| **Số từ khóa xuất hiện $\ge 1$ lần** | 611 / 1.623 (37,65%; 1.012 = 0) | 466 / 1.162 (40,10%; 696 = 0) |
| **Tổng số lượt khớp từ khóa** | 232.160 | 143.504 |
| **Trung bình lượt khớp / writeup đã đọc** | ~14,54 (bài báo ghi ~14,5) | 9,98 (log: 9,9773) |
| **Writeup có $\ge 1$ lượt khớp** | 8.688 (54,43%; bài báo ghi 54%) | 9.590 (66,68%: 9.530 Jeop + 60 AD) |
| **Writeup có 0 lượt khớp** | 7.275 (45,57%) | 4.793 (33,32%) |
| **Số KU có điểm bằng 0% (Tổng / AD)** | 1 KU / 22 KU | 0 KU / 20 KU |

Một điểm đáng chú ý là bản tái hiện dùng ít từ khóa hơn (1.162 so với 1.623) và tạo ít lượt khớp hơn (143.504 so với 232.160), nhưng **tỷ lệ bài có ít nhất một lượt khớp lại cao hơn** (66,68% so với 54,43%) và độ dài trung vị bài viết cao hơn nhiều (1.970 so với 309 ký tự). Điều này phản ánh đồng thời hai yếu tố: thành phần bài viết còn tồn tại trên mạng sau nhiều năm có xu hướng dài hơn (ví dụ nhiều bài GitHub còn giữ nguyên) và một số từ khóa phổ biến/nhiễu trong bộ từ điển tái dựng đã kéo thêm nhiều bài vào nhóm có khớp. Do đó, tỷ lệ bài có khớp không thể coi là thước đo độ chính xác.

### 4.2. RQ1 — Phân bố kiến thức tổng thể (8 KA và 55 KU)

| Knowledge Area (KA) | Bài báo gốc | Tái hiện cơ sở | Chênh lệch (điểm %) | Hạng (Gốc $\rightarrow$ Tái hiện) |
| :--- | ---: | ---: | ---: | :---: |
| **Data Security** | 27,56% | 34,00% | +6,44 | #1 $\rightarrow$ #1 |
| **Connection Security** | 19,72% | 23,35% | +3,63 | #2 $\rightarrow$ #2 |
| **Organizational Security** | 9,87% | 14,95% | +5,08 | #5 $\rightarrow$ #3 |
| **Software Security** | 10,04% | 14,91% | +4,87 | #4 $\rightarrow$ #4 |
| **System Security** | 12,71% | 7,67% | −5,04 | #3 $\rightarrow$ #5 |
| **Human Security** | 8,23% | 2,68% | −5,55 | #7 $\rightarrow$ #6 |
| **Component Security** | 8,91% | 1,65% | −7,26 | #6 $\rightarrow$ #7 |
| **Societal Security** | 2,96% | 0,80% | −2,16 | #8 $\rightarrow$ #8 |

**Điểm đồng thuận cốt lõi:** Cả bài báo gốc và bản tái hiện đều xác nhận **Data Security** (#1) và **Connection Security** (#2) là hai trụ cột áp đảo trong CTF, còn **Societal Security** (#8) đứng cuối cùng. Ở cấp độ KU, **Cryptography** giữ vững vị trí số 1 ở cả hai bên (14,9% ở bài báo gốc; 20,83% ở bản tái hiện), và hai danh sách Top 10 KU có **6 mục chung** (*Cryptography*, *Implementation*, *System Control*, *Digital Forensics*, *Network Services*, và *Business Continuity, Disaster Recovery, and Incident Management*).

**Hai độ lệch lớn nhất và nguyên nhân kỹ thuật:**

* **Component Security giảm sâu (−7,26 điểm %):** Trong bài báo gốc, riêng KU *Component Design* (chủ đề *Reverse engineering*) chiếm tới 8,8% (hạng #2 toàn tập) và từ `reverse` nằm trong top 10 từ khóa. Trong bản tái hiện, *Component Design* tụt xuống hạng #18 (1,02%) và *Component Reverse Engineering* đứng cuối #55 (0,0009%), cho thấy từ điển tái dựng chưa bao phủ tương đương nhóm từ khóa dịch ngược của tác giả.
* **Organizational Security tăng mạnh lên hạng #3 (+5,08 điểm %) và Physical Media lên hạng #3 KU (11,04%):** Ba KU thuộc Organizational Security lọt Top 10 bản cơ sở gồm *Analytical Tools* (#4, 5,90%), *Business Continuity, Disaster Recovery, and Incident Management* (#7, 4,46%) và *Systems Administration* (#10, 3,58%). Kết quả kiểm tra chất lượng ở Mục 5 cho thấy cả vị trí của *Physical Media* (do từ `payload`) lẫn *BC/DR/IM* (do các viết tắt `BC`, `DR`, `IR`) đều chịu ảnh hưởng rõ rệt từ khớp sai ngữ cảnh.

### 4.3. RQ2 — So sánh thể thức Jeopardy và Attack-Defense

| Chỉ số so sánh | Bài báo gốc | Tái hiện cơ sở |
| :--- | :--- | :--- |
| **Quy mô tập có khớp** | 15.879 Jeop / 84 AD (tổng đọc) | 9.530 Jeop / 60 AD (trong 14.301 / 82 đọc được) |
| **Top 3 KA — Jeopardy** | Data (27,61%) $\rightarrow$ Connection (19,66%) $\rightarrow$ System (12,72%) | Data (34,03%) $\rightarrow$ Connection (23,35%) $\rightarrow$ Organizational (14,98%) |
| **Top 3 KA — Attack-Defense** | Connection (32,68%) $\rightarrow$ Data (16,83%) $\rightarrow$ Software (14,72%) | Data (29,65%) $\rightarrow$ Connection (23,21%) $\rightarrow$ Software (19,09%) |
| **Top KU — Attack-Defense** | Network Implementations (12,3%) | Implementation (18,28%), Cryptography (15,96%), Network Services (11,21%) |
| **Số KU = 0% ở Attack-Defense** | 22 / 55 KU | 20 / 55 KU |
| **Kiểm định Mann–Whitney U (55 điểm KU)** | $U = 1.184,\ p = 0,02$ *(có ý nghĩa ở 5%)* | $U = 1.243,0,\ p = 0,05338$ *(chưa đủ bằng chứng ở 5%)* |

Hai nghiên cứu có chung ba mảng kiến thức dẫn đầu ở Attack-Defense (*Data*, *Connection*, *Software Security*), nhưng thứ tự *Data* và *Connection* bị đảo ngược trong bản tái hiện. Ở ngưỡng ý nghĩa 5%, kiểm định Mann–Whitney U chạy trên hai mẫu 55 điểm KU của mỗi thể thức cho $p = 0,05338 > 0,05$, sát ngưỡng bác bỏ nhưng chưa đủ bằng chứng kết luận có khác biệt. Cần đặc biệt thận trọng khi diễn giải RQ2 vì Jeopardy chiếm hơn 99% dữ liệu, trong khi nhóm Attack-Defense chỉ có vỏn vẹn 60 bài có khớp nên rất nhạy với từng thay đổi nhỏ của từ điển.

### 4.4. RQ3 — Biến động phân bố kiến thức giai đoạn 2012–2020

| Kiểm định Kruskal–Wallis (9 năm: 2012–2020) | Bài báo gốc | Tái hiện cơ sở | So sánh kết luận (ngưỡng 5%) |
| :--- | :--- | :--- | :--- |
| **Cấp KU (9 mẫu $\times$ 55 điểm KU)** | $\chi^2 = 25,88,\ p = 0,0011$ | $\chi^2 = 37,6125,\ p \approx 8,88 \times 10^{-6}$ | Khớp: có khác biệt có ý nghĩa thống kê |
| **Cấp KA (9 mẫu $\times$ 8 điểm KA)** | $\chi^2 = 0,26,\ p = 0,9999$ | $\chi^2 = 0,1336,\ p \approx 0,999999$ | Khớp: chưa phát hiện khác biệt |

Về xu hướng định tính, bản tái hiện cho cùng kết luận kiểm định thống kê với bài báo gốc ở cả cấp KU và KA. Từ năm 2015 đến 2020 (khi cỡ mẫu mỗi năm ổn định ở mức lớn), *Connection Security* dao động ổn định trong khoảng **20,14–24,60%** (so với dải 17–22% của bài báo gốc), còn *Data Security* giữ quanh mức **33,26–35,79%**.

Ngược lại, các biến động mạnh ở ba năm đầu — chẳng hạn *Data Security* đạt đỉnh **40,88%** năm 2013 hay *Societal Security* bằng **0,00%** năm 2012 — chủ yếu do **cỡ mẫu có khớp quá nhỏ**: năm 2012 chỉ có **24/98**, năm 2013 có **45/142** và năm 2014 có **54/118** bài có lượt khớp (so với 1.093–2.473 bài mỗi năm giai đoạn 2016–2020). Bên cạnh đó, vì tổng điểm 8 KA mỗi năm luôn bằng 100% (giá trị trung bình cố định ở 12,5%), giá trị $p \approx 0,9999$ ở kiểm định Kruskal–Wallis cấp KA chủ yếu xác nhận việc tái hiện đúng thủ tục thống kê của bài báo hơn là bằng chứng mạnh rằng cấu trúc KA hoàn toàn bất biến.

---

## 5. Kiểm tra chất lượng dữ liệu và Phân tích độ nhạy

Nhằm đánh giá độ tin cậy của kết quả tái hiện cũng như phát hiện các điểm yếu thực chứng của quy trình gốc, nhóm tiến hành hai nhánh kiểm định độc lập trên dữ liệu đã chốt (không sửa đổi tập gốc 14.383 tệp hay log cơ sở).

### 5.1. Kiểm toán chất lượng văn bản đầu vào (Corpus)

Khi rà soát toàn bộ 14.383 tệp đã tải, nhóm xây dựng bộ tiêu chuẩn heuristic **N1–N4** (loại bỏ dòng cảnh báo `ctftimecanary` và URL, gọi phần còn lại là $R$) để phân loại các bài không chứa nội dung lời giải: **(N1)** $R$ rỗng hoàn toàn; **(N2)** trang lỗi/placeholder $\le 300$ ký tự; **(N3)** không có dấu hiệu kỹ thuật (mã nguồn, `0x…`, `flag{…}`, công cụ/khái niệm ATTT…) và có $\le 3$ từ nội dung; **(N4)** chỉ là câu chỉ dẫn tới link/video/blog với $\le 6$ từ nội dung.

Áp dụng N1–N4 cho thấy **1.852 tệp (12,88%)** rơi vào nhóm vô nghĩa — tất cả đều nằm trong nhóm dung lượng $\le 1\text{ KB}$ (trong tổng số 5.395 tệp $\le 1\text{ KB}$, còn lại **3.289 tệp** có nội dung thật `D_co_noi_dung` và **254 tệp** vùng xám `C_vung_xam`). Tỷ lệ bài vô nghĩa đặc biệt cao ở các năm đầu: **39/98 (39,8%)** năm 2012 và **53/142 (37,3%)** năm 2013. Kiểm tra sâu hơn trên **8.988 tệp $> 1\text{ KB}$** (sau khi gỡ sạch thẻ HTML/script, canary và URL) phát hiện thêm **224 tệp không chứa nội dung lời giải**:

| Phân nhóm tệp không có nội dung lời giải | Số tệp | Tỷ lệ / 14.383 | Cơ chế phát sinh và đặc điểm chính |
| :--- | ---: | ---: | :--- |
| **N1** – Rỗng sau khi bỏ `ctftimecanary` ($\le 1\text{ KB}$) | 551 | 3,83% | Trang CTFtime không có text mô tả; `writeup_downloader1.py` không xóa canary trước khi kiểm tra `len >= 2` |
| **N2** – Trang lỗi / placeholder $\le 300$ ký tự ($\le 1\text{ KB}$) | 16 | 0,11% | Trang bảo trì Logdown (4), dòng nhắc nhở mặc định của CTFtime (12); không có nhánh lọc trong downloader |
| **N3 + N4** – Chỉ nhãn, lời dẫn, credit, `Loading` ($\le 1\text{ KB}$) | 1.285 | 8,93% | Chỉ chứa nhãn/link đã bị `clean_text()` xóa URL, hoặc 27 trang render JS chỉ còn chữ `Loading` (8 B) |
| **HTML / trang lỗi $> 1\text{ KB}$** (phát hiện bổ sung) | 224 | 1,56% | 220 trang điều hướng/listing GitHub (218 có lỗi tải commit), 2 trang GitHub `Server Error`, 2 trang chủ Logdown; 100% Jeopardy |
| **Tổng cộng không có nội dung lời giải** | **2.076** | **14,43%** | **Gồm 1.852 bài N1–N4 (1.837 Jeop, 15 AD) + 224 bài HTML/lỗi $> 1\text{ KB}$ (224 Jeop, 0 AD)** |

> *Nguyên nhân từ mã nguồn tải:* Quy tắc `len >= 2` trong `writeup_downloader1.py` (dòng 303, 318) mô phỏng đúng ngưỡng $< 2$ ký tự của bài báo gốc, nhưng không xóa `ctftimecanary` trước khi kiểm tra độ dài và chưa có nhánh loại trang `Loading`, thông báo bảo trì hay trang danh mục GitHub không có bài viết.

### 5.2. Kiểm tra ngữ cảnh từ khóa thăm dò và Thí nghiệm độ nhạy bỏ `payload`

**Kiểm tra mẫu có chủ đích (`quality_sample.md`):** Gồm 6 tệp ngắn nhất (4 lời dẫn, 2 `Loading`), 8 tệp 0 lượt khớp (6 tệp có đoạn canary, đồng thời lộ dấu hiệu bỏ sót chủ đề kỹ thuật thật ở bài dịch ngược Java `2016/Jeopardy/4532.txt` và bài tính khóa riêng `2019/Jeopardy/14440.txt`) và kiểm tra ngữ cảnh **24 lượt khớp** của 4 từ nghi nhiễu (`payload`, `BC`, `DR`, `IR`). Kết quả ghi nhận **23/24 lượt sai ngữ cảnh, 1/24 chưa rõ**: toàn bộ **18/18 lượt** của `BC`/`DR`/`IR` khớp nhầm vào chuỗi hex, danh xưng `Dr.`, cờ dòng lệnh hoặc chuỗi dữ liệu; còn `payload` bị gán vào KU *Physical Media* (Connection Security) dù ngữ cảnh phổ biến trong CTF là dữ liệu khai thác hoặc tên biến.

**Thí nghiệm độ nhạy bỏ `payload` (`analysis_output_no_payload.txt`):** Khi tạo từ điển `keywords_no_payload.json` (1.161 từ, chỉ bỏ đúng `payload` khỏi *Physical Media*):
* Tổng lượt khớp giảm từ **143.504** xuống **127.541** (mất **15.963 lượt**, tương đương **11,12%**); số bài có khớp giảm từ **9.590** xuống **9.408** (182 bài mất trạng thái có khớp).
* Ở RQ1, **Physical Media** giảm **8,06 điểm %** (11,04% $\rightarrow$ 2,98%), rơi từ hạng **#3 xuống #10**; **Connection Security** tụt từ hạng **#2 (23,35%) xuống #3 (16,56%)**, nhường hạng #2 cho **Software Security (16,93%)**; **Data Security** (#1, 36,14%) và **Cryptography** (#1, 21,81%) vẫn dẫn đầu.
* Ở RQ2, trong Attack-Defense (còn 59/82 bài có khớp), *Physical Media* rơi từ #5 (6,05%) xuống #25 (0,42%), *Software Security* (19,77%) vượt *Connection Security* (18,76%) lên hạng #2; đặc biệt, **kết luận kiểm định Mann–Whitney U đảo chiều ở ngưỡng 5%** từ $p = 0,05338$ sang $U = 1.219,0,\ p = 0,03947 < 0,05$.
* Ở RQ3, hai kết luận Kruskal–Wallis theo năm vẫn giữ nguyên (KU: $\chi^2 = 42,1627,\ p \approx 1,26 \times 10^{-6}$; KA: $\chi^2 = 0,2374,\ p \approx 0,999992$).

### 5.3. Tổng hợp đối chiếu 3 mức nhiễu thực nghiệm

| Kịch bản kiểm chứng | Thành phần bị loại | Bài có khớp & Lượt khớp giảm | Tác động lên RQ1, RQ2 và RQ3 |
| :--- | :--- | :--- | :--- |
| **Loại 1.852 bài vô nghĩa $\le 1\text{ KB}$ (N1–N4)** | 1.852 tệp (12,88%; 1.837 Jeop, 15 AD) | −43 bài (100% Jeop, 0 AD); **−49 lượt (0,03%)** | Top 5 KU, Top 3 KA AD và Mann–Whitney ($U = 1.243,0,\ p = 0,05338$) **giữ nguyên**; RQ3 giữ nguyên kết luận |
| **Loại tổng 2.076 bài không nội dung** (N1–N4 + 224 HTML $> 1\text{ KB}$) | 2.076 tệp (14,43%; 2.061 Jeop, 15 AD) | −267 bài (100% Jeop, 0 AD); **−10.457 lượt (7,29%)** *(riêng 222 trang GitHub: 10.392 lượt, `hub` = 5.407)* | Connection Security giảm 23,35% $\rightarrow$ 22,26%; KU #5 đổi sang *System Control*; Mann–Whitney ($U = 1.242,0,\ p = 0,05273$) và RQ3 giữ nguyên kết luận |
| **Bỏ 1 từ khóa `payload`** | 1 / 1.162 từ khóa (0 tệp bị xóa) | −182 bài mất trạng thái khớp; **−15.963 lượt (11,12%)** | Physical Media tụt #3 $\rightarrow$ #10; Connection tụt #2 $\rightarrow$ #3; **đảo kết luận Mann–Whitney ở ngưỡng 5%** ($p = 0,03947$); RQ3 giữ nguyên |

---

## 6. Trả lời câu hỏi trung tâm và Đánh giá phương pháp tác giả

### 6.1. CTF thực sự dạy những kiến thức và kỹ năng ATTT nào? (Giai đoạn 2012–2020)

Thông qua cầu nối **CTF $\rightarrow$ Writeups $\rightarrow$ CSEC2017**, cả bài báo gốc lẫn phần tái hiện độc lập đều hội tụ ở bức tranh cốt lõi:

* **Những kiến thức và kỹ năng CTF rèn luyện mạnh nhất:** Dẫn đầu là **Data Security** (*Cryptography*, *Digital Forensics*), tiếp đến là **Connection Security** (giao thức truyền thông an toàn, dịch vụ mạng, tấn công web/mạng) và **Software Security** (lập trình an toàn, khai thác lỗi phần mềm).
* **Sự phân hóa theo thể thức:** **Jeopardy** thiên mạnh về bài toán độc lập như mật mã và điều tra số, trong khi **Attack-Defense** nhấn mạnh hơn vào kỹ năng mạng, triển khai/vá lỗi phần mềm và vận hành dịch vụ trực tiếp.
* **Khoảng trống lớn CTF đang bỏ ngỏ:** Các khía cạnh phi kỹ thuật gồm **Societal Security** (luật pháp, chính sách, đạo đức mạng) và yếu tố con người trong **Human Security** (phòng chống *phishing*, nhận thức ATTT) xuất hiện rất mờ nhạt; các mảng **phần cứng vật lý** (*Physical Interfaces and Connectors*) cũng gần như vắng bóng do đa số CTF thi trực tuyến.

### 6.2. Đánh giá ưu điểm và nhược điểm trong phương pháp của tác giả

* **Ưu điểm:** Tự động hóa quy mô lớn (~16.000 bài), minh bạch; chuẩn hóa NTF hợp lý ở cấp văn bản; chọn kiểm định phi tham số (Anderson–Darling $\rightarrow$ Mann–Whitney U, Kruskal–Wallis) đúng bản chất ma trận thưa.
* **Nhược điểm thực chứng (được chứng minh qua tái hiện và đọc mã nguồn):** Không mở bộ 1.623 từ khóa và toàn văn; kiểm tra biên lỏng ở viết tắt (`not .isalpha()`) và khớp chuỗi con trần (`re.finditer()`) cực kỳ nhạy với từ đa nghĩa và viết tắt (`payload`, `hub`, `BC`/`DR`/`IR`); ngưỡng lọc rác 2 ký tự quá lỏng; mất cân bằng Jeopardy/Attack–Defense (>99%); dữ liệu dừng ở tháng 10/2020.

Đây chính là cơ sở trực tiếp dẫn đến **Phần 2**: xây dựng quy trình làm sạch mới, thay cách khớp chuỗi con rời rạc bằng bộ luật ngữ cảnh và mở rộng dữ liệu sang giai đoạn 2021–2026.

---

---

# PHẦN 2: CẢI THIỆN PHƯƠNG PHÁP VÀ MỞ RỘNG DỮ LIỆU (2021–2026)

## 7. Ba câu hỏi nghiên cứu mở rộng (G1–G3)

Write-up CTF mô tả cách người giải tiếp cận và vượt qua thử thách, nhưng tên loại đề như *Web, Pwn, Crypto, Rev, Forensics* **không phải Knowledge Unit (KU)**. Khoảng trống mà nhóm giải quyết là thiếu một quy trình có thể kiểm toán để ánh xạ nội dung write-up 2021–2026 vào **8 Knowledge Area (KA) / 55 Knowledge Unit (KU)** của CSEC2017 và đánh giá độ tin cậy của việc ánh xạ đó.

| Mã | Câu hỏi | Trạng thái hiện tại |
|---|---|---|
| **G1** | Write-up CTF 2021–2026 thể hiện những KA/KU nào? Có thay đổi so với 2012–2020 không? | Đã có bảng quét mô tả v11 theo năm và bảng đối chiếu mô tả với bài báo. Không kết luận xu hướng 2012–2020 so với 2021–2026. |
| **G2** | Nhãn KA/KU có đúng nghĩa không; sai kiểu gì? | G2 100 case assisted review (người rà chốt): v11 khớp trọn KU 97/100, in-sample. |
| **G3** | Bộ phân loại và nhãn AI tham chiếu khác nhau ở đâu trên 34 bài Attack–Defense? | G3 34 bài, nhãn AI full review chưa qua người rà chốt: v11 khớp trọn KU 30/34 (tập KA 33/34), còn 4 bất đồng. |

---

## 8. Dataset mới 2021–2026 và kiểm toán

### 8.1. Thu thập, lọc và chốt corpus

| Bước | Số lượng | Ghi chú |
|---|---:|---|
| URL write-up đã xử lý | **14.713** | Nguồn CTFtime và một số tệp GitHub trực tiếp |
| Tệp có văn bản (`ok`) | **11.836** | Chỉ xác nhận có chữ lưu trên đĩa, không chứng nhận lời giải đầy đủ |
| Không lấy được toàn văn (`no_full_text`) | 2.004 | Trạng thái tải |
| URL ngoài giai đoạn 2021–2026 | 832 | Theo metadata sự kiện |
| HTTP 404 | 41 | Lỗi tải |
| Ứng viên thô sau kiểm toán | 7.746 | Lọc từ 11.836 tệp `ok` |
| Loại thủ công sau đọc mẫu | 2 | `33968`, `32537` |
| **Corpus dẫn xuất ưu tiên chốt** | **7.744** | **7.710 Jeopardy · 34 Attack–Defense · 624 sự kiện** |

- Phân bố theo năm của 7.744 bài: 2021: **3.450**; 2022: **1.450**; 2023: **1.413**; 2024: **794**; 2025: **419**; 2026: **218** (2026 chưa trọn kỳ).
- Độ dài sau làm sạch: trung vị **2.021 ký tự** (p10/p90: 413 / 10.340).
- **Manifest SHA-256** cho từng tệp: 7.603 hash khác nhau, phát hiện **141 tệp trùng nội dung**.
- Bản gốc và bản dẫn xuất chỉ lưu local (`dataset_new/downloaded/`, `dataset_new/analysis_ready/`), **không đưa lên Git**.

### 8.2. Làm sạch và quy tắc sàng lọc

- Phát hiện **11.782/11.836** tệp chứa đoạn `ctftimecanary`; loại đoạn này **trong bộ nhớ** khi tạo bản dẫn xuất, giữ nguyên bản gốc và không thực thi nội dung.
- Sau khi bỏ đoạn rác, phân loại 11.836 tệp:

| Nhóm sàng lọc | Tiêu chí | Số tệp | Xử lý |
|---|---|---:|---|
| `reject_short` | Dưới 40 ký tự (gồm 280 bài trống) | 840 | Loại khỏi tập ưu tiên |
| `reject_link_stub` | Có URL; còn ≤ 70 ký tự chữ/số ngoài URL và không có từ khóa bước giải quen thuộc | 2.485 | Loại khỏi tập ưu tiên |
| `review_short` | Còn 40–199 ký tự, cần duyệt riêng | 765 | Để riêng, chưa đưa vào 7.744 |
| `candidate` | Còn lại, từ 200 ký tự trở lên | **7.746** | Giữ làm ứng viên; loại thủ công 2 bài → **7.744** |

- Đọc mẫu 41 bài (phân tầng theo năm): 27/41 có bước giải rõ, 14/41 là liên kết/tóm tắt/đề bài. Mẫu nhỏ, không suy rộng.
- **7.744 là tập tệp dẫn xuất ưu tiên**, chưa xác nhận thủ công toàn bộ là lời giải đầy đủ; `ok` không đồng nghĩa có lời giải hoàn chỉnh.

---

## 9. Phương pháp và phiên bản phân loại v11

### 9.1. Khung CSEC2017 và quy ước của nhóm

- Khung **8 KA/55 KU**; một bài có thể nhận nhiều KU, KA được suy từ các KU có bằng chứng; không ép gán KU khi thiếu căn cứ.
- Không dùng tag loại đề làm KU; nhãn phải bám thao tác thực tế trong lời giải.
- **OSINT** được gộp vào **Human Security / Social Engineering**, không tạo KU thứ 56; lưu cờ `osint_signal` để truy vết.
- Quy ước mở rộng của nhóm (ghi rõ khi báo cáo):
  - Đọc PCAP/artifact để tìm chứng cứ → `Digital Forensics`.
  - Giải Base64/hex/đổi cơ số/ROT13 để lấy flag → `Cryptography` (nghĩa CTF nhập môn).
  - Khám phá đường dẫn/nội dung web → `Implementation` (nghĩa mở rộng).

### 9.2. Tiến hóa bộ phân loại

| Phiên bản | Tổng luật ngữ cảnh | Tăng thêm | Nội dung chính |
|---|---:|---:|---|
| **v4** | **62** | — | Mốc ban đầu: đa KU, OSINT → Human Security / Social Engineering |
| v5 | 65 | +3 | Bản vá, sửa lỗi, cấu hình triển khai, tra cứu `teams.json` |
| v6 | 74 | +9 | Phân biệt lỗi ứng dụng, quyền tài nguyên, xác thực dữ liệu, quyền hệ thống |
| v7 | 87 | +13 | Lọc dương tính giả do từ khóa chung; bổ sung ngữ cảnh Cryptanalysis, Implementation, Access Control, System Access, System Control, CRE tiếng Nga |
| v9 | 111 | +24 | Mở rộng Digital Forensics, Implementation, Cryptanalysis, System Access/Control, network/OSINT |
| v10 | 116 | +5 | Bổ sung luật cookie/Solidity/same-origin/bearer token |
| **v11 (chốt)** | **122** | **+6** | Mobile AES, WPA decrypt, Wiener plural, RE shorthand, buffer/checksec redirect, SSH keys access; bỏ CRE chỉ từ tín hiệu yếu trên văn bản ngắn |

- Từ điển nền `keywords_team_pilot_v0.json` có **254 từ/cụm từ**; các từ bổ sung nằm trong `V4_EXTRA_TERMS` của mã.
- **v11** được khóa SHA-256 trước đánh giá (`dataset_new/audit/v11_eval/v11_lock.txt`); kết quả khóa tại `v11_eval_result_lock.txt`.
- **32 test** hồi quy đạt (v5, v6, v7, v9, v10, v11 và downloader).
- v11 phát triển chỉ từ G2, G3 và tập chẩn đoán cũ; không dùng lỗi của 100 ID cuối để sửa luật.

---

## 10. Kết quả G1–G3 và 100 ID cuối

### 10.1. G1 — Phân bố 2021–2026 (quét mô tả v11)

- v11 gợi ý ≥1 KU cho **5.464/7.744 bài (70,56%)**; **2.280 bài** không KU; **444 bài (5,73%)** có tín hiệu OSINT.
- Theo thể thức: Jeopardy **5.434/7.710 (70,48%)**; Attack–Defense **30/34 (88,24%)**.
- Theo năm:

| Năm | Tổng bài ưu tiên | Có ≥1 KU v11 | Tỷ lệ | OSINT |
|---|---:|---:|---:|---:|
| 2021 | 3.450 | 2.407 | 69,77% | 217 |
| 2022 | 1.450 | 1.027 | 70,83% | 71 |
| 2023 | 1.413 | 1.015 | 71,83% | 63 |
| 2024 | 794 | 552 | 69,52% | 67 |
| 2025 | 419 | 299 | 71,36% | 16 |
| 2026* | 218 | 164 | 75,23% | 10 |

\* 2026 chưa trọn kỳ. Đây là **tỷ lệ bài ưu tiên được v11 gợi ý nhãn**, không phải độ đúng.

- 8 KA theo v11 (toàn tập 7.744): Data Security **2.748 (35,49%)**; Software Security **2.307 (29,79%)**; Component Security **1.143 (14,76%)**; Connection Security **124 (1,60%)**; System Security **799 (10,32%)**; Human Security **490 (6,33%)**; Organizational Security **47 (0,61%)**; Societal Security **1 (0,01%)**.
- KU nổi bật: Implementation **2.302**; Cryptography **1.596**; Component Reverse Engineering **1.140**; Digital Forensics **1.087**; Cryptanalysis **684**; System Control **510**; Social Engineering **457**; System Access **269**.
- Không kết luận xu hướng 2012–2020 so với 2021–2026 vì khác corpus, từ điển/quy tắc và đơn vị đo (tỷ lệ bài có nhãn so với tỷ trọng lượt khớp từ khóa chuẩn hóa).

### 10.2. G2 — 100 case assisted review

- 100 ID Jeopardy, seed `14020261221`, từ 7.370 ID đủ điều kiện, phân bổ năm 45/19/18/10/5/3.
- Nhãn: LLM gợi ý theo rubric, **người rà chốt** (`assisted_review_2026-12-20`). Chất lượng: 83 `full_enough`, 8 `summary_or_link`, 7 `unclear`, 2 `unreadable_or_blocked`.
- Kết quả v11 (in-sample):

| Tập | n | Khớp trọn KU | Khớp trọn KA | TP / FP / FN | Micro P / R / F1 |
|---|---:|---:|---:|---:|---:|
| Tất cả G2 | 100 | **97/100** | **98/100** | 137 / 3 / 0 | 0,9786 / 1,0000 / 0,9892 |
| 83 bài `full_enough` | 83 | **80/83** | **81/83** | 129 / 3 / 0 | 0,9773 / 1,0000 / 0,9885 |

- Trên 88 bài có ≥1 nhãn KU: **85/88** khớp trọn.
- 3 sai khác còn lại đều là gán thừa: `26520` (Access Control), `27052` (System Access), `36883` (Cryptography).
- **Xung đột nhãn:** `26517` và `26520` có nội dung giống hệt nhau nhưng phiếu G2 chỉ gán Access Control cho `26517`; một bộ quy tắc theo văn bản không thể khớp cả hai. Cần người rà lại phiếu.
- v4 trước đó 96/100 → v11 97/100; G2 đã được dùng điều chỉnh luật nên kết quả là in-sample.

### 10.3. G3 — 34 bài Attack–Defense

- 34/34 bài Attack–Defense thuộc 14 sự kiện; nhãn tham chiếu là **AI full review**, chưa qua người rà chốt.
- Chất lượng: 26 `full_enough`, 7 `summary_or_link`, 1 `script_only`.
- Kết quả v11 (in-sample):

| Tập | n | Khớp trọn KU | Khớp trọn KA | TP / FP / FN | Micro P / R / F1 |
|---|---:|---:|---:|---:|---:|
| Toàn bộ G3 | 34 | **30/34** | **33/34** | 89 / 3 / 1 | 0,9674 / 0,9889 / 0,9780 |
| 30 bài có ≥1 nhãn KU | 30 | **26/30** | — | — | — |

- 4 bất đồng còn lại: `28789` gán thừa Social Engineering; `38238` bỏ sót Access Control; `40107` và `38625` gán thừa Cryptography.
- Tiến bộ in-sample từ v4 7/34 → v7/v11 30/34; v5–v11 đã dùng G2/G3 nên không phải kiểm định độc lập.

### 10.4. 100 ID cuối đã khóa — kết quả chốt v11

- Mẫu: 100 ID mới, seed `22120261222`; loại 605 ID đã dùng, còn 7.139 ID đủ điều kiện; phân bổ năm 45/19/18/10/5/3; cả 100 Jeopardy.
- Nhãn tham chiếu: AI rà soát toàn bộ, **chưa qua người rà chốt**; 93 bài có ≥1 KU, 7 bài rỗng; chất lượng 82 `full_enough`, 10 `summary_or_link`, 7 `script_only`, 1 `unreadable_or_blocked`.
- v11 khóa trước đánh giá và chạy một lần; **0/100 ID đổi nhãn** giữa v9, v10 và v11.

| Tập | n | Khớp trọn KU | Khớp trọn KA | TP / FP / FN | Micro P / R / F1 | OSINT đồng thuận |
|---|---:|---:|---:|---:|---:|---:|
| Tất cả 100 bài | 100 | **34/100** | **46/100** | 71 / 28 / 69 | 0,7172 / 0,5071 / 0,5941 | 92/100 |
| Chỉ 82 bài `full_enough` | 82 | **25/82** | **37/82** | 61 / 25 / 61 | 0,7093 / 0,5000 / 0,5865 | 75/82 |

- 7 bài nhãn AI rỗng; v11 dự đoán rỗng đúng 6 bài (6 cặp rỗng–rỗng).
- Trên 93 bài có ≥1 nhãn KU: **28/93 (30,1%)**; trên 93 bài có ≥1 nhãn KA: **40/93 (43,0%)**.
- Theo số nhãn KU tham chiếu: 1 KU **22/54**; 2 KU **6/31**; 3 KU **0/8**.
- Lệch đúng 1 KU: 42/100 (thiếu 33, thừa 9); lệch đúng 1 KA: 38/100 (thiếu 31, thừa 7) — chỉ mô tả, không phải tiêu chí đạt.
- Nhóm 18 bài dự đoán rỗng trong 54 bài có đúng 1 KU: Implementation 7, Social Engineering 3, Digital Forensics 3, Component Reverse Engineering 3, Cryptography 1, System Control 1; tất cả không khớp từ khóa/luật nào.

---

# PHẦN 3: HẠN CHẾ, KẾT LUẬN VÀ TÀI LIỆU DẪN CHỨNG

## 11. Những gì đã làm được, chưa làm được và việc tiếp theo

### 11.1. Đã làm được

- Corpus 7.744 tệp dẫn xuất ưu tiên có manifest SHA-256, quy trình làm sạch và kiểm toán; không đưa toàn văn lên Git.
- Bộ phân loại có phiên bản, kiểm thử, khóa hash; bản chốt v11 gồm 254 từ/cụm từ nền + 122 luật ngữ cảnh.
- Hồ sơ G1, G2, G3, tái hiện 2012–2020, hồ sơ chốt và báo cáo/slide.
- Kết quả chốt trên 100 ID cuối được ghi rõ nguồn, khóa hash và giới hạn thăm dò.

### 11.2. Chưa làm được / hạn chế

- Chưa có nhãn người rà chốt cho 100 ID cuối và G3; phiếu `v9_eval_human_check.csv` chưa được điền. Chưa có nhãn vàng, chưa có đồng thuận hai người rà/Cohen's κ, chưa kiểm định thống kê.
- Không suy rộng 34/100 cho 7.744 bài; không kết luận xu hướng 2012–2020 so với 2021–2026; mẫu lệch Jeopardy, G3 chỉ 34 Attack–Defense, 2026 chưa trọn kỳ.
- Còn 765 bài 40–199 ký tự, 2.485 link-stub, 840 bài dưới 40 ký tự chưa đưa vào phân tích; 7.744 vẫn chưa xác nhận thủ công toàn bộ là lời giải đầy đủ.
- Bộ phân loại dựa trên luật thủ công chưa hiểu ngữ nghĩa như người đọc; còn bỏ sót web/OSINT/reverse/forensic và văn bản tiếng Hàn/Nhật; lỗi tập trung ở biên KU và độ phủ từ vựng.
- Hồ sơ tái hiện 2012–2020 đã bổ sung mã nguồn, từ điển, snapshot metadata/SHA-256 và log tại `repro_2012_2020/`, nhưng không chứa toàn văn 14.383 write-up do bản quyền; muốn chạy lại cần tự tải theo URL và kết quả có thể khác do nguồn thay đổi.

### 11.3. Việc tiếp theo

1. Người rà điền `dataset_new/audit/v9_eval/v9_eval_human_check.csv` để chốt nhãn tham chiếu cho 100 ID cuối.
2. Xử lý xung đột nhãn G2 `26517`/`26520`; mở rộng mẫu người rà nếu muốn suy rộng.
3. Giữ nguyên v11 làm bản chốt; không tinh chỉnh từ lỗi của 100 ID cuối.
4. Hoàn thiện hồ sơ tái hiện 2012–2020 nếu có artifact gốc; duyệt nhóm 765 bài `review_short`.

---

## 12. Tệp dẫn chứng

- Báo cáo chính: `BAO_CAO_DU_AN.md`; báo cáo tái hiện: [`BAO_CAO_TAI_HIEN_2012_2020.md`](BAO_CAO_TAI_HIEN_2012_2020.md); artifact tái hiện: `repro_2012_2020/`.
- Hồ sơ chốt: [`dataset_new/audit/CHOT_DU_AN.md`](dataset_new/audit/CHOT_DU_AN.md); kết quả 100 ID cuối: [`dataset_new/audit/KET_QUA_BENCHMARK_100_ID_CUOI.md`](dataset_new/audit/KET_QUA_BENCHMARK_100_ID_CUOI.md).
- G1: [`dataset_new/audit/g1/g1_exploratory_v11.md`](dataset_new/audit/g1/g1_exploratory_v11.md), [`g1_ka_theo_nam_v11.md`](dataset_new/audit/g1/g1_ka_theo_nam_v11.md), [`g1_doi_chieu_mo_ta_bai_bao.md`](dataset_new/audit/g1/g1_doi_chieu_mo_ta_bai_bao.md).
- G2: [`dataset_new/audit/kiem_dinh/g2_assisted_100_summary.md`](dataset_new/audit/kiem_dinh/g2_assisted_100_summary.md).
- G3: [`dataset_new/audit/g3/g3_overview.md`](dataset_new/audit/g3/g3_overview.md), [`g3_full_review_summary.md`](dataset_new/audit/g3/g3_full_review_summary.md).
- Kiểm toán dữ liệu: [`dataset_new/audit/du_lieu/quality_report.md`](dataset_new/audit/du_lieu/quality_report.md).
- Phân loại v11 toàn corpus: [`dataset_new/audit/phan_loai/classified_all_v11.md`](dataset_new/audit/phan_loai/classified_all_v11.md).
- Đánh giá 100 ID cuối: [`dataset_new/audit/v11_eval/v11_eval_summary.md`](dataset_new/audit/v11_eval/v11_eval_summary.md).
- Định nghĩa KA/KU: [`dataset_new/KA_KU_DEFINITIONS.md`](dataset_new/KA_KU_DEFINITIONS.md); nội dung slide: [`SLIDE_CHOT_NT140.md`](SLIDE_CHOT_NT140.md).
- Demo web offline: `demo_web/app.py` (v4/v5 dashboard; không lưu toàn văn write-up).

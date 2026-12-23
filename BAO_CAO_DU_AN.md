# BÁO CÁO DỰ ÁN NT140

## Phân tích kiến thức và kỹ năng an ninh mạng trong write-up Capture the Flag theo CSEC2017

**Nhóm thực hiện:** Nhóm 9 — học phần NT140.R12.ANTT  
**Giảng viên hướng dẫn:** Nghi Hoàng Khoa  
**Bài báo nền tảng:** Švábenský, Čeleda, Vykopal và Brišáková, *Cybersecurity Knowledge and Skills Taught in Capture the Flag Challenges* (*Computers & Security*, Elsevier, 2020), DOI [10.1016/j.cose.2020.102154](https://doi.org/10.1016/j.cose.2020.102154) (`arXiv:2101.01421`)  
**Ngày chốt số liệu & cập nhật:** 23/12/2026 (Phần 1 chốt theo `input_snapshot_2026-12-03.json`; Phần 2 chốt theo `team_rules_v4_2026-12-21`)  
**Phiên bản phân loại Phần 2 hiện hành:** v4 (`team_rules_v4_2026-12-21`; bản v5 sau audit G3 là thử nghiệm in-sample đối chiếu với nhãn AI chưa qua người rà chốt).  

> **Tóm tắt điều hành:** Đồ án gồm hai phần tách bạch về dữ liệu và đơn vị đo. **Phần 1** thực hiện **tái hiện độc lập** nghiên cứu gốc giai đoạn **2012–2020** trên **14.383/15.963 write-up** (90,10%) với từ điển tái dựng **1.162 từ khóa** trên mã nguồn gốc `writeup_analyzer.py`, kiểm toán được **2.076 tệp không nội dung (14,43%)** và chứng minh độ nhạy lớn từ một từ khóa đa nghĩa (`payload`, làm giảm 11,12% tổng lượt khớp và đảo kết luận Mann–Whitney ở ngưỡng 5%). **Phần 2** thu thập, làm sạch và phân loại **7.744 write-up CTF giai đoạn 2021–2026** theo 8 KA/55 KU CSEC2017 bằng bộ quy tắc ngữ cảnh **v4** (độ phủ gợi ý **5.248/7.744 = 67,77%**), đối chiếu tập phát triển G2 (100 case, **in-sample 96/100**), **audit G3 trên 34 bài Attack–Defense (AI full review, chưa qua người rà chốt)** và xây dựng **3 phiếu kỹ năng G4**. Hai giai đoạn khác corpus, khác từ điển và khác đơn vị đo nên **không dùng để kết luận xu hướng tăng/giảm giữa 2012–2020 và 2021–2026**.

### Ba câu chốt bắt buộc khi trình bày

1. **67,77% là độ phủ gợi ý của v4, không phải độ đúng.**
2. **Kết quả G2 96/100 là in-sample trên tập phát triển; không phải kết quả chính thức.**
3. **Không kết luận chủ đề KA/KU tăng/giảm so với giai đoạn 2012–2020; không suy rộng 100 case cho 7.744 bài.**

---

## Mục lục

* **PHẦN 1: TÁI HIỆN ĐỘC LẬP VÀ ĐÁNH GIÁ PHƯƠNG PHÁP GỐC (2012–2020)**
  * [1. Giới thiệu và Đặt vấn đề](#1-giới-thiệu-và-đặt-vấn-đề)
  * [2. Cơ sở lý thuyết và Công cụ nghiên cứu](#2-cơ-sở-lý-thuyết-và-công-cụ-nghiên-cứu)
  * [3. Quy trình tái hiện độc lập](#3-quy-trình-tái-hiện-độc-lập)
  * [4. Kết quả tái hiện và Đối chiếu với bài báo gốc](#4-kết-quả-tái-hiện-và-đối-chiếu-với-bài-báo-gốc)
  * [5. Kiểm tra chất lượng dữ liệu và Phân tích độ nhạy](#5-kiểm-tra-chất-lượng-dữ-liệu-và-phân-tích-độ-nhạy)
  * [6. Trả lời câu hỏi trung tâm và Đánh giá phương pháp tác giả](#6-trả-lời-câu-hỏi-trung-tâm-và-đánh-giá-phương-pháp-tác-giả)
* **PHẦN 2: CẢI THIỆN PHƯƠNG PHÁP VÀ MỞ RỘNG DỮ LIỆU (2021–2026)**
  * [7. Khoảng trống và Câu hỏi nghiên cứu mở rộng (G1–G4)](#7-khoảng-trống-và-câu-hỏi-nghiên-cứu-mở-rộng-g1g4)
  * [8. Dataset mới 2021–2026, Kiểm toán và Bộ phân loại v4](#8-dataset-mới-20212026-kiểm-toán-và-bộ-phân-loại-v4)
  * [9. G1 — Bảng thăm dò v4 theo năm sự kiện (2021–2026)](#9-g1--bảng-thăm-dò-v4-theo-năm-sự-kiện-20212026)
  * [10. G2 — Đối chiếu tập phát triển 100 case mới (assisted review)](#10-g2--đối-chiếu-tập-phát-triển-100-case-mới-assisted-review)
  * [11. G3 — Audit bộ phân loại v4 trên 34 write-up Attack–Defense và thử nghiệm v5](#11-g3--audit-bộ-phân-loại-v4-trên-34-write-up-attackdefense-và-thử-nghiệm-v5)
  * [12. G4 — Phiếu kỹ năng thực hành (3 ca minh họa)](#12-g4--phiếu-kỹ-năng-thực-hành-3-ca-minh-họa)
* **PHẦN 3: HẠN CHẾ, KẾT LUẬN VÀ TÀI LIỆU DẪN CHỨNG**
  * [13. Hạn chế và liêm chính học thuật (toàn dự án)](#13-hạn-chế-và-liêm-chính-học-thuật-toàn-dự-án)
  * [14. Kết luận chung và định hướng tiếp theo](#14-kết-luận-chung-và-định-hướng-tiếp-theo)
  * [15. Nguồn tài liệu và tệp dẫn chứng](#15-nguồn-tài-liệu-và-tệp-dẫn-chứng)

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

# PHẦN 2: CẢI THIỆN PHƯƠNG PHÁP VÀ MỞ RỘNG DỮ LIỆU (2021–2026)

## 7. Khoảng trống và Câu hỏi nghiên cứu mở rộng (G1–G4)

| Mã | Khoảng trống / câu hỏi | Trạng thái hiện nay |
|---|---|---|
| **G1** | Phân bố KA/KU trong write-up 2021–2026 ra sao? Có thay đổi so với 2012–2020 không? | Đã có bảng/biểu đồ **v4 thăm dò** theo năm; chưa kết luận tăng/giảm hai giai đoạn vì thiếu toàn văn/từ điển cũ để chạy cùng pipeline và nhãn chưa kiểm định chính thức. |
| **G2** | Nhãn KA/KU có đúng nghĩa không; sai kiểu gì? | Đã có v4, G2 100 case **tập phát triển** (assisted review; in-sample 96/100 khớp đúng tập KU; 83 `full_enough`: 80/83). Đây là kết quả in-sample, không phải kiểm định chính thức. |
| **G3** | V4 và AI khác nhau ở những KU nào trên 34 bài Attack–Defense? | Trên cùng 34 bài, v4 và AI khớp toàn bộ tập KU ở **7/34** bài (4 bài cùng trống), tập KA ở **11/34** bài. Nhãn AI chưa qua người rà chốt; chỉ dùng để chẩn đoán sai khác, không đo độ chính xác chính thức. |
| **G4** | Có thể quan sát thao tác/kỹ năng nào từ write-up? | Đã có **3 phiếu kỹ năng** minh họa (`37971`, `38238`, `40450`) phân biệt kiến thức nền với thao tác/kỹ năng quan sát được, kèm bằng chứng ngắn, tiêu chí và giới hạn. |

---

## 8. Dataset mới 2021–2026, Kiểm toán và Bộ phân loại v4

### 8.1. Dữ liệu mới 2021–2026

* Thu thập theo CTFtime, ngưỡng ID $\ge 25000$ (ID không phải năm; năm/thể thức lấy từ metadata sự kiện); tải văn bản bằng `download_full_text.py`, lưu metadata + hash, không ghi đè bản gốc.
* `audit_corpus.py` phát hiện và loại đoạn rác `ctftimecanary` **trong bản dẫn xuất**, giữ nguyên bản tải về; không thực thi nội dung.

| Chỉ tiêu | Số lượng | Ý nghĩa / giới hạn |
|---|---:|---|
| URL đã xử lý | **14.713** | Không phải toàn bộ write-up CTFtime có thể có |
| Có tệp văn bản (`ok`) | **11.836** | Có chữ lưu về; có thể còn tóm tắt/script-only/liên dẫn |
| `no_full_text` / ngoài khoảng năm / HTTP 404 | **2.004 / 832 / 41** | Trạng thái tải/metadata |
| Tệp `ok` chứa `ctftimecanary` đã nhận biết | **11.782/11.836** | Bỏ ở bản dẫn xuất; bản gốc giữ nguyên |
| Ứng viên thô sau kiểm toán | **7.746** | Đã đọc mẫu loại thêm 2 ID không phải lời giải |
| **Đầu vào corpus v1 đã chốt** | **7.744** | **7.710 Jeopardy / 34 Attack–Defense / 624 sự kiện** |

Phân bố theo năm của 7.744 tệp ưu tiên: 2021: **3.450**; 2022: **1.450**; 2023: **1.413**; 2024: **794**; 2025: **419**; 2026: **218** (2026 chưa trọn kỳ).

* **Khóa phiên bản:** `audit/du_lieu/corpus_sha256_manifest_v1.csv` ghi SHA-256 từng tệp trong 7.744 bản dẫn xuất (7.603 hash khác nhau $\rightarrow$ **141 tệp trùng nội dung**). Toàn văn chỉ lưu cục bộ (`dataset_new/analysis_ready/`, `downloaded/`), **không push lên GitHub**.

### 8.2. Phương pháp phân loại v4

* **Khung CSEC2017:** 8 KA/55 KU; `KA_KU_DEFINITIONS.md` định nghĩa tham khảo, `KA_KU_REVIEW_GUIDE.md` hướng dẫn nhận diện và các cặp dễ nhầm; không dùng tag Web/Pwn/Rev làm KU.
* **v0:** từ điển nhóm **254 từ/cụm từ**; kết quả 2.906/7.744 bài khớp $\ge 1$ từ (37,53%) — chỉ là độ phủ từ khóa.
* **v4 hiện hành (`dataset_new/classify_all_v4.py`, `team_rules_v4_2026-12-21`):** giữ từ điển v0 + **62 luật ngữ cảnh** chia thành 5 nhóm luật chính:
  * **OSINT theo ngữ cảnh:** nguồn công khai + hành động tra cứu; loại tra cứu thất bại/lời tự quảng bá; ánh xạ `Human Security / Social Engineering` + `osint_signal` (không tạo KU thứ 56).
  * **Implementation:** web/pwn/content discovery, SQLi/XSS/SSTI/deserialization/command injection, ROP/GOT/stack pivot, shellcode, exploit logic, header spoof, HTTP desync, HTML shell guard, v.v.
  * **Component Reverse Engineering:** disassembly/decompile/bytecode + bảng cấu trúc symbol/gadget/struct kèm địa chỉ/offset/instruction.
  * **Cryptography vs Cryptanalysis:** loại từ khóa thô `cipher`/`cryptography`/`disassembler`; thêm ngữ cảnh encoding/ROT13/Caesar, Sage elliptic curve, cipher + hành động, seed/oracle/brute-force khóa; giữ tín hiệu mạnh khi có hành động mã hóa.
  * **System Access / Access Control / System Control / System Thinking / Information Storage Security / Data Integrity and Authentication / Digital Forensics:** thêm ngữ cảnh token/credential/root/quyền, ACL, exploit chain/stack pivot/sandbox, cross-service, mã hóa lưu trữ, hash/JWT, history/QR/EXIF/metadata; siết các luật từ khóa thô dễ gây dương tính giả.
* **Cơ chế nhãn:** Cho phép **đa KU**; KA suy từ KU; mọi dự đoán là **gợi ý tự động**, không phải ground truth.
* **Quy ước mở rộng của nhóm:** đọc PCAP/artifact để tìm chứng cứ $\rightarrow$ `Digital Forensics`; giải Base64/hex/đổi cơ số/ROT13 để lấy flag $\rightarrow$ `Cryptography` (nghĩa CTF nhập môn); khám phá đường dẫn/nội dung web $\rightarrow$ `Implementation` (nghĩa mở rộng). Đây không phải định nghĩa gốc CSEC2017.
* **Vai trò AI:** không dùng AI gán nhãn hàng loạt 7.744 bài. AI hỗ trợ thảo luận/soạn mã/tài liệu; trong G2 100 case, LLM gợi ý theo rubric và người rà chốt (`assisted_review_2026-12-20`); ở G3, AI rà toàn bộ 34 bài Attack–Defense theo rubric (chưa qua người rà chốt).

### 8.3. Kết quả phân loại v4 trên 7.744 bài (thăm dò, chưa kiểm định)

* Có $\ge 1$ KU: **5.248/7.744 (67,77%)**; không KU: **2.496 (32,23%)**; OSINT: **417 bài (5,38%)**.
* Theo thể thức: Jeopardy **5.223/7.710 (67,74%)**; Attack–Defense **25/34 (73,53%)**.

**8 KA (đa nhãn, mẫu số 7.744):**

| KA | Số bài có nhãn | Tỷ lệ |
|---|---:|---:|
| Data Security | 2.551 | 32,94% |
| Software Security | 2.104 | 27,17% |
| Component Security | 1.218 | 15,73% |
| System Security | 726 | 9,38% |
| Human Security | 463 | 5,98% |
| Connection Security | 142 | 1,83% |
| Organizational Security | 49 | 0,63% |
| Societal Security | 1 | 0,01% |

**Các KU nổi bật (đa nhãn):** Implementation **2.101 (27,13%)**; Cryptography **1.648 (21,28%)**; Component Reverse Engineering **1.215 (15,69%)**; Digital Forensics **935 (12,07%)**; Cryptanalysis **553 (7,14%)**; System Control **434 (5,60%)**; Social Engineering **430 (5,55%)**; System Access **264 (3,41%)**; Data Integrity and Authentication **103**; Network Implementations **62**; Access Control **51**.

Các tỷ lệ trên có mẫu số 7.744, có thể đa nhãn nên không cộng thành 100%; phản ánh từ điển/quy tắc của nhóm, **không chứng minh** tần suất thực hay độ đúng. Trên tập tái hiện 2012–2020 (14.383 bài, kết quả tại `dataset_new/audit/phan_loai_old/classified_old_v4.csv`), v4 có $\ge 1$ KU cho **8.455 bài (58,78%)**, OSINT 570 bài — chỉ là mô tả phân bố nhãn tự động, không dùng để kết luận xu hướng hai giai đoạn.

---

## 9. G1 — Bảng thăm dò v4 theo năm sự kiện (2021–2026)

| Năm | Bài ưu tiên | Có $\ge 1$ KU v4 | Tỷ lệ có KU / ưu tiên | Không KU | OSINT |
|---|---:|---:|---:|---:|---:|
| 2021 | 3.450 | 2.323 | 67,33% | 1.127 | 209 |
| 2022 | 1.450 | 991 | 68,34% | 459 | 66 |
| 2023 | 1.413 | 961 | 68,01% | 452 | 57 |
| 2024 | 794 | 522 | 65,74% | 272 | 60 |
| 2025 | 419 | 287 | 68,50% | 132 | 15 |
| 2026* | 218 | 164 | 75,23% | 54 | 10 |

\* 2026 chưa trọn kỳ. Mỗi điểm là số bài ưu tiên của năm có nhãn v4 / tổng bài ưu tiên cùng năm; biến động có thể do độ phủ/lỗi quy tắc, **không phải xu hướng chủ đề đã được chứng minh**. Tỷ lệ này **không cùng phép đo** với tỷ trọng lượt khớp từ khóa chuẩn hóa (NTF) ở Phần 1. Chi tiết 8 KA/55 KU × năm và biểu đồ: `dataset_new/audit/g1/g1_exploratory_v4.md`, `.svg`, `g1_yearly_labels_v4.csv`, `g1_yearly_overview_v4.csv`.

---

## 10. G2 — Đối chiếu tập phát triển 100 case mới (assisted review)

* **Mẫu:** 100 ID mới, seed `14020261221`, từ 7.370 ID đủ điều kiện trong corpus 7.744 (loại 374 ID đã dùng trước đó), phân bổ năm **45/19/18/10/5/3**, cả 100 Jeopardy.
* **Nhãn:** LLM gợi ý theo rubric, người rà kiểm tra/chốt, gắn `assisted_review_2026-12-20`; khóa SHA-256 `bca873e8...14f0d`.
* **Kết quả v4 in-sample (tập phát triển — v4 đã được điều chỉnh sau khi xem các case này):**

| Tập so sánh | n | Khớp đúng tập KU | Khớp đúng tập KA | TP / FP / FN | Micro P / R / F1 | OSINT đồng thuận |
|---|---:|---:|---:|---:|---:|---:|
| Tất cả 100 case | 100 | **96 (96,0%)** | 97 (97,0%) | 136 / 3 / 1 | 0,978 / 0,993 / 0,986 | 100/100 |
| 83 case `full_enough` | 83 | **80 (96,4%)** | 81 (97,6%) | 128 / 2 / 1 | 0,985 / 0,992 / 0,988 | 83/83 |

Chất lượng văn bản: 83 `full_enough`, 8 `summary_or_link`, 7 `unclear`, 2 `unreadable_or_blocked`. Người rà chốt có $\ge 1$ KU 88/100; v4 gợi ý $\ge 1$ KU 89/100. Bốn sai khác còn lại: `25752` (FP Implementation), `27052` (FP System Access), `36883` (FP Cryptography), `26517` (FN Access Control). Chi tiết: `dataset_new/audit/kiem_dinh/g2_assisted_100_summary.md` và `g2_assisted_100_comparison.csv`.

**Lưu ý:** 96/100 là kết quả **in-sample** trên tập đã dùng để phát triển quy tắc; không phải kết quả chính thức và không chứng minh v4 tổng quát tốt.

---

## 11. G3 — Audit bộ phân loại v4 trên 34 write-up Attack–Defense và thử nghiệm v5

**Câu hỏi:** v4 và AI gán khác KU nào trên cùng một write-up? Nhóm ghép theo ID toàn bộ 34 bài thuộc 14 sự kiện, đối chiếu tập nhãn v4 với AI full review theo rubric 8 KA/55 KU. Nhãn AI chưa qua người rà chốt; chỉ dùng để chẩn đoán sai khác, không đo độ chính xác chính thức.

| Chỉ số trên 34 bài | v4 tự động | AI full review |
|---|---:|---:|
| Bài có $\ge 1$ KU | 25/34 (73,53%) | 30/34 (88,2%) |
| Tổng lượt KU | 51 | 90 |
| KU trung bình trên bài có nhãn | 2,04 | 3,00 |
| Bài có `Deployment and Maintenance` | 0 | 15 |
| Bài có `Implementation` | 10 | 22 |

* Trên cùng 34 bài, v4 và AI khớp toàn bộ tập KU ở **7/34** bài (4 bài cùng trống), tập KA ở **11/34** bài. Trong 26 bài `full_enough`, chỉ 1 bài khớp toàn bộ tập KU.
* Theo từng cặp (ID, KU), có **35** nhãn chung, **16** chỉ v4 và **55** chỉ AI. Chỉ AI: `Deployment and Maintenance` 15, `Implementation` 12, `Cryptanalysis` 7. Chỉ v4: `Cryptography` 5, `Network Defense` 4.
* `Deployment and Maintenance` có ở 15 bài theo AI, gồm cả lỗi cấu hình. `has_defense_or_patch` ghi nhận 12 có, 3 một phần, 19 không. Hai nhóm 15 bài chỉ trùng 14: `39632` có KU nhưng không có hành động phòng thủ; `29106` có dấu hiệu phòng thủ một phần nhưng không mang KU này.

**V5 sau audit (in-sample):** nhận diện bản vá, sửa lỗi và cấu hình triển khai; siết `Network Defense` và `Systems Administration`; xét tra cứu công khai `teams.json` trước khi lọc URL. Trên 34 bài G3, số cặp (ID, KU) chung với AI từ 35 lên 52, chỉ luật từ 16 xuống 11, chỉ AI từ 55 xuống 38. Khớp tập KA từ 11/34 lên 17/34; khớp trọn tập KU vẫn 7/34 (4 cùng trống). 15/15 bài AI gán `Deployment and Maintenance` cũng được v5 gán KU này; bỏ 4 nhãn mạng và 2 nhãn quản trị mà chỉ v4 gán. OSINT: 4 bài theo v5, 3 theo AI; cần rà `28789`. Hai KU mạng và quản trị không có mẫu dương trong phiếu G3; cần rà lại những nhãn bị loại ở tập rộng hơn. V5 được xây dựng sau khi xem G3 nên đây là đối chiếu in-sample với nhãn AI chưa qua người rà chốt. Xem thêm [Đối chiếu v4/v5](dataset_new/audit/phan_loai/v5_comparison.md).

---

## 12. G4 — Phiếu kỹ năng thực hành (3 ca minh họa)

Đã tạo `dataset_new/audit/g4/g4_skill_sheets.md` cho 3 write-up Attack–Defense:

* **`37971` (2023, tic-tac-toe):** sửa ELF header/hex, đọc binary bằng Ghidra/GDB, patch anti-debug `ptrace` NOP, đọc bug so sánh mật khẩu, viết script brute-force 2 ký tự + lệnh ẩn `trollolo`.
* **`38238` (2023, Django Bells):** đọc source Python/Django, phân tích custom XML parser, smuggling request qua `/read`, phát hiện lỗi thứ tự tham số sinh token, viết script khai thác web.
* **`40450` (2025, Birthdaygram):** đọc source Flask, nhận diện JWT secret mặc định, tạo JWT giả danh, khai thác lỗi phân quyền ảnh/bình luận/profile, base64 decode + `zsteg` lấy flag, viết script tự động.

Mỗi phiếu phân biệt **kiến thức nền (KA/KU gợi ý)** với **thao tác/kỹ năng quan sát được**, ghi bằng chứng ngắn, tiêu chí đánh giá và giới hạn. Đây là minh họa từ 3 write-up tự thuật; **không đo hiệu quả học tập** và không suy rộng cho toàn corpus.

---

# PHẦN 3: HẠN CHẾ, KẾT LUẬN VÀ TÀI LIỆU DẪN CHỨNG

## 13. Hạn chế và liêm chính học thuật (toàn dự án)

1. **Tái hiện 2012–2020 (Phần 1):** Chỉ tải được 14.383/15.963 URL (90,10%), trong đó 2.076 tệp (14,43%) không chứa nội dung lời giải thực sự; từ điển tái dựng 1.162 từ khác bộ 1.623 từ gốc; kiểm tra ngữ cảnh `quality_sample.md` là mẫu thăm dò có chủ đích; phép thử độ nhạy mới thực hiện cho `payload` và tập bài rác. Danh sách ID 14.383, snapshot từ điển 1.162 từ và mã tải/môi trường hiện lưu ở workspace tái hiện ngoài repo (không push toàn văn bên thứ ba lên GitHub).
2. **Không có nhãn chuẩn vàng cho toàn tập 2021–2026 (Phần 2):** v4 là bộ quy tắc thăm dò, chưa kiểm định chính thức; **67,77% là độ phủ gợi ý, không phải độ đúng**.
3. **G2 100 case là tập phát triển:** **96/100 là kết quả in-sample**; không suy rộng và không phải kết quả chính thức.
4. **Không kết luận xu hướng 2012–2020 vs 2021–2026:** Hai phần khác corpus, khác từ điển, khác đơn vị đo (tỷ trọng NTF trên bài có khớp vs tỷ lệ bài mang đa nhãn) và thiếu toàn văn/từ điển gốc để chạy cùng pipeline.
5. **Mẫu nhỏ, lệch thể thức:** Cả hai tập đều mất cân bằng cực lớn (Jeopardy chiếm $>99\%$); G2 100 case đều Jeopardy; G3 audit v4 trên 34 bài Attack–Defense bằng AI full review chưa qua người rà chốt, chỉ dùng để tìm sai khác nhãn ($n=34$), không kiểm định thống kê.
6. **Dữ liệu và bản quyền:** Toàn văn write-up bên thứ ba chỉ lưu cục bộ, không đưa lên repo; không thực thi mã/lệnh trong văn bản không tin cậy.

---

## 14. Kết luận chung và định hướng tiếp theo

**Kết luận:**
* Ở **Phần 1 (2012–2020)**, nhóm đã tái hiện độc lập quy trình và xác nhận được các kết luận trụ cột của bài báo gốc (RQ1 về vị thế dẫn đầu của *Data Security*/*Cryptography* và cuối cùng của *Societal Security*; RQ3 về hướng kết luận kiểm định Kruskal–Wallis), đồng thời chứng minh định lượng rằng thứ hạng chi tiết và kiểm định RQ2 phụ thuộc mạnh vào thiết kế từ điển và cơ chế khớp chuỗi con của mã nguồn gốc (chỉ 1 từ đa nghĩa `payload` gây nhiễu lớn hơn cả 2.076 tệp rác cộng lại).
* Ở **Phần 2 (2021–2026)**, nhóm đã xây dựng corpus 7.744 bài có thể kiểm toán, bộ quy tắc ngữ cảnh **v4**, bảng G1 theo năm, kết quả G2 in-sample 96/100 trên tập phát triển, audit G3 chỉ ra nhóm nhãn cần rà trước tiên (`Deployment and Maintenance`, `Implementation`) cùng thử nghiệm v5 và 3 phiếu kỹ năng G4.

**Việc tiếp theo:** (1) nhờ người rà chốt lại nhãn G3 (34 Attack–Defense) nếu muốn kết quả chắc hơn; (2) kiểm tra v5 trên tập khác có nhãn do người rà chốt; (3) bổ sung artifact tái hiện từ workspace ngoài repo và cập nhật liên kết tương ứng; (4) hoàn thiện slide 15 trang và diễn tập demo.

---

## 15. Nguồn tài liệu và tệp dẫn chứng

* **Tài liệu học thuật:**
  * Švábenský, V., Čeleda, P., Vykopal, J., & Brišáková, S. (2020). *Cybersecurity Knowledge and Skills Taught in Capture the Flag Challenges*. Computers & Security, Elsevier. DOI: `10.1016/j.cose.2020.102154` (Preprint: `arXiv:2101.01421`; Zenodo: `https://zenodo.org/records/4160585`).
  * Joint Task Force on Cybersecurity Education (ACM, IEEE-CS, AIS SIGSEC, IFIP WG 11.8). (2017). *Cybersecurity Curricula 2017 (CSEC2017)*.
  * CTFtime.org — *All about CTF (Capture The Flag)* (`https://ctftime.org/`).
* **Tệp dẫn chứng trong repo:**
  * Phụ lục chi tiết Phần 1: [`BAO_CAO_TAI_HIEN_2012_2020.md`](BAO_CAO_TAI_HIEN_2012_2020.md), `dataset_new/audit/tai_hien/analysis_output_64bit.txt`, `dataset/src/writeup_analyzer.py`.
  * Điều phối & hướng dẫn: [`PROJECT_FILES.md`](PROJECT_FILES.md), [`dataset_new/FLOW_DO_AN.md`](dataset_new/FLOW_DO_AN.md), [`dataset_new/KE_HOACH_DU_AN.md`](dataset_new/KE_HOACH_DU_AN.md), [`dataset_new/HUONG_DAN_DEMO.md`](dataset_new/HUONG_DAN_DEMO.md).
  * Định nghĩa/ranh giới KA/KU: [`dataset_new/KA_KU_DEFINITIONS.md`](dataset_new/KA_KU_DEFINITIONS.md), [`dataset_new/KA_KU_REVIEW_GUIDE.md`](dataset_new/KA_KU_REVIEW_GUIDE.md).
  * Dữ liệu & kiểm toán 2021–2026: `dataset_new/audit/du_lieu/quality_report.md`, `corpus_sha256_manifest_v1.csv`, `manifest.csv`, `priority_ids.csv`.
  * Phân loại v4/v5: `dataset_new/classify_all_v4.py`, `dataset_new/audit/phan_loai/classified_all_v4.csv`, `v4_percentages.csv`, `v5_comparison.md`; tập cũ: `dataset_new/audit/phan_loai_old/classified_old_v4.csv`.
  * G1–G4: `dataset_new/audit/g1/` (`g1_exploratory_v4.md`, `.svg`, `g1_yearly_labels_v4.csv`, `g1_yearly_overview_v4.csv`); `dataset_new/audit/kiem_dinh/` (`g2_assisted_100_summary.md`, `g2_assisted_100_comparison.csv`); `dataset_new/audit/g3/` (`g3_full_review_34.csv`, `g3_full_review_summary.md`, `g3_overview.md`); `dataset_new/audit/g4/g4_skill_sheets.md`.
# Thử nghiệm từ khóa CSEC2017 của nhóm — chưa phải kết quả bài báo

> **Cập nhật 20/12/2026:** v3 đã thay thế v1 làm phiên bản hiện hành; v1 và các bảng v1 cũ được lưu trữ ngoài repo. V3 giữ từ điển v0 254 từ, bổ sung matching biến thể, luật ngữ cảnh cho Connection/Organizational/Human/Societal, siết rule CRE và **gộp OSINT vào Human Security / Social Engineering** (không tạo KU thứ 56). Các đoạn mô tả OSINT như `CTF_skill` riêng và số liệu v1 dưới đây là lịch sử phương pháp v0/v1; quy tắc hiện hành ở `dataset_new/classify_all_v3_exploratory.py`.

Ngày lập: 09/12/2026. Phạm vi: 7.744 tệp **ứng viên sơ bộ** đã loại đoạn rác nhận dạng được tại `dataset_new/analysis_ready/writeups/`. Giữ nguyên dữ liệu gốc.

## Xuất xứ và giới hạn

- Danh mục **8 KA/55 KU** lấy theo Chương 4 *Cybersecurity Curricula 2017* ([PDF chính thức](https://cybered.hosting.acm.org/wp-content/uploads/2018/02/newcover_csec2017.pdf)), giữ đúng thứ tự KU trong `dataset/src/writeup_analyzer.py` (dòng 35–59). Một vài tên trong analyzer là dạng rút gọn/tên hiển thị so với PDF.
- `dataset_new/build_pilot_keywords.py` tạo `dataset_new/keywords_team_pilot_v0.json`: **254 từ/cụm từ tiếng Anh do nhóm khởi tạo**, mỗi KU có một topic `"Pilot terms (group review required)"`. Đây **không phải** bộ 1.623 từ khóa chưa được công bố của bài báo và chưa được chuyên gia CSEC2017 kiểm chứng. Tránh từ rất chung như `class`, `log`, `payload` để giảm nhầm nghĩa; đồng thời có thể bỏ sót nhiều chủ đề.
- `dataset_new/analyze_pilot_topics.py` dùng so khớp cụm từ không phân biệt hoa/thường với ranh giới từ, bỏ URL khỏi văn bản khi đếm, tính số bài có ít nhất một từ khớp theo KA/KU và *tỷ trọng lượt khớp của từng bài* trung bình trên **những bài có khớp**. Một bài có thể mang nhiều KA/KU. Đây là **thuật toán thử nghiệm**, không phải cách khớp gốc (có stemming và từ điển khác); các tỷ trọng **không được so trực tiếp với phần trăm của bài báo**.
- Các nhãn riêng của KU có thể sai do từ đa nghĩa và ngữ cảnh. Tỷ lệ không khớp rất quan trọng: không khớp ≠ không có kiến thức. Trước khi viết kết luận xu hướng KA/KU, hai người của nhóm cần rà mẫu có/không khớp, kiểm tra sai gán nhãn, bổ sung thuật ngữ và cố định phiên bản từ điển.

## Cách chạy lại

```sh
python -B dataset_new/build_pilot_keywords.py
python -B dataset_new/prepare_priority_texts.py
python -B dataset_new/analyze_pilot_topics.py
```

Kết quả tổng hợp không chứa nguyên văn bài được ghi vào `dataset_new/audit/phan_loai/pilot_ka.csv` và `pilot_ku.csv`. Các tệp trong `analysis_ready/` là bản dẫn xuất nội bộ, không được Git theo dõi. **Không chạy analyzer gốc với từ điển thử nghiệm và diễn giải như tái hiện bài báo**; nếu chạy thử, phải lưu phiên bản/thuật toán và nhấn mạnh khác biệt từ khóa.

## Kết quả thử v0 (chỉ chẩn đoán từ điển)

SHA-256 của `keywords_team_pilot_v0.json`: `58ce26dd8854721db915aa6a172dea5ffa9938b4ab2a50a54b9962df8b8ebe43`. Trên 7.744 bài ứng viên sạch, chỉ **2.906 bài (37,53%)** khớp ít nhất một trong 254 từ/cụm từ; **4.838 bài (62,47%) không khớp**. Có **28/55 KU không xuất hiện lần nào**, **36/55 KU xuất hiện ở dưới 5 bài**. Đây là cảnh báo bộ từ v0 quá thưa để khẳng định phân bố KA/KU hoặc suy luận xu hướng. Không diễn giải KU không khớp là chủ đề vắng mặt trong CTF.

| Năm | Bài ưu tiên | Bài khớp ≥1 từ | Tỷ lệ khớp |
|---|---:|---:|---:|
| 2021 | 3.450 | 1.387 | 40,20% |
| 2022 | 1.450 | 517 | 35,66% |
| 2023 | 1.413 | 481 | 34,04% |
| 2024 | 794 | 294 | 37,03% |
| 2025 | 419 | 159 | 37,95% |
| 2026 | 218 | 68 | 31,19% |

`pilot_ka.csv` và `pilot_ku.csv` chứa **số đo thử** theo năm, thể thức và tổng; không phải bằng chứng rằng Data Security, Cryptography hay bất kỳ KA/KU nào tăng/giảm so với bài báo. Ví dụ Connection Security có ít từ đặc trưng trong từ điển v0 nên có nguy cơ bỏ sót lớn. Tổng % `mean_KA_share_among_matched_pct` là phân bố **trong 2.906 bài khớp**, không bao gồm 4.838 bài còn lại; tỷ lệ bài mang KA/KU trong CSV sử dụng mẫu số 7.744 bài. Hai loại mẫu số phải được ghi riêng.

**Cần nhóm rà soát trước phiên bản v3:** (1) lấy mẫu phân tầng bài khớp và không khớp, ít nhất một người kiểm tra bằng chứng gán nhãn và một người phản biện; (2) rà 28 KU có 0 khớp và từ đa nghĩa trong KU lớn, xem có thiếu thuật ngữ hay KU thực sự ít xuất hiện; (3) thêm từ đồng nghĩa/biến thể dựa trên CSEC2017 và mẫu viết thực tế, kiểm tra khớp URL, mã nguồn và ngữ cảnh; (4) khóa danh sách v1, kiểm tra mẫu độc lập trước khi trình bày kết quả chủ đề. Không dùng số liệu v0 để so sánh tỷ trọng với bài báo năm 2020.

**Bộ tài liệu giao nhóm:** `python -B dataset_new/make_review_sample.py` tạo
[`review_sample.md`](../kiem_dinh/review_sample.md) (liên kết tới 60 tệp đã làm sạch),
[`review_sample.csv`](../kiem_dinh/review_sample.csv) (phiếu trống cho hai người),
[`keywords_reference.md`](keywords_reference.md) (8 KA/55 KU và từ khóa dễ đọc)
và `review_predictions.csv` (nhãn v0, **chỉ xem sau khi gán nhãn độc lập**).
Mỗi năm có 5 bài khớp và 5 bài không khớp; ít nhất 1 Attack-Defense/năm;
mẫu có chủ đích kiểm tra lỗi nên không dùng để ước lượng tỷ lệ toàn bộ.

**Quy ước gán nhãn nhóm sau rà mẫu:** (1) đọc PCAP/Wireshark để tìm chứng cứ
được xếp `Data Security → Digital Forensics` (network forensics), chẳng hạn
`39032`; (2) giải Base64/hex/đổi cơ số/biểu diễn bit để lấy flag được phép
xếp `Data Security → Cryptography` theo **nghĩa CTF nhập môn mở rộng** của nhóm,
chẳng hạn `36827`, `38974`, `40699`. Về mặt kỹ thuật encoding không phải
encryption; quy ước (2) **không được mô tả là định nghĩa mật mã nguyên bản của
CSEC2017 hoặc bài báo**, và cần tách chú giải/báo cáo khi đối chiếu. Chỉ nhắc
đến những kỹ thuật này trong đề bài, URL hoặc một bước phụ không đủ để gán nhãn.
Các bảng CSV v0 **chưa áp dụng** quy ước mới: cần lập từ điển v3 riêng, kiểm tra
trên mẫu độc lập, rồi chạy lại trước khi công bố thống kê cập nhật.

### Quy tắc bổ sung: nhãn kỹ năng CTF `OSINT` (ngoài CSEC2017)

Nhóm theo dõi **hai lớp nhãn độc lập** trên bài toàn văn: (1) KA/KU theo
8 KA/55 KU CSEC2017; (2) kỹ năng CTF bổ sung `OSINT`. Gán `OSINT` khi lời
giải thực sự thu thập, tra cứu hoặc đối chiếu **thông tin từ nguồn công khai**
để tìm flag/manh mối, ví dụ tìm hồ sơ mạng xã hội, địa điểm/đối tượng từ ảnh,
lịch sử công khai của tên miền. Không gán chỉ vì đề bài nhắc ảnh, mạng xã hội
hay một URL; phải ghi thao tác tìm kiếm và căn cứ trong write-up. OSINT có thể
đi kèm KA/KU khác nếu bài thật sự thể hiện cả hai; **không ép OSINT thành KU
Digital Forensics, Social Engineering hay KU thứ 56**.

**Ví dụ đã chốt — bài `37383`:** `KA/KU CSEC2017: chưa có nhãn phù hợp`;
`kỹ năng CTF bổ sung: OSINT`; bằng chứng: tìm hồ sơ mạng xã hội và xác định
nhà hàng từ thông tin công khai. **Bài `32521`:** `Data Security → Digital Forensics`
(quy ước nhóm cho việc giải thông điệp ẩn trong hiện vật số) **và**
nhãn bổ sung `OSINT`: tìm kiếm ngược ảnh, tra tài khoản/tweet đã xóa rồi
giải thông điệp ẩn trong **Unicode của tweet**; không nói flag giấu trong ảnh.
**Bài `29343`:** nhóm chọn `Data Security → Digital Forensics` **theo quy ước
mở rộng cho phục dựng lịch sử DNS** và nhãn bổ sung `OSINT`: dùng `dig` xem
bản ghi A hiện tại rồi tra dữ liệu DNS lịch sử công khai trên SecurityTrails
để tìm IP cũ. Đây **không phải** đọc tệp DNS hay PCAP; xét theo nghĩa chuyên
môn, tra cứu nguồn công khai thiên về OSINT, nên cần ghi rõ ranh giới của
quy ước Digital Forensics mở rộng khi báo cáo.
Khi báo cáo, trình bày riêng số
lượng/tỷ lệ bài `OSINT` với mẫu số và phương pháp đo, **không cộng vào 55 KU,
không so trực tiếp với KU của bài báo**. Các CSV kết quả v0 hiện **chưa có
cột OSINT và chưa đo tỷ lệ OSINT**; nhãn thủ công này cần được kiểm tra trước
khi tạo phép dò hoặc thống kê toàn tập.

**Quy ước Reverse Engineering cơ bản — bài `40772`:** bài đưa ELF vào
`strings` rồi dùng `grep` lọc theo định dạng flag được gán
`Component Security → Component Reverse Engineering`, ở **mức kiểm tra tĩnh đơn giản**. Không
khẳng định bài này đã dùng disassembler, dịch ngược assembly hay hiểu luồng
chương trình. Chỉ từ `strings` xuất hiện trong câu văn không đủ để tự động
gán nhãn; phải xác nhận thao tác trên binary và mục tiêu của thao tác.
Từ điển v0 chưa nhận diện bài này, không sửa kết quả v0 hồi tố.

**Quy ước web content discovery — bài `36772`:** nhóm xếp vào
`Software Security → Implementation` theo nghĩa CTF mở rộng khi người chơi
thực sự lần từ gợi ý `robots.txt` đến `tobors.txt`, lấy danh sách đường dẫn
rồi crawl endpoint/tài nguyên web để tìm flag. Bài không chứng minh lỗi mã
nguồn, vượt kiểm soát truy cập hay khai thác giao thức; **không thêm nhãn
Connection Security chỉ vì HTTP được dùng để truy cập web**. Khi báo cáo
phải ghi đây là quy ước mở rộng của nhóm, không khẳng định bài này chứng
minh một lỗ hổng triển khai theo nghĩa chặt của CSEC2017. CSV v0 chưa đổi.

**Quy tắc đa nhãn — bài `38701`:** nhóm chốt đồng thời
`Software Security → Implementation` (ứng dụng web xử lý cookie `iso` để
quyết định quyền xem) và `System Security → System Access` (xóa cookie để
vượt quy tắc hạn chế theo quốc gia và đọc flag). Chỉ gán cả hai khi văn
bản thực sự cho thấy cơ chế triển khai **và** thao tác vượt kiểm soát truy
cập; không gán System Access cho mọi bài chỉ nhắc tới cookie. Máy v0
không nhận diện bài này; các CSV v0 chưa được cập nhật.

**Hai bài đa nhãn tiếp theo:** `40705` =
`Component Security → Component Reverse Engineering` (phân tích netlist Verilog, cấu trúc bộ
nhớ S-box/T-table) **và** `Data Security → Cryptography` (phục hồi khóa
AES rồi giải mã); máy v0 mới khớp Cryptography. Bài đầu trong danh sách
ca cần quyết định, `36363` = `Data Security → Digital Forensics` (đọc
PCAP để tìm chuỗi gói) **và** `Connection Security → Network Implementations`
(phát lại chuỗi TCP SYN để mở backdoor). Không gán
Component Reverse Engineering cho `36363`: bài này không phân tích
binary hoặc phần cứng. Nhãn `36363` vẫn cần rà lại vì văn bản rất ngắn
và bị cắt cụt. Kết quả CSV v0 không đổi.

**Bài `40114` — nhãn nhóm đã chốt:** `Data Security → Digital Forensics`
(lần theo email, shortcut và script như các hiện vật số) **và**
`Data Security → Cryptography` **theo quy ước CTF nhập môn mở rộng** (giải
Base64 trong script để lấy flag). Không gán Component Reverse Engineering
chỉ vì tác giả đọc một đoạn script. Từ điển/CSV v0 chưa được cập nhật.

**Bài `40450` — ba nhãn trọng tâm nhóm đã chốt:**
`Software Security → Implementation` (lỗi triển khai ứng dụng web),
`System Security → System Access` (vượt quyền xem ảnh/cập nhật tài khoản)
và `Data Security → Data Integrity and Authentication` (JWT secret yếu,
tạo token hợp lệ giả danh người dùng). Bài cũng dùng `zsteg` trên ảnh thu
được, nhưng chưa chọn Digital Forensics làm nhãn trọng tâm; việc không
chọn nhãn này **không khẳng định** bước stego không tồn tại. Từ điển/CSV
v0 chưa được chạy lại.

**Hai bài đa nhãn nhóm đã đọc và chấp nhận:** `36077` =
`Software Security → Implementation` (tràn bộ đệm, làm lộ canary và
khai thác) + `Component Security → Component Reverse Engineering`
(đọc mã giả các hàm từ Ghidra, không chỉ liệt kê tên công cụ).
`37943` = `Data Security → Cryptography` + `Data Security → Cryptanalysis`
(suy khóa từ `msg_id XOR encmsgid` rồi giải mã tin nhắn) +
`Software Security → Implementation` + `System Security → System Access`
(endpoint trả về tệp do người gọi chỉ định mà không xác minh quyền sở hữu).
Giữ nhiều KU khi write-up thực sự trình bày nhiều kỹ thuật độc lập; cần báo
tỷ lệ bài có từng nhãn thay vì bắt mọi bài vào một nhãn duy nhất. Máy v0
đã nhận hai nhãn của `36077`, nhưng chỉ nhận Cryptography của `37943`;
**không sửa hồi tố các CSV v0**.

### Bảng gán nhãn lại các trường hợp nhóm đã trao đổi

`group_reviewed_cases.csv` chứa **17 bài** nhóm đã chọn nhãn qua hội thoại,
với cột KA/KU, kỹ năng CTF riêng (`OSINT`), bằng chứng và trạng thái
`group_reviewed_not_independent`. Không tự điền các cột `reviewer_1_*`,
`reviewer_2_*` trong `review_sample.csv`: đây **không phải** hai người
đọc/gán độc lập. Bài `36363` vẫn có cảnh báo văn bản ngắn và bị cắt cụt.

Chạy `python -B dataset_new/compare_reviewed_cases.py` để tạo
`group_reviewed_vs_pilot_v0.csv` mà **không thay đổi** từ điển hay các CSV
v0. Trong 17 trường hợp có chủ đích này, 12 bài có ít nhất một KU v0
bỏ sót, 2 bài có KU v0 gán thêm không được nhóm chọn và 3 bài mang
nhãn OSINT riêng. **Các con số này chỉ mô tả ca đã trao đổi**, không phải
precision/recall/tỷ lệ sai trên 7.744 bài; nhiều quyết định được thảo
luận sau khi đã xem dự đoán v0. Muốn phân loại lại toàn bộ corpus cần
phiên bản v3 hiện hành và một tập kiểm tra độc lập trước khi diễn giải.

**Đã tạo bảng toàn tập để xem xét (không phải kết luận):**
`classified_all_v3_exploratory.csv` có 7.744 dòng từ
`classify_all_v3_exploratory.py`. Các quy tắc mới dựa trên ca đã rà,
v3 gộp OSINT vào Human Security / Social Engineering và **không áp dụng 17 nhãn nhóm lịch sử v1**; toàn bộ nhãn là **tự động/thăm dò**. Báo cáo thống kê và giới hạn tại
`classified_all_v3_exploratory.md`; 3.150 dòng hiện không có KU theo phép dò này. Đây là **độ phủ quy tắc**, không phải độ đúng;
cần tập gán nhãn độc lập trước khi dùng bảng v3 làm kết quả đồ án.

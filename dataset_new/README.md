# Tải toàn văn write-up từ danh sách URL

`ctf_per_folder.py` chỉ liệt kê URL. `download_full_text.py` truy cập từng URL CTFtime,
trích `#id_description`, lấy **năm và thể thức của sự kiện** từ
`https://ctftime.org/event/<id>.ics`, rồi lưu văn bản vào thư mục riêng theo
`writeups/<năm>/<Jeopardy|Attack-Defense>/<writeup_id>.txt`. Các tệp URL gốc
trong `dataset_new/writeups` **không bị thay đổi**.

## Chuẩn bị

Dùng Python 3.9+ riêng cho bước tải, không cần Python 3.7 của analyzer cũ:

```sh
python -m pip install beautifulsoup4
python dataset_new/download_full_text.py --help
```

Các lệnh này chạy từ thư mục chứa `dataset_new`. Trên Windows dùng `py` hoặc
đường dẫn Python của môi trường tải thay cho `python` nếu cần.

## Thử ít URL trước

Mặc định thử tối đa **3 URL chưa xử lý**, theo thứ tự ID tăng dần, nghỉ tối
thiểu 1,5 giây giữa mỗi HTTP request:

```sh
python dataset_new/download_full_text.py --limit 3
```

Để thử đúng các ID trong danh sách URL, dùng `--id` (có thể lặp lại):

```sh
python dataset_new/download_full_text.py --id 30000 --id 30001
```

Ví dụ ID 25000 là **năm 2020 và sẽ bị loại**, còn ID 30000 thuộc năm 2021
và có toàn văn. `--limit 3` không chọn mẫu theo năm: ba ID đầu danh sách có
thể cùng là năm 2020. Để dùng danh sách URL khác, gọi
`--input <thư_mục_URL> --output <thư_mục_kết_quả_riêng>`.
Kiểm tra trực tiếp 2–3 tệp `.txt` vừa tải trước khi dùng `--all`.

Mỗi ID có một tệp `downloaded/metadata/<ID>.json` với `status`, `event_id`,
`event_start`, `year`, `format`, nguồn nội dung, lý do lỗi, SHA-256 và đường
dẫn văn bản (nếu có). Sự kiện đã truy cập được cache tại `downloaded/events/`.
Các trạng thái: `ok`, `outside_year_range`, `no_full_text`, `error`,
`already_exists`. Trang 404 hoặc liên kết chết được ghi `error`, không dừng
toàn bộ quá trình. Chạy lại sẽ bỏ qua ID đã có metadata; dùng `--retry-failed`
để thử lại `error` hoặc `no_full_text`. Không tự động ghi đè toàn văn đã lưu.

## Chạy tiếp sau khi kiểm tra mẫu

```sh
python dataset_new/download_full_text.py --all
```

Mặc định chỉ giữ sự kiện năm 2021–2026. Có thể thay bằng
`--start-year 2020 --end-year 2026`. `--github` chỉ lấy liên kết tới **file
GitHub trực tiếp** dạng `github.com/.../blob/...` hoặc
`raw.githubusercontent.com/...` khi CTFtime chỉ có lời dẫn ngắn. Liên kết
`/tree/...`, blog và PDF **chưa được hỗ trợ**: giữ `no_full_text` để kiểm tra
thủ công, không tính chúng là đã tải thành công. Các redirect sang host lạ
bị chặn; tool chỉ truy cập CTFtime, GitHub và raw.githubusercontent.com.
Không công bố lại toàn văn write-up khi chưa rõ quyền sử dụng.

## Đầu vào cho analyzer

Khi đã kiểm tra và chốt tập, `dataset_new/downloaded/writeups/` có bố cục
theo năm và thể thức. Analyzer cũ yêu cầu **thư mục cha** chứa cả `writeups/`
và `keywords.json` đủ **8 KA, 55 KU** theo đúng thứ tự CSEC2017. Tệp
`dataset/data/keywords.json` của tác giả chỉ là **ví dụ 1 KA/1 KU**, không đủ
để chạy. Khi đã có bộ từ khóa đầy đủ **của nhóm** và toàn văn đủ các nhóm,
kiểm tra và đặt vào đúng thư mục mà không ghi đè từ điển cũ:

**Không dùng trực tiếp `downloaded/writeups/` cho kết quả nghiên cứu:** kiểm
toán 09/12/2026 phát hiện nhiều bài chỉ là liên kết/tóm tắt và đoạn rác
`ctftimecanary` ở cuối. Tập ứng viên sạch sơ bộ 7.744 bài (dữ liệu gốc vẫn
được giữ nguyên) nằm tại `dataset_new/analysis_ready/writeups/`; cách tạo,
phân bố và giới hạn tại `dataset_new/audit/du_lieu/quality_report.md`.

`dataset_new/keywords_team_pilot_v0.json` là **từ điển nhóm tự khởi tạo thử
nghiệm** (8 KA/55 KU, 254 từ) chứ không phải bộ từ 1.623 từ của bài báo.
Phép thử ban đầu chỉ khớp 2.906/7.744 bài và 28/55 KU chưa có lượt khớp;
**chưa dùng nó để kết luận xu hướng**. Xem `dataset_new/audit/phuong_phap/pilot_method.md`
để chạy lại và rà từ khóa trước khi dùng cho báo cáo chủ đề.

**Bảng xem từng bài (thăm dò v3, chưa kiểm định):**
`dataset_new/audit/phan_loai/classified_all_v3_exploratory.csv` có **đủ 7.744 ID**,
gồm KA/KU, `osint_signal`, `label_status`, `quality_warning` (OSINT đã gộp vào Human Security / Social Engineering từ v3)
và dấu vết `automatic_signals`. Lọc theo `id`, `year` hay `label_status`
để đọc; ô KU trống nghĩa là **chưa gán bằng quy tắc hiện tại**, không có
nghĩa bài thiếu kiến thức. V3 là **tự động hoàn toàn**; 17 nhãn nhóm trao đổi là lịch sử v1 và không được áp dụng vào bảng v3.
Xem `dataset_new/audit/phan_loai/classified_all_v3_exploratory.md` để hiểu mẫu số
và giới hạn; tạo lại bằng `python -B dataset_new/classify_all_v3_exploratory.py`.
Kết quả v0 không bị ghi đè; v1 cũ đã lưu trữ ngoài repo. **Không xem bảng v3 là kết quả nghiên cứu
KA/KU đã được kiểm định.**

**Bảng phần trăm v3:** chạy
`python -B dataset_new/summarize_classifications.py v3`.
Tệp `dataset_new/audit/phan_loai/v3_percentages.csv` lưu bảng % theo toàn tập và từng năm;
bản thử v2 trước đây đã được lưu trữ ngoài repo, không dùng trong kết luận.
**Độ phủ tăng không phải bằng chứng độ chính xác tăng**, các % nhãn
không so trực tiếp với % từ khóa của bài báo.

```sh
python dataset_new/prepare_analyzer.py --keywords /duong/dan/keywords-nhom.json --install
```

Lệnh báo thiếu năm/thể thức hoặc từ điển không hợp lệ thay vì cho analyzer
chạy với dữ liệu sai. Chỉ khi kiểm tra thành công mới chạy analyzer trong môi
trường riêng theo `installation.md`. Mã gốc mặc định chạy `2012–2020`; muốn chạy
`2021–2026`, gọi `start_analysis(2021, 2026)` (và lưu riêng phiên bản kết quả).
Nếu có năm/thể thức rỗng, các hàm `print_stats`/`normalize` trong mã gốc có
thể lỗi; cần kiểm tra số bài có khớp ở từng nhóm hoặc sửa các hàm này
**trong bản sao**, không sửa đè baseline tái hiện.

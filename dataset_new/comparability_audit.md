# Kiểm toán dữ liệu nền trước 2020 và khả năng so sánh

Kiểm tra ngày 09/12/2026. Đây là kiểm kê **đầu vào và cách chọn mẫu**, không phải kết quả so sánh chủ đề KA/KU. Không xuất bản lại nội dung write-up.

## Hai nguồn dữ liệu

| Tiêu chí | Giai đoạn gốc | Giai đoạn mở rộng |
|---|---|---|
| Nguồn | CTFtime; bài báo, §4.2 và Bảng 2 | CTFtime, `dataset_new/ctf_per_folder.py` và `download_full_text.py` |
| Đơn vị | Một write-up của một thử thách thuộc một sự kiện | Một ID write-up; có metadata sự kiện và thử thách nếu truy cập được |
| Phạm vi | Sự kiện 01/01/2012–09/10/2020 | Sự kiện 2021–2026; chốt dữ liệu thu thập 09/12/2026 |
| Dấu năm/thể thức | Theo sự kiện; Jeopardy và Attack-Defense | Theo lịch ICS sự kiện; Hack Quest gộp Jeopardy |
| Có thể kiểm tra tại workspace | `dataset/data_urls_only/writeups/<năm>/<thể thức>/<id>.txt`: **15.963 URL-only**, không có toàn văn | `dataset_new/downloaded/metadata/`: **14.713 metadata**; `dataset_new/downloaded/writeups/`: **11.836 tệp văn bản** |
| Nội dung đã phân tích | Bài báo công bố **15.963** bài (15.879 Jeopardy, 84 Attack-Defense), nhưng toàn văn không được phát hành | 11.836 `ok` (11.791 Jeopardy, 45 Attack-Defense); 2.004 `no_full_text`, 832 ngoài khoảng năm, 41 `error` HTTP 404 |

Kiểm tra cả 15.963 tệp cũ: mỗi tệp chỉ chứa đúng URL `https://ctftime.org/writeup/<id>`, các ID không trùng; thống kê từng năm/thể thức **khớp Bảng 2 của bài báo**. Thư mục `dataset/data/writeups/` không tồn tại; không thể trực tiếp kiểm chứng lại chất lượng văn bản cũ hoặc chạy cùng pipeline trên cả hai giai đoạn chỉ bằng workspace này. Hai tập ID trong workspace không giao nhau; điều này **không** xác nhận tập mới đã liệt kê đủ mọi write-up sau 2020.

## Khác biệt chọn mẫu cần công bố

1. Bài báo duyệt theo **sự kiện → thử thách → write-up**, nhận 15.963 bài từ 23.517 write-up có trên CTFtime trong phạm vi bài báo. Danh sách mới lấy theo trang `writeups?page=...` và dừng khi gặp **ID < 25000**; ID là ngưỡng thu thập, **không phải năm sự kiện**. Chính tập mới có 832 bài ngoài phạm vi 2021–2026 (739 bài năm 2020, 93 bài từ 2014–2019). Năm 2020 của bài báo kết thúc 09/10, nên không được gộp 739 URL này vào một giai đoạn so sánh nếu chưa kiểm tra ngày sự kiện.
2. Bài báo lấy nội dung CTFtime và có thể theo liên kết GitHub; với trang vừa có tóm tắt vừa có GitHub, bài báo so số từ khóa và chọn nội dung có nhiều từ khóa hơn. Bài báo bỏ văn bản **dưới 2 ký tự** sau làm sạch. Crawler mới chỉ theo **tệp GitHub trực tiếp** khi nội dung CTFtime ngắn; chỉ lưu khi văn bản đạt **ít nhất 40 ký tự**. Vì vậy hai quy trình có thể nhận các tập văn bản khác nhau, và `ok` của tập mới **chưa chứng minh** bài là toàn văn (có thể là bản tóm tắt CTFtime).
3. Bài báo không phát hành toàn văn hay từ điển 1.623 từ khóa; `dataset/data/keywords.json` là ví dụ 1 KA/1 KU. Đã có log đầu ra `dataset_new/audit/tai_hien/analysis_output_64bit.txt` và báo cáo `BAO_CAO_TAI_HIEN_2012_2020.md` để đối chiếu các số tái hiện (14.383 bài/1.162 từ khóa), nhưng workspace vẫn thiếu danh sách ID, snapshot bộ từ khóa, mã tải/làm sạch và kiểm tra thủ công để tái kiểm chứng đầy đủ. Không lấy kết quả KA/KU từ báo cáo cũ và kết quả do pipeline khác chạy trên tập mới làm phép kiểm định xu hướng trực tiếp.
4. Tập mới thiếu toàn văn không đều qua các năm; 41 URL lỗi 404, trong đó **18 URL không xác định được năm**. Cả giai đoạn 2020 (đến 09/10) lẫn năm 2026 (đến thời điểm thu thập) đều chưa trọn năm; năm sự kiện gần nhất trong metadata là 06/11/2026. Attack-Defense chỉ có **45 bài** trong tập mới, nên so sánh theo thể thức cần thận trọng.

| Năm sự kiện mới | `ok` | `no_full_text` | `error` | Tỷ lệ `ok` trong URL đã xác định năm |
|---|---:|---:|---:|---:|
| 2021 | 5.270 | 814 | 20 | 86,3% |
| 2022 | 2.313 | 602 | 2 | 79,3% |
| 2023 | 1.968 | 271 | 0 | 87,9% |
| 2024 | 1.106 | 218 | 1 | 83,5% |
| 2025 | 627 | 40 | 0 | 94,0% |
| 2026 | 552 | 59 | 0 | 90,3% |

## Quyết định sử dụng

- **Chốt tập trước 2020 để đối chiếu mô tả:** `dataset/data_urls_only/writeups/` là danh sách **15.963 bài đã chọn** của bài báo, không phải corpus toàn văn đang sẵn có. Số liệu bài báo là mốc tham khảo có nguồn; không gọi kết quả so sánh với số liệu bài báo là tái chạy cùng phương pháp.
- **Chốt tập mới hiện có để kiểm toán:** giữ nguyên metadata và 11.836 tệp văn bản; loại `outside_year_range`, `no_full_text`, `error` khỏi tập văn bản phân tích. Tiếp tục rà thủ công mẫu `ok` để phân biệt toàn văn với tóm tắt và báo tỷ lệ bao phủ theo năm/thể thức.
- **Điều kiện so sánh chủ đề trực tiếp:** cần có quyền truy cập corpus toàn văn cũ, từ điển KA/KU đầy đủ, áp dụng **cùng phiên bản trích xuất/làm sạch/từ điển/analyzer** cho cả hai giai đoạn; nếu không có, chỉ đối chiếu mô tả với bài báo và ghi rõ giới hạn, không khẳng định thay đổi chủ đề đã được kiểm định.

Nguồn: `dataset/README.md`; bài báo tại `../2101.01421.pdf` (§4.2, Bảng 2, §5.4); `dataset_new/README.md`; kiểm kê tệp và metadata ở các đường dẫn nêu trên.

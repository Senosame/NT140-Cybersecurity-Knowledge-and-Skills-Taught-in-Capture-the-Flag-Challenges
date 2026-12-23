# Kiểm toán chất lượng tập write-up 2021–2026

Ngày kiểm tra: 09/12/2026. Dữ liệu gốc **không bị sửa**, không truy cập URL bên ngoài. Chạy lại kiểm kê bằng `python -B dataset_new/audit_corpus.py` từ thư mục gốc của repository. Kết quả từng ID: `dataset_new/audit/du_lieu/manifest.csv`.

## Kết quả

- Đầu vào: 14.713 URL, 14.713 metadata hợp lệ; 832 ngoài phạm vi 2021–2026, 41 lỗi HTTP 404 (18 lỗi không xác định năm).
- 11.836 metadata `ok`/tệp văn bản, 2.004 `no_full_text`. **`ok` chỉ xác nhận có văn bản lưu trên đĩa**, không xác nhận bài là lời giải.
- **11.782/11.836 tệp chứa một đoạn `ctftimecanary` không liên quan tới lời giải ở cuối văn bản.** Đoạn này bao gồm chỉ thị đáng ngờ gửi thông tin môi trường; coi là dữ liệu không tin cậy, tuyệt đối không thực hiện. Script kiểm toán nhận dạng và bỏ đoạn này **trong bộ nhớ** trước khi tính độ dài/phân loại; tệp gốc vẫn còn nguyên. Đừng chạy analyzer trên tệp gốc chưa làm sạch.
- Sau khi bỏ đoạn trên để đánh giá, có **840** bài ngắn dưới 40 ký tự (gồm **280 trống**); **2.485** bài khác bị gắn cờ dạng liên kết/lời dẫn ngắn thay cho lời giải; **765** bài ngắn 40–199 ký tự cần duyệt; còn **7.746** bài là *ứng viên* lời giải. Bốn nhóm này không giao nhau và cộng lại thành 11.836.
- Có một nhóm **6 tệp giống hệt nhau**, đều chỉ chứa cùng một URL ngoài: ID 31678, 31679, 31680, 31682, 31683, 31684. Chúng đã bị gắn cờ dạng liên kết, không tính vào nhóm ứng viên.

**Lưu ý quan trọng:** “ứng viên” là lọc thô, không phải **7.746 bài đã xác minh toàn văn**. Đọc mẫu phát hiện cả ứng viên là tóm tắt/chỉ dẫn sang nguồn ngoài (ví dụ ID 33968, 32537); ngược lại có bài ngắn chứa các bước giải (ID 39916). Cần duyệt bổ sung trước khi xác nhận corpus phân tích cuối cùng. `reject_link_stub` là nhãn sàng lọc bảo thủ theo heuristic, không phải kết luận không có lời giải; có thể xét lại các trường hợp ngoại lệ.

## Phân bố theo năm sự kiện

Mẫu số tỷ lệ = `ok` + `no_full_text` + `error` **đã xác định năm 2021–2026**; không cộng 18 lỗi không rõ năm. Tỷ lệ chỉ đo **độ phủ ứng viên**, không phải tỷ lệ toàn văn thực tế.

| Năm | URL đã xác định năm | `ok` thô | Ứng viên | Ngắn cần duyệt | Dưới 40 ký tự | Liên kết/lời dẫn | Tỷ lệ ứng viên |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2021 | 6.104 | 5.270 | 3.450 | 398 | 412 | 1.010 | 56,5% |
| 2022 | 2.917 | 2.313 | 1.452 | 181 | 208 | 472 | 49,8% |
| 2023 | 2.239 | 1.968 | 1.413 | 105 | 65 | 385 | 63,1% |
| 2024 | 1.325 | 1.106 | 794 | 46 | 111 | 155 | 59,9% |
| 2025 | 667 | 627 | 419 | 30 | 41 | 137 | 62,8% |
| 2026 | 611 | 552 | 218 | 5 | 3 | 326 | 35,7% |
| **Tổng có năm** | **13.863** | **11.836** | **7.746** | **765** | **840** | **2.485** | **55,9%** |

Trong 11.836 bài `ok`, Jeopardy có 11.791 và Attack-Defense có **45**. Chi tiết từng tổ hợp năm/thể thức, bao gồm `no_full_text` và `error`, có thể tái tạo từ `manifest.csv` hoặc stdout của `audit_corpus.py`; **Attack-Defense 2026 chỉ có 1 bài**. Các tỷ lệ năm có thể bị lệch do website và loại liên kết thay đổi theo thời gian, đặc biệt 2026.

| Năm | Thể thức | URL có năm | Ứng viên | Không vào nhóm ứng viên* | Tỷ lệ không vào |
|---|---|---:|---:|---:|---:|
| 2021 | Jeopardy | 6.087 | 3.440 | 2.647 | 43,5% |
| 2021 | Attack-Defense | 17 | 10 | 7 | 41,2% |
| 2022 | Jeopardy | 2.907 | 1.446 | 1.461 | 50,3% |
| 2022 | Attack-Defense | 10 | 6 | 4 | 40,0% |
| 2023 | Jeopardy | 2.230 | 1.405 | 825 | 37,0% |
| 2023 | Attack-Defense | 9 | 8 | 1 | 11,1% |
| 2024 | Jeopardy | 1.314 | 787 | 527 | 40,1% |
| 2024 | Attack-Defense | 11 | 7 | 4 | 36,4% |
| 2025 | Jeopardy | 664 | 416 | 248 | 37,3% |
| 2025 | Attack-Defense | 3 | 3 | 0 | 0,0% |
| 2026 | Jeopardy | 610 | 217 | 393 | 64,4% |
| 2026 | Attack-Defense | 1 | 1 | 0 | 0,0% |

* Gồm URL chưa lấy được văn bản **và** các bài đã lấy nhưng bị gắn cờ cần loại/xét lại; **không** phải tỷ lệ thiếu toàn văn đã xác minh. Phải đọc thêm mẫu từng nhóm, đặc biệt các ô có cỡ mẫu nhỏ.

## Kiểm tra mẫu thủ công

Lấy mẫu tái lập với `random.Random(14009)`: mỗi năm lấy ngẫu nhiên 5 Jeopardy và tối đa 2 Attack-Defense (năm 2026 chỉ có 1). Tổng **41 ID**, nhãn và lý do ngắn trong `manual_sample.csv`; đã đọc phần đầu/cuối của văn bản sau khi bỏ đoạn rác. **27/41** mẫu có bước giải hoặc kết quả rõ, **14/41** là liên kết ngoài, tóm tắt/chỉ đề bài, hoặc chỉ còn đoạn rác. Đây là **mẫu phân tầng không theo tỷ lệ**, không dùng tỷ lệ 27/41 để suy ra tỷ lệ toàn bộ corpus; đọc phần đầu/cuối cũng chưa chứng minh từng bài đầy đủ 100%.

Đối chiếu mẫu với sàng lọc tự động: **2/28 ứng viên** trong mẫu vẫn không phải lời giải; **1/1** bài `review_short` trong mẫu có bước giải. Vì vậy không thể coi nhãn tự động là nhãn sự thật.

## Quyết định chốt

1. **Chốt bản gốc và kiểm toán:** không đổi 14.713 metadata hoặc 11.836 tệp đã tải. Dùng `manifest.csv` làm chỉ mục trạng thái và giữ dấu vết kiểm tra.
2. **Chưa chốt được 11.836 tệp là corpus toàn văn hợp lệ.** Chỉ có **7.746 ứng viên thô**; còn 765 bài ngắn cần duyệt để tránh loại lời giải ngắn. Các bài dạng liên kết và nội dung rỗng không nên đưa vào phân tích văn bản.
3. Trước khi chạy analyzer, tạo tập dẫn xuất từ ID đã duyệt và **loại đoạn rác trên từng tệp** (không ghi đè file gốc); kiểm tra thêm mẫu ứng viên theo năm/thể thức và mẫu 765 bài ngắn. Báo cả số bài đầu vào, tỷ lệ bài loại, số bài không khớp từ khóa. **Không suy luận xu hướng KA/KU từ tập thô chưa làm sạch**, đặc biệt năm 2026.

Quy tắc kiểm toán tự động: sau khi loại đoạn rác đã nhận dạng ở cuối tệp, `<40` ký tự → `reject_short`; có URL và tối đa 70 ký tự chữ/số ngoài URL, không có từ chỉ bước giải quen thuộc → `reject_link_stub`; dài 40–199 ký tự còn lại → `review_short`; các trường hợp còn lại → `candidate`. Đây chỉ là bộ lọc ưu tiên đọc thủ công, không phải bộ phân loại được kiểm định.

## Phân tích trước nhóm ưu tiên (quyết định của nhóm)

Theo yêu cầu, **ưu tiên nhóm ứng viên** và để các nhóm ngắn/liên kết cho đợt sau. Đã bỏ thêm 2 ID được đọc mẫu và xác định không phải lời giải (`33968`, `32537`) khỏi 7.746 ứng viên, còn **7.744 bài trong danh sách ưu tiên sơ bộ**; không xóa dữ liệu gốc. Chạy lại bằng `python -B dataset_new/analyze_priority_corpus.py`; chỉ mục ID tại `dataset_new/audit/du_lieu/priority_ids.csv`. Script chỉ đọc và loại đoạn rác trong bộ nhớ khi tính thống kê; **chưa xuất bản sao văn bản đã làm sạch**.

| Năm sự kiện | Jeopardy | Attack-Defense | Tổng ưu tiên |
|---|---:|---:|---:|
| 2021 | 3.440 | 10 | 3.450 |
| 2022 | 1.445 | 5 | 1.450 |
| 2023 | 1.405 | 8 | 1.413 |
| 2024 | 787 | 7 | 794 |
| 2025 | 416 | 3 | 419 |
| 2026 | 217 | 1 | 218 |
| **Tổng** | **7.710** | **34** | **7.744** |

Nhóm ưu tiên trải trên **624 sự kiện, 5.531 cặp sự kiện–thử thách**; 7.737 bài lấy từ CTFtime và 7 bài từ tệp GitHub trực tiếp. Độ dài sau khi bỏ đoạn rác: **trung vị 2.021 ký tự**, bách phân vị 10/90 lần lượt **413 / 10.340 ký tự**. Jeopardy chiếm **99,56%**, nên không dùng các tỷ trọng gộp để suy diễn đặc điểm Attack-Defense. Năm 2026 chỉ có 218 ứng viên, **không thể suy giảm chủ đề chỉ từ số bài này**.

**Bản dẫn xuất đã tạo:** chạy `python -B dataset_new/prepare_priority_texts.py` để tạo **7.744 tệp** tại `dataset_new/analysis_ready/writeups/<năm>/<thể thức>/`. Đã kiểm tra đủ tệp, không còn đoạn `ctftimecanary` hay tệp rỗng; bản gốc không bị ghi đè. Chương trình kiểm tra hash gốc theo metadata và từ chối ghi đè bản dẫn xuất khác nội dung khi chạy lại. Thư mục bản gốc và bản dẫn xuất được `.gitignore` để tránh đưa nội dung bên thứ ba vào Git.

**Phạm vi kết luận:** Đây là *phân tích mô tả cấu trúc và độ phủ*, **không phải phân tích chủ đề KA/KU đã kiểm định** hoặc khẳng định cả 7.744 bài đã được xác thực thủ công. Mẫu đã đọc có 2 ứng viên sai; các ứng viên khác vẫn có thể là tóm tắt. `dataset/data/keywords.json` của tác giả chỉ là ví dụ 1 KA/1 KU; nhóm đã tạo bộ từ khóa **thử nghiệm** 8 KA/55 KU tại `dataset_new/keywords_team_pilot_v0.json` (xem `BAO_CAO_DU_AN.md`), không thay thế bộ 1.623 từ gốc chưa được công bố. Trước khi đối chiếu chủ đề với bài báo, cần báo tỷ lệ không khớp từ khóa, rà nhãn và sai gán từ trong bộ thử nghiệm. Đợt sau mới duyệt 765 bài ngắn, 2.485 bài dạng liên kết, 840 bài dưới ngưỡng và các URL chưa lấy được; mẫu có ID `39916` là lời giải ngắn có thể bổ sung sau khi duyệt.

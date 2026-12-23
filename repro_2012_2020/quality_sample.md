# Kiểm tra chất lượng trên một mẫu

Ngày 03/12/2026. Đối chiếu với `input_snapshot_2026-12-03.json`. Dùng bộ 1.162 từ khóa và quy tắc khớp của analyzer gốc. Kiểm tra SHA-256 khi đọc dữ liệu. Xem nội dung dưới dạng văn bản.

## Cách chọn mẫu

- Kiểm tra 6 tệp ngắn nhất theo số ký tự analyzer đọc được, phá hòa theo đường dẫn.
- Xáo ngẫu nhiên tối đa 120 tệp với seed `20261203`, lấy 8 tệp không có lượt khớp đầu tiên theo hàm đếm của analyzer.
- Lấy ngẫu nhiên 6 lượt khớp cho mỗi mục `payload`, `BC`, `DR`, `IR` từ danh sách vị trí khớp trên bộ dữ liệu. Đơn vị lấy mẫu là lượt khớp. Vị trí dùng chỉ số ký tự từ 0 trong văn bản giải mã UTF-8 trước khi chuyển đổi xuống dòng.
- Các nhận xét về bài có 0 lượt khớp dựa trên đoạn văn có thể đọc được trong mẫu. Đây là kiểm tra thăm dò do một người rà soát.

## Chất lượng văn bản

Cả 6 tệp ngắn nhất đều thiếu nội dung lời giải. Bốn tệp chỉ còn lời dẫn ngắn (`See` hoặc `link`), hai tệp chỉ còn trạng thái `Loading`.

| Nhận xét | Tệp |
|---|---|
| Lời dẫn ngắn | `2016/Jeopardy/4250.txt`, `4251.txt`, `4794.txt` cùng thư mục, `2019/Jeopardy/17053.txt` |
| Trạng thái tải | `2018/Attack-Defense/12137.txt`, `12138.txt` cùng thư mục |

Trong 8 tệp có 0 lượt khớp, 6 tệp có đoạn canary lặp lại, một dấu hiệu lẫn nội dung ngoài lời giải. Hai trong sáu tệp đó cũng có thông tin khác đáng chú ý: `2018/Jeopardy/10401.txt` giới thiệu một video, còn `2019/Jeopardy/14440.txt` mô tả việc tính khóa riêng. Hai tệp còn lại là `2016/Jeopardy/4532.txt`, có mô tả dịch ngược Java, và `2019/Jeopardy/14246.txt`, có quy trình xử lý ảnh và mã QR.

| Tệp 0 lượt khớp | Nhận xét |
|---|---|
| `2016/Jeopardy/4532.txt` | Dấu hiệu bỏ sót chủ đề dịch ngược phần mềm. |
| `2019/Jeopardy/14440.txt` | Dấu hiệu bỏ sót chủ đề mật mã. |
| `2019/Jeopardy/14246.txt` | Có lời giải. Cần đối chiếu CSEC2017 để xác nhận nhãn KU phù hợp. |
| `2018/Jeopardy/10401.txt` | Giới thiệu video, lẫn canary. |
| `2017/Jeopardy/5593.txt`, `2018/Jeopardy/10386.txt`, `2016/Jeopardy/3598.txt`, `2016/Jeopardy/3777.txt` | Các đoạn kiểm tra có canary, chưa đủ căn cứ để gán KU. |

## Kiểm tra ngữ cảnh lượt khớp

| Từ khóa | KU được gán | Sai ngữ cảnh | Chưa rõ | Ngữ cảnh quan sát được |
|---|---|---:|---:|---|
| `payload` | Physical Media | 5/6 | 1/6 | Tên tệp, biến hoặc dữ liệu thử thách. Một đoạn ngắn chưa đủ căn cứ xác định. |
| `BC` | Business Continuity, Disaster Recovery, and Incident Management | 6/6 | 0/6 | Địa chỉ hoặc chuỗi hex, tên khối dữ liệu. |
| `DR` | Cùng KU trên | 6/6 | 0/6 | Danh xưng Dr., TL;DR và chuỗi dữ liệu. |
| `IR` | Cùng KU trên | 6/6 | 0/6 | Biểu diễn trung gian, tùy chọn dòng lệnh, chuỗi dữ liệu hoặc từ trong câu tiếng Tây Ban Nha. |

Vị trí mẫu được ghi dưới dạng `tệp@chỉ_số`, theo đúng thứ tự rút mẫu:

- payload: `2018/Jeopardy/10366.txt@13468`, `2016/Jeopardy/2843.txt@1302`, `2019/Jeopardy/14941.txt@5207` (chưa rõ), `2020/Jeopardy/22778.txt@14109`, `2017/Jeopardy/7567.txt@894`, `2018/Jeopardy/11833.txt@646`.
- BC: `2017/Jeopardy/6704.txt@4238`, `2018/Jeopardy/11424.txt@941`, `2017/Jeopardy/7969.txt@757`, `2019/Jeopardy/16832.txt@31760`, `2019/Jeopardy/14474.txt@1143`, `2018/Jeopardy/12045.txt@9613`.
- DR: `2020/Jeopardy/23286.txt@14899`, `2020/Jeopardy/22356.txt@3`, `2020/Jeopardy/23220.txt@232221`, `2019/Jeopardy/16657.txt@375`, `2018/Jeopardy/11795.txt@10099`, `2019/Jeopardy/17061.txt@93`.
- IR: `2018/Jeopardy/10274.txt@14321`, `2016/Jeopardy/4360.txt@367`, `2020/Jeopardy/23216.txt@8626`, `2020/Jeopardy/23412.txt@9390`, `2020/Jeopardy/22452.txt@2357`, `2020/Jeopardy/22112.txt@2519`.

Trong 24 lượt khớp được chọn cho bốn từ khóa, 23 lượt sai ngữ cảnh và một lượt chưa rõ. Mẫu tập trung vào các từ đã bị nghi ngờ và các tệp có dấu hiệu chất lượng thấp. Các tỷ lệ chỉ áp dụng cho mẫu này. Kết quả cung cấp bằng chứng để diễn giải phép thử bỏ payload và xác định nhóm viết tắt cần đánh giá tiếp.

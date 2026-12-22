# Phân loại tự động — v0/v4 và cải tiến v5 sau audit G3

- **v0:** [`pilot_ka.csv`](pilot_ka.csv), [`pilot_ku.csv`](pilot_ku.csv) — dò từ khóa thử nghiệm; không phải tỷ lệ nhãn đúng.
- **v4 thăm dò:** [`classified_all_v4.csv`](classified_all_v4.csv) (mỗi ID một dòng), [`classified_all_v4.md`](classified_all_v4.md), [`v4_percentages.csv`](v4_percentages.csv) — nhãn gợi ý tự động hoàn toàn; v4 là phiên bản hiện hành từ 21/12/2026, gộp OSINT vào Human Security / Social Engineering. 17 ID nhóm trao đổi là lịch sử v1, không áp dụng vào v4.

- **v5:** [nhãn theo ID](classified_all_v5.csv), [tổng hợp](classified_all_v5.md), [bảng %](v5_percentages.csv), [ID thay đổi](v5_changes.csv) và [đối chiếu v4/v5](v5_comparison.md). Kết quả này bổ sung cho audit G3; các bảng G1 và báo cáo gốc vẫn dùng v4.

## V5 thay đổi gì?

`team_rules_v5_2026-12-21` dùng chung bộ đọc, từ điển, tiền xử lý và cách xuất nhãn với v4. V5 giữ 59/62 luật ngữ cảnh, thay ba luật mạng/quản trị bằng ba luật chặt hơn, thêm ba luật bảo trì (tổng 65) và xét riêng `teams.json` trong bước OSINT. Không có luật dựa trên ID, năm hay thể thức.

| Nhãn | Bằng chứng v5 tìm | Trường hợp cần phân biệt |
|---|---|---|
| Deployment and Maintenance | Mục sửa lỗi có mô tả hành động, sửa lỗ hổng hoặc lỗi cấu hình có hệ quả an ninh | `PATCH` trong HTTP, sửa script cá nhân; có KU này không đồng nghĩa có bản vá |
| Network Defense | Cấu hình biện pháp bảo vệ, hành động trên lưu lượng hoặc phân tích dấu hiệu xâm nhập | `ids`, `IPs`, `login`, khối dữ liệu trong PCAP |
| Systems Administration | Tác vụ quản trị có đối tượng là cụm máy, hạ tầng hoặc môi trường vận hành | Khởi chạy một dịch vụ, chỉ nhắc bản sao lưu |
| OSINT → Social Engineering | Truy xuất URL `teams.json` hoặc tra cứu/công bố dữ liệu đội theo ngữ cảnh | Chỉ có tên tệp hay URL, tệp cục bộ, tra cứu thất bại |

Các mẫu chủ yếu bằng tiếng Anh, có thể bỏ sót diễn đạt khác. Cần rà thủ công cả nhãn thêm lẫn nhãn mất, nhất là hai KU mạng và quản trị. Không suy ra xu hướng so với bài báo.

## Tái chạy từ `dataset_new/`

```sh
python -m unittest test_classify_all_v5
python classify_all_v5.py --mode new
python summarize_classifications.py v5
python compare_v5.py
```

Chỉ lệnh phân loại cần toàn văn local. Hai lệnh cuối tái tạo kết quả từ các CSV trong repo. `compare_v5.py` kiểm tra ID, thông tin đầu vào và mã băm phiếu G2 trước khi đối chiếu. Khi cần chạy thử, thêm `--limit 10` vào lệnh phân loại để ghi vào thư mục riêng.

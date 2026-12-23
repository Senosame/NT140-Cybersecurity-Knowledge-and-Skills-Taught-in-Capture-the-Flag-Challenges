# So sánh cách thu thập, làm sạch và lọc write-up CTF — bài báo 2020 và nhóm (v11)

**Phạm vi:** bài báo *Cybersecurity Knowledge and Skills Taught in Capture the Flag Challenges* (Švábenský và cộng sự, 2020), §4.2 và Bảng 2, so với corpus mới **2021–2026** của nhóm. Đây là **hai giai đoạn, hai quy trình khác nhau**; không dùng tỷ lệ giữ bài của bên này làm thước đo độ chính xác của bên kia.

## Bảng đối chiếu

| Tiêu chí | Bài báo gốc (2012–09/10/2020) | Nhóm (2021–2026, chốt 23/12/2026) |
|---|---|---|
| Cách tìm đầu vào | Duyệt CTFtime theo **sự kiện → thử thách → write-up**; trong thời điểm nghiên cứu có **23.517 mục write-up**. | Thu URL từ trang danh sách write-up, giới hạn bằng ngưỡng **ID ≥ 25000**; xác định **năm theo metadata sự kiện**, không coi ID là năm. Đã xử lý **14.713 URL**. |
| Phạm vi năm/thể thức | Sự kiện **01/01/2012–09/10/2020**; giữ Jeopardy hoặc Attack–Defense. | Sự kiện **2021–2026**; **832 URL** ngoài giai đoạn 2021–2026 bị loại. Năm 2026 chưa trọn kỳ. |
| Lấy nội dung CTFtime | Trích văn bản write-up từ trang CTFtime. | Dùng BeautifulSoup lấy chữ trong vùng mô tả `#id_description`, bỏ thẻ HTML và `script`/`style`; chữ trong liên kết vẫn có thể còn. |
| Liên kết ngoài/GitHub | Với bài chỉ có liên kết, theo **GitHub** và lấy tệp raw nếu văn bản khớp ít nhất một từ khóa; bỏ website ngoài khác và PDF. Nếu có cả CTFtime và GitHub, chọn bản có nhiều lượt khớp từ khóa hơn. | Chỉ theo **liên kết trực tiếp đến tệp GitHub** khi văn bản CTFtime ngắn hoặc là lời dẫn; không duyệt cả repo/website ngoài; không so số từ khóa để chọn giữa hai bản. |
| Làm sạch nội dung | Bỏ thẻ HTML/liên kết ngoài; loại bài **dưới 2 ký tự** sau làm sạch. | Yêu cầu văn bản tải về **ít nhất 40 ký tự**; bỏ đoạn rác `ctftimecanary` **trong bộ nhớ** khi tạo bản dẫn xuất; giữ nguyên bản tải về. Tập ưu tiên cần **≥200 ký tự** sau khi bỏ đoạn rác, không rơi vào link-stub; rà mẫu loại thủ công thêm **2 bài**. |
| Số lượng sau từng bước | **15.963 write-up** được tải/làm sạch/phân tích từ 23.517 mục: **15.879 Jeopardy / 84 Attack–Defense** (Bảng 2). | 14.713 URL → **11.836 tệp có văn bản (`ok`)**; 2.004 `no_full_text`; 832 ngoài năm; 41 HTTP 404. Chốt **7.744 tệp dẫn xuất ưu tiên**: **7.710 Jeopardy / 34 Attack–Defense · 624 sự kiện**. |

**Giải thích mẫu số:** 23.517 là tổng mục CTFtime tại thời điểm bài báo nghiên cứu; 14.713 là số URL nhóm đã xử lý ở giai đoạn khác — không phải cùng một tập khả dụng. Không lấy `15.963/23.517` so trực tiếp với `7.744/14.713` như hai tỷ lệ thu thập tương đương.

## Lọc bài và chất lượng dữ liệu

- Sau khi bỏ `ctftimecanary` trong bản dẫn xuất, 11.836 tệp `ok` được lọc thành: **840 `reject_short`** (<40 ký tự, gồm 280 bài trống), **2.485 `reject_link_stub`**, **765 `review_short`** (40–199 ký tự, để riêng chờ duyệt), **7.746 `candidate`** (≥200 ký tự); loại thủ công 2 bài → **7.744**.
- **7.744 là tập tệp dẫn xuất ưu tiên**, chưa xác nhận thủ công toàn bộ là lời giải đầy đủ. Ngưỡng độ dài, nhận diện link-stub và loại thủ công không xác nhận mọi tệp đều đủ toàn văn.
- Đọc mẫu 41 bài (phân tầng theo năm): 27/41 có bước giải rõ, 14/41 là liên kết/tóm tắt/đề bài; mẫu nhỏ, không suy rộng.
- Có **141 tệp trùng nội dung** (7.603 hash khác nhau trên 7.744 tệp); toàn văn chỉ lưu local, không đưa lên Git.

## Phân tích KA/KU: bài báo dùng từ khóa, nhóm dùng quy tắc

| Công đoạn | Bài báo gốc (§4.1, §4.3, §5.4) | Nhóm — bản chốt v11 |
|---|---|---|
| Chuẩn bị từ điển | Tác giả trích thủ công từ khóa từ hướng dẫn CSEC2017 rồi rà lại; thu **1.623 từ khóa** theo KA → KU → topic. | Từ điển thử nghiệm **254 từ/cụm từ** (`keywords_team_pilot_v0.json`) + từ khóa bổ sung trong mã; không có bộ 1.623 từ gốc. |
| Phân tích toàn văn | Đếm số lần từ khóa xuất hiện, chuẩn hóa lượt khớp trong từng bài rồi cộng theo KU/KA. | **Bộ quy tắc v11:** 254 từ nền + **122 luật ngữ cảnh**; gán đa KU, KA suy từ KU; OSINT → Human Security / Social Engineering; chạy tự động trên 7.744 tệp. |
| Rà thủ công | Chọn **80 write-up** để kiểm tra máy có khớp đúng từ thực sự xuất hiện; không phải kiểm định nhãn KA/KU theo nghĩa. | Chưa có nhãn người rà chốt; G2 100 case là assisted review (LLM gợi ý + người rà chốt); G3/100 ID cuối/tập chẩn đoán cũ là nhãn AI chưa qua người rà chốt. |
| Vai trò AI | Không dùng mô hình AI để gán nhãn toàn tập. | AI hỗ trợ đọc/tóm tắt/gợi ý nhãn khi thảo luận; kết quả phân loại hàng loạt do mã dò từ + 122 luật ngữ cảnh tạo ra; không dùng AI tự gán nhãn 7.744 bài. |

## Kết luận so sánh

- Nhóm tham khảo ý tưởng trích văn bản, sàng lọc và phân tích theo KA/KU, nhưng ngưỡng độ dài, cách thu thập liên kết, cách chọn CTFtime/GitHub và quy trình kiểm toán khác bài báo; đây là **bộ dữ liệu mở rộng/phân loại thăm dò**, không phải tái chạy cùng pipeline.
- **Không kết luận chủ đề tăng/giảm giữa 2012–2020 và 2021–2026**: khác corpus, từ điển/quy tắc và đơn vị đo (tỷ lệ bài mang nhãn v11 so với tỷ trọng lượt khớp từ khóa chuẩn hóa của bài báo).
- **Nguồn:** `dataset_new/audit/du_lieu/quality_report.md`, `dataset_new/audit/g1/g1_doi_chieu_mo_ta_bai_bao.md`, `dataset_new/audit/CHOT_DU_AN.md`, `dataset_new/audit/du_lieu/manifest.csv`, `priority_ids.csv`.

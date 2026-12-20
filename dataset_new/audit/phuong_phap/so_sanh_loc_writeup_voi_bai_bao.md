# So sánh cách thu thập, làm sạch và lọc write-up CTF

**Phạm vi:** bài báo *Cybersecurity Knowledge and Skills Taught in Capture the Flag Challenges* (Švábenský và cộng sự, 2020), §4.2 và Bảng 2, so với tập mới **2021–2026** của nhóm. Đây là **hai giai đoạn và hai quy trình khác nhau**; không dùng tỷ lệ giữ bài của bên này làm thước đo độ chính xác của bên kia.

## Bảng dùng trong báo cáo

| Tiêu chí | Bài báo gốc (2012–09/10/2020) | Nhóm (2021–2026, chốt 09/12/2026) |
|---|---|---|
| Cách tìm đầu vào | Duyệt CTFtime theo **sự kiện → thử thách → write-up**; trong thời điểm nghiên cứu có **23.517 mục write-up** trên CTFtime. | Thu URL từ các trang danh sách write-up và giới hạn bằng ngưỡng **ID ≥ 25000**; sau đó xác định **năm theo sự kiện**, không coi ID là năm. Đã xử lý **14.713 URL**. |
| Phạm vi năm/thể thức | Sự kiện từ **01/01/2012 đến 09/10/2020**; các write-up được giữ thuộc Jeopardy hoặc Attack-Defense. | Sự kiện **2021–2026**, theo metadata sự kiện; Hack Quest được gộp với Jeopardy theo quy ước. **832 URL** đã xử lý nằm ngoài khoảng năm. Năm 2026 chưa trọn kỳ. |
| Lấy nội dung CTFtime | Trích văn bản của write-up từ trang CTFtime. | Dùng BeautifulSoup lấy chữ trong vùng mô tả `#id_description`; bỏ thẻ HTML khi trích chữ và loại `script`/`style`. **Chữ hiển thị trong liên kết vẫn có thể còn**. |
| Liên kết ngoài/GitHub | Với bài chỉ có liên kết, theo **GitHub** và lấy nội dung tệp raw **nếu văn bản khớp ít nhất một từ khóa**; bỏ các website ngoài khác và PDF không xử lý. Nếu có cả CTFtime và GitHub, lấy **bản có nhiều lượt khớp từ khóa an ninh mạng hơn**. | Chỉ theo **liên kết trực tiếp đến tệp GitHub** khi văn bản CTFtime ngắn hoặc là lời dẫn; không duyệt cả repo/website ngoài và **không so số từ khóa để chọn giữa hai bản**. Bài có URL bên trong văn bản vẫn có thể được lưu. |
| Làm sạch nội dung | Bỏ thẻ HTML và liên kết ngoài; **loại bài ngắn hơn 2 ký tự sau làm sạch** (từ khóa ngắn nhất dài 2 ký tự). | Khi tải, yêu cầu văn bản ít nhất **40 ký tự**. Kiểm toán offline phát hiện và bỏ một **mẫu đoạn rác `ctftimecanary` đã nhận biết** trong bản dẫn xuất; **giữ nguyên bản tải về**. Bài ưu tiên cần **≥200 ký tự sau bước này** và không rơi vào nhóm link-stub mà bộ lọc nhận ra; rà mẫu loại thêm **2 ứng viên chỉ là mô tả/đề bài**. Không tuyên bố đã xóa mọi URL/đoạn rác. |
| Số lượng sau từng bước | **15.963 write-up** được tải, làm sạch và phân tích từ **23.517 mục**; **15.879 Jeopardy / 84 Attack-Defense** (Bảng 2). | **11.836 tệp có văn bản** được lưu (`ok`, chưa chứng minh đủ toàn văn); **2.004** `no_full_text`, **832** ngoài năm, **41** HTTP 404. Chọn **7.744 ID/tệp dẫn xuất sạch** để phân loại thử: **7.710 Jeopardy / 34 Attack-Defense**. |

**Giải thích mẫu số:** 23.517 là tổng mục CTFtime tại thời điểm bài báo nghiên cứu, **không phải** tập URL nhóm thu được; 14.713 là số URL **nhóm đã xử lý** ở giai đoạn khác, **không phải** số write-up khả dụng trên CTFtime toàn giai đoạn 2021–2026. Không lấy `15.963/23.517` so trực tiếp với `7.744/14.713` như hai tỷ lệ thu thập tương đương.

**Chất lượng sau lọc:** nhóm chốt **7.744 tệp làm đầu vào phiên bản hiện tại**, nhưng đây chỉ là **ứng viên ưu tiên**. Ngưỡng 40/200 ký tự, nhận diện link-stub và việc loại 2 bài bằng tay **không xác nhận** tất cả 7.744 đều là lời giải đầy đủ. Khi rà vẫn có bài chỉ có script, một câu tóm tắt hoặc liên kết đến lời giải ngoài; phải ghi `cần xem lại`/`thiếu toàn văn`, không ép gán KA/KU.

## Phân tích KA/KU: bài báo dùng từ khóa, nhóm dùng quy tắc; AI hỗ trợ ở đâu?

| Công đoạn | Bài báo gốc (§4.1, §4.3, §5.4) | Nhóm ở thời điểm báo cáo |
|---|---|---|
| Chuẩn bị từ điển | Một tác giả **trích thủ công** các từ khóa từ hướng dẫn CSEC2017, tác giả khác **rà lại** và lặp bước trích/rà; thu **1.623 từ khóa** xếp theo KA → KU → topic. | Nhóm tự tạo `keywords_team_pilot_v0.json`, **254 từ/cụm từ thử nghiệm** theo 8 KA/55 KU; không có bộ 1.623 từ gốc. V1 sử dụng từ điển này **cộng quy tắc ngữ cảnh trong mã**. |
| Phân tích toàn văn toàn tập | Chương trình **đếm số lần từ khóa xuất hiện**, chuẩn hóa lượt khớp **trong từng write-up**, rồi cộng theo KU/KA và tổng hợp; không lấy nhãn từ tag `Web/Pwn/Rev` của CTF. | Các script `analyze_pilot_topics.py` (v0) và `classify_all_v3_exploratory.py` (v1) **dò từ/cụm từ và áp dụng quy tắc**, tạo bảng v3 **mỗi ID một dòng** cho 7.744 tệp. Đây là **rule-based**, **không phải đưa 7.744 bài cho mô hình AI tự đọc/gán nhãn**. |
| Rà bằng con người | Chọn **80 write-up** và kiểm tra thủ công máy có khớp **đúng từ thực sự xuất hiện** hay không; **không phải** kiểm định nhãn KA/KU đúng về ngữ nghĩa. | Nhóm đã trao đổi/chọn nhãn cho **17 ca ban đầu**; một số ca khác được **AI trợ lý hỗ trợ tóm tắt, đề xuất và phân biệt nhãn**, rồi nhóm quyết định qua hội thoại. Đây **không phải** hai người gán nhãn độc lập hoặc đánh giá độ chính xác v1. |
| Kiểm định nhãn | Bài báo không báo precision/recall KA/KU dựa trên nhãn chuẩn do người đọc gán. | Đã chuẩn bị phiếu trống nhãn cho mẫu 120 ID để **hai người** rà độc lập, **chưa hoàn thành**. **9 ID** trong phiếu đã được đem ra trao đổi với trợ lý nên **cần thay bằng 9 ID mới cùng tầng** trước khi dùng mẫu để đo độ đúng. Chưa có precision/recall/F1. |

**Vai trò chính xác của AI trong dự án nhóm:** AI trợ lý có thể **giải thích write-up, gợi ý KU, chỉ ra gán nhầm và giúp soạn quy tắc/tài liệu** khi nhóm thảo luận một số bài. Kết quả chạy hàng loạt v0/v3 vẫn do **mã dò từ và quy tắc** tạo ra; 17 ca đã trao đổi được **đánh dấu riêng** trong bảng v3, không biến các nhãn còn lại thành nhãn con người hoặc nhãn AI đã xác minh. Các ca rà có hỗ trợ về sau **chưa được nhập lại vào bảng v3**. Mẫu đã dùng để phát triển quy tắc **không dùng lại** làm tập kiểm định chính thức.

> **Câu viết ngắn cho phương pháp của nhóm:** “Nhóm xây dựng từ điển thử nghiệm và bộ quy tắc ngữ cảnh để sàng lọc tự động 7.744 write-up theo 8 KA/55 KU. AI chỉ hỗ trợ thảo luận một số trường hợp khó; nhãn nhóm quyết định qua trao đổi được tách khỏi gợi ý máy. Nhóm chưa dùng mô hình AI để tự phân loại toàn bộ corpus và chưa hoàn thành kiểm định KA/KU bởi hai người đánh giá độc lập.”

## Đoạn ngắn đề xuất đặt trên slide

> **Quy trình nhóm không trùng bài báo:** tác giả duyệt CTFtime theo sự kiện/thử thách, theo một số liên kết GitHub, so số lượt khớp từ khóa giữa hai bản, rồi bỏ văn bản dưới 2 ký tự; thu 15.963 write-up giai đoạn 2012–2020. Nhóm xử lý 14.713 URL giai đoạn mới, tải 11.836 tệp văn bản, làm sạch đoạn rác đã biết và **chốt 7.744 tệp ứng viên ≥200 ký tự** để sàng lọc KA/KU. **Độ dài không bảo đảm đủ toàn văn; kết quả gán nhãn hiện chưa được kiểm định chính thức.**

**Câu trả lời nếu được hỏi “có tái hiện bước lọc của bài báo không?”**: *“Nhóm tham khảo ý tưởng trích văn bản, sàng lọc và phân tích theo KA/KU, nhưng ngưỡng độ dài, thu thập liên kết, cách chọn CTFtime/GitHub và quy trình kiểm toán khác tác giả. Vì vậy đây là bộ dữ liệu mở rộng/phân loại thăm dò, không phải tái chạy cùng pipeline.”*

## Nguồn kiểm chứng

- **Bài báo gốc:** `2101.01421.pdf` ở thư mục cha của repo, **§4.1–4.3, Bảng 2** (đặc biệt §4.2 về tải và lọc; §4.3 về phân tích từ khóa). Bài báo không phát hành toàn văn tập cũ hoặc bộ **1.623 từ khóa**; các con số gốc chỉ dùng làm **mốc tham khảo đã công bố**.
- **Mã nhóm:** [`download_full_text.py`](../../download_full_text.py) (`parse_writeup`, `process`, ngưỡng 40, lựa chọn GitHub); [`audit_corpus.py`](../../audit_corpus.py) (phân loại `candidate`, `review_short`, `reject_*` và bỏ đoạn rác đã biết); [`analyze_priority_corpus.py`](../../analyze_priority_corpus.py) (loại 2 ID sai); [`prepare_priority_texts.py`](../../prepare_priority_texts.py) (tạo tệp dẫn xuất ≥200 ký tự, kiểm tra hash bản gốc, không ghi đè); [`analyze_pilot_topics.py`](../../analyze_pilot_topics.py) và [`classify_all_v3_exploratory.py`](../../classify_all_v3_exploratory.py) (sàng lọc KA/KU theo từ khóa/quy tắc).
- **Bảng và giới hạn:** [`manifest.csv`](../du_lieu/manifest.csv), [`priority_ids.csv`](../du_lieu/priority_ids.csv), [`quality_report.md`](../du_lieu/quality_report.md), [`comparability_audit.md`](../../comparability_audit.md). Quy tắc chọn bài mới **không giống** cách bài báo chọn nguồn có số lượt khớp cao hơn; khác biệt này có thể ảnh hưởng phân bố KA/KU.

**Lưu ý diễn giải:** Bài báo đếm **lượt khớp từ khóa và chuẩn hóa trong từng bài**, còn bảng v3 của nhóm gán **nhãn đa KU bằng từ điển/quy tắc khác**. Do vậy không suy luận “chủ đề tăng/giảm so với bài báo” bằng phép so phần trăm trực tiếp.

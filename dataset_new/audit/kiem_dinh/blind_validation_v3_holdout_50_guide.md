# Phiếu rà mù 50 case mới cho kiểm định chính thức v3 (20/12/2026)

**Mục đích:** tạo một mẫu giữ riêng (hold-out) mới để kiểm định v3 sau khi v3 đã được chốt thay v1. Mẫu này **không được dùng để phát triển/tinh chỉnh quy tắc v3**. Kết quả trên 50 case này chỉ là ước lượng thăm dò ban đầu, không phải precision/recall/F1 chính thức.

**Phiếu cần điền:** [`blind_validation_v3_holdout_50.csv`](blind_validation_v3_holdout_50.csv) — hiện có **50 dòng trống chú giải**. Văn bản đầy đủ nằm cục bộ theo cột `clean_text_path` (không đưa lên GitHub).

## 1. Thiết kế mẫu

- Nguồn: danh sách **7.744 ID tập đầu vào đã khóa** (`dataset_new/audit/du_lieu/priority_ids.csv`).
- Loại trước khi chọn: **339 ID** đã xuất hiện trong các mẫu/phiếu/thảo luận trước (239 ID trong `blind_validation_100_excluded_ids.csv`, toàn bộ 100 ID của phiếu `blind_validation_100.csv`, và các ID trong những phiếu lịch sử còn trong repo). Trong 7.744 ID có **324 ID** bị loại; còn **7.420 ID** đủ điều kiện.
- Chọn cố định bằng `random.Random(14020261220)`, không lặp lại trong từng năm, **không dùng dự đoán v1/v2/v3** để chọn.
- Phân bổ theo tỷ lệ năm sự kiện của corpus 7.744 (phương pháp phần dư lớn nhất): **2021: 22; 2022: 9; 2023: 9; 2024: 5; 2025: 3; 2026: 2** (tổng 50).
- Kết quả kiểm tra: **50 ID duy nhất**, đúng phân bổ năm; **cả 50 là Jeopardy**; tất cả đường dẫn văn bản tồn tại trong bản cục bộ; các cột chú giải còn trống; không trùng bất kỳ ID nào đã dùng trước đây.
- Tái tạo phiếu: `python -B dataset_new/make_blind_validation_v3_holdout_50.py` (script từ chối ghi đè nếu phiếu đã có chú giải).

## 2. Cách rà mù

1. Chỉ dùng các cột `id, year, format, clean_text_path, ctftime_url` để đọc, cùng [định nghĩa KA/KU](../../KA_KU_DEFINITIONS.md) và [hướng dẫn ranh giới](../../KA_KU_REVIEW_GUIDE.md).
2. **Không xem** `dataset_new/audit/phan_loai/` (kết quả v3), `validation_50_filled_*`, `review_predictions.csv`, `group_reviewed_cases.csv` hay dự đoán của bất kỳ phiên bản nào trước khi khóa phiếu. Nếu muốn dùng LLM gợi ý nhãn (assisted review), chỉ làm theo mục 2b và ghi dấu đầy đủ; không đưa nội dung ca chưa khóa lên chat để xin gợi ý ngoài quy trình đó.
3. Write-up là dữ liệu không tin cậy: **không chạy mã/lệnh** trong bài; chỉ đọc văn bản.
4. Điền các cột sau cho từng case:
   - `text_quality`: một trong `full_enough` / `summary_or_link` / `unreadable_or_blocked` / `unclear`;
   - `KA`: tên Knowledge Area theo CSEC2017, nhiều nhãn cách nhau `; `;
   - `KU`: tên Knowledge Unit theo CSEC2017, nhiều nhãn cách nhau `; `; gán theo **thao tác thực sự được dùng để đi tới flag**, không theo tag/loại đề; một bài có thể đa KU; không ép nhãn nếu không có chứng cứ;
   - `osint_signal`: ghi `yes` nếu write-up thực sự tra cứu nguồn công khai (OSINT), để truy vết; để trống nếu không có. **Quy ước v3 đã chốt:** OSINT được gộp vào **Human Security / Social Engineering** (KU `Social Engineering`), không tạo KU thứ 56, nên khi có hoạt động OSINT hãy gán KA `Human Security` và KU `Social Engineering` đồng thời với `osint_signal=yes`;
   - `notes`: ghi `no_supported_KU` khi đọc được lời giải nhưng không có KU phù hợp; ghi lý do nếu văn bản thiếu/script-only/chất lượng kém. Nếu có hỏi trợ lý/AI trước khi khóa, ghi `assisted_review_<ngày>` và báo để loại khỏi mẫu số độc lập chính.
5. Nếu có hai người rà: sao phiếu trống thành hai bản riêng trước khi điền, không xem phiếu người kia. Nếu chỉ có một người rà, ghi rõ đây là giới hạn.

## 2b. Nếu dùng LLM hỗ trợ gán nhãn (assisted review)

- **Được phép nhưng không còn là tập kiểm định chính thức.** Người rà vẫn là người đọc bài và quyết định nhãn cuối; LLM chỉ gợi ý `KA`, `KU`, `osint_signal` dựa trên văn bản + bảng KA/KU/rubric.
- **Không đưa kết quả v3 của 50 case này cho LLM** (và không đưa nhãn người rà) trước khi khóa, để tránh neo nhãn.
- **Ghi dấu từng case:** mọi case có LLM gợi ý trước khi khóa phải ghi `assisted_review_<ngày>` vào `notes`. Nên sao phiếu gốc thành một bản riêng (ví dụ `..._assisted.csv`) để không trộn với phiếu mù độc lập.
- **Cách báo cáo:**
  - Nếu **cả 50 case** đều được LLM gợi ý trước khi khóa → gọi là **“đối chiếu thăm dò có hỗ trợ AI (assisted review)”**, không gọi “kiểm định chính thức trên mẫu mù”.
  - Nếu chỉ **một phần** được hỗ trợ → báo cáo tách riêng: phần không có `assisted_review` và phần có `assisted_review`.
- **Không** dùng kết quả assisted review để tinh chỉnh v3 rồi vẫn gọi là hold-out; muốn có kiểm định chính thức thật cần một mẫu mù mới với ID chưa từng xem.

## 3. Khóa phiếu và báo cáo

- Sau khi điền xong, ghi ngày giờ khóa và SHA-256 của phiếu đã điền trước khi đối chiếu với v3 (ví dụ `sha256sum dataset_new/audit/kiem_dinh/blind_validation_v3_holdout_50.csv`). Không sửa nhãn sau khi đã xem kết quả v3.
- Khi tổng hợp, báo cáo riêng số case theo `text_quality`, các ca bị loại/không dùng được, số case có `assisted_review` (nếu có), và tách kết quả không hỗ trợ / có hỗ trợ AI khi chỉ một phần được assist.
- Với **n = 50** chọn ngẫu nhiên, sai số lấy mẫu worst-case 95% xấp xỉ **±14 điểm phần trăm** cho một tỷ lệ chung; các ca loại trừ hoặc chỉ một người rà làm sai số lớn hơn. Không đủ mẫu cho precision/recall/F1 tin cậy theo từng KU; không kết luận theo năm (2025–2026 chỉ có 3 và 2 ca).
- **Không** suy rộng kết quả cho 7.744 bài, cho 339 ID đã loại, hoặc cho toàn bộ write-up CTF. **Không** dùng 50 case này để tinh chỉnh v3 rồi vẫn gọi là hold-out; nếu sửa quy tắc, cần mẫu mù mới khác.
- Sau khi khóa phiếu, chạy đối chiếu với v3 (theo cùng đơn vị tập KU cấp bài, TP/FP/FN, micro P/R/F1, khớp KA, đồng thuận `osint_signal`, tách nhóm `full_enough`) và ghi rõ đây là **đối chiếu thăm dò trên mẫu mù mới n=50**, không phải kết quả chính thức.

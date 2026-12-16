# Định hướng đồ án sau bước đánh giá v1

**Cập nhật:** 16/12/2026. **Phạm vi:** đồ án NT140 — phân tích write-up CTF 2021–2026 theo CSEC2017. Tài liệu này trả lời câu hỏi *“đánh giá xong thì làm gì tiếp?”* và định nghĩa thứ tự công việc, sản phẩm kiểm tra được, vai trò và giới hạn cần giữ.

**Điều chỉnh 16/12/2026:** mẫu rà hiện hành đã giảm từ 120 xuống **25 case** (`audit/kiem_dinh/blind_validation_25_guide.md`, `blind_validation_25.csv`). Các bước dưới đây dùng n=25; với cỡ mẫu này chỉ báo cáo **thăm dò/đếm lỗi**, không đủ mẫu cho precision/recall/F1 tin cậy theo từng KU và không suy rộng cho 7.744 bài.

## 0. Mốc đã chốt trước khi đánh giá

| Hạng mục | Trạng thái | Bằng chứng |
|---|---|---|
| Corpus đầu vào v1 | **Đã khóa**: 7.744 tệp dẫn xuất ứng viên (7.710 Jeopardy / 34 Attack-Defense; 624 sự kiện) | `dataset_new/audit/du_lieu/corpus_sha256_manifest_v1.csv`, `priority_ids.csv` |
| Từ điển/quy tắc | v0 254 từ/cụm từ, 8 KA/55 KU; v1 thêm quy tắc ngữ cảnh, đa KU, OSINT riêng | `dataset_new/audit/phan_loai/`, `keywords_team_pilot_v0.json` |
| Định nghĩa KA/KU | Bản dịch tham khảo từ CSEC2017, 8 KA/55 KU | `dataset_new/KA_KU_DEFINITIONS.md`, `KA_KU_REVIEW_GUIDE.md` |
| Mẫu kiểm định mù hiện hành (16/12/2026) | **Phiếu gọn 25 case**: chọn cố định bằng seed `14020261216` từ 110 dòng còn trống của phiếu 120 v2; 10 ca đã điền/assisted bị loại; 4–5 ca/năm (2024 có 5); toàn Jeopardy; các cột chú giải trống. | `dataset_new/audit/kiem_dinh/blind_validation_25_guide.md`, `blind_validation_25.csv` |
| Lịch sử phiếu 120 v2 | 120 ID (mỗi năm 10 v1-có-KU + 10 v1-không-KU); 9 ID lộ nhãn đã thay bằng ID cùng tầng; 10 dòng đầu phiếu người 1 đã điền `assisted_review`, không phải nhãn mù độc lập. | `blind_validation_reviewer_1.csv`, `_2.csv`, `blind_validation_sample_v2_changes.csv` |

**Điều chưa có:** phiếu 25 đã khóa, số đo tin cậy của v1 (với n=25 chỉ thăm dò), kết luận G1/G3 đã kiểm định, phiếu kỹ năng G4.

## 1. Nguyên tắc xuyên suốt (không thay đổi)

1. **Không sửa âm thầm đầu vào.** Mọi thay đổi 7.744 tệp phải tạo phiên bản corpus mới; mã/tài liệu phải ghi rõ phiên bản.
2. **Không dùng AI hoặc hội thoại thay cho hai người rà độc lập.** Ca mới nào đã đưa lên chat để xin gợi ý thì không còn dùng làm ca kiểm định mù.
3. **Không đồng nhất độ phủ với độ đúng.** Tỷ lệ 54,93% bài có KU v1 chỉ là độ phủ gợi ý.
4. **Không so sánh hai giai đoạn 2012–2020 vs 2021–2026** như hai phép đo cùng pipeline (thiếu toàn văn/bộ 1.623 từ khóa cũ).
5. **Không push toàn văn write-up** của bên thứ ba lên GitHub; dữ liệu tải về và tập sạch nằm ngoài Git.
6. **Phân biệt rõ:** nhãn tự động v1/v2, 17 ca nhóm đã trao đổi (`group_reviewed_not_independent`), và nhãn tham chiếu độc lập sắp có.

## 2. Các bước sau khi hoàn tất phiếu rà 25 case

### Bước 1 — Khóa phiếu và kiểm tra tính toàn vẹn

- Mỗi người rà (nếu có hai người, mỗi người giữ bản riêng) nộp phiếu; ghi **thời điểm khóa** và SHA-256 của phiếu trước khi đối chiếu với người khác.
- Kiểm tra: đúng 25 ID, không thiếu dòng, không sửa cột `id/year/format`; mọi cột chú giải bắt buộc (`text_quality`, `notes` khi cần) đã điền; không có nội dung dự đoán bị dán vào phiếu.
- Nếu có hai người rà, hai phiếu không được trộn trước khi khóa. Chỉ sau khi ghi nhận trạng thái “locked” mới mở đối chiếu.

**Sản phẩm:** phiếu 25 đã điền + biên bản khóa (thời gian/hash), lưu riêng khỏi repo công khai nếu chứa nhận xét nội bộ.

### Bước 2 — Phân tích chất lượng văn bản trước khi chấm nhãn

- Thống kê `text_quality`: `full_enough` / `summary_or_link` / `unreadable_or_blocked` / `unclear`; tách cảnh báo bảo mật/không đọc được.
- Quy tắc báo cáo: **metric chính chỉ tính trên ca được đánh giá đủ chứng cứ (`full_enough`)** (nếu có hai người: ca cả hai đều thấy đủ); các ca tóm tắt/liên kết/không đọc được báo cáo **riêng** cùng mẫu số, không ép gán KU.
- Ghi lại các ca một người thấy đủ, người kia thấy thiếu (nếu có) để chốt sau đối chiếu.

**Sản phẩm:** bảng chất lượng 25 bài; danh sách ca loại khỏi mẫu số chính kèm lý do.

### Bước 3 — Đo mức đồng thuận và chốt nhãn tham chiếu

- Với từng KU (và KA suy ra từ KU): lập bảng 2×2 giữa hai người rà (có/không) trên các ca đủ chứng cứ.
- Báo cáo: tỷ lệ đồng thuận từng KU/KA, **Cohen's κ** là **chỉ mô tả** (n=25 quá nhỏ để κ cá từng KU có ý nghĩa), danh sách bất đồng kèm bằng chứng văn bản ngắn.
- Bất đồng được chốt bởi **người điều phối/người thứ ba** (hoặc hai người thảo luận có biên bản) *sau khi khóa phiếu*; lý do giữ/bỏ từng KU được ghi lại. **OSINT chốt riêng ở `CTF_skill`**, không phải KU thứ 56.
- Không ép mỗi bài phải có KU; bài không có KU phù hợp phải phân biệt với bài thiếu dữ liệu (`no_supported_KU` so với `unclear`/`unreadable_or_blocked`).

**Sản phẩm:** bảng nhãn tham chiếu (reference labels) cho 25 ID; bảng bất đồng + biên bản chốt; không dùng 17 ca cũ hay 10 ca assisted làm nhãn tham chiếu cho mẫu này.

### Bước 4 — Đánh giá v1 (G2)

- So v1 với nhãn tham chiếu trên tập chính `full_enough`, **n = 25**:
  - **Không báo precision/recall/F1 tin cậy theo từng KU** vì mỗi KU có quá ít ca. Chỉ đếm số ca v1 gợi ý đúng / gán thêm (FP) / bỏ sót (FN) trên 25 ca và mô tả kèm ví dụ; nếu nêu tỷ lệ gộp KA/tổng thì ghi rõ chỉ là **thăm dò, mẫu số rất nhỏ**.
  - Tách riêng lỗi **gán thêm (FP)** và **bỏ sót (FN)**; đếm riêng các bài v1 để trống KU; đối chiếu OSINT riêng.
  - KA: suy từ KU theo quy ước đã công bố; không tự ý cộng điểm hai lần.
- **Không báo “đúng x/25 = độ chính xác toàn tập”**: mẫu 25 chọn theo năm từ mẫu phân tầng, không đại diện tỷ lệ 7.744 và quá nhỏ để ước lượng tỷ lệ toàn tập; không suy rộng.
- Ghi rõ giới hạn: n=25 (4–5 ca/năm), **toàn Jeopardy** (không có Attack-Defense), 2026 chưa trọn kỳ, không đủ ca cho hầu hết KU.

**Sản phẩm:** báo cáo kiểm định v1: chất lượng văn bản, đồng thuận (nếu có), bảng đếm lỗi/ ví dụ FP/FN và kết luận “v1 gợi ý đúng/sai ở những ca nào; chưa thể kết luận độ chính xác toàn tập”.

### Bước 5 — Phân tích lỗi và phát triển phiên bản mới (v3) có kiểm soát

- **Phân loại lỗi** từ các ca FP/FN: từ đa nghĩa, phủ định, câu lệnh bị bỏ qua, thiếu giải thích, chỉ script/tóm tắt, ngôn ngữ khác, rác HTML/link, quy ước mở rộng gây nhầm, OSINT bị gán KU hoặc ngược lại.
- **Tách mẫu phát triển:** lập một tập phát triển riêng (ví dụ 60–120 ID mới, seed lưu, loại mọi ID đã dùng ở mẫu 60, 17 ca, toàn bộ phiếu 120 v2 kể cả 25 ca hiện hành và 10 ca assisted, và 9 ID lộ nhãn cũ) để xem trước/sửa quy tắc. Có thể chấp nhận rà một người ở tập phát triển, nhưng phải ghi rõ.
- **Khóa quy tắc v3 trước khi kiểm tra.** Không tối ưu trực tiếp trên 25 ca hiện hành; muốn kiểm chứng v3 phải có **tập kiểm định giữ riêng mới, lớn hơn** (hoặc chấp nhận báo cáo v3 chỉ là thăm dò, chưa kiểm định). Giữ nguyên v0/v1/v2 đã công bố; mọi thay đổi từ điển/quy tắc là phiên bản mới có thay đổi ghi lại.
- Cải tiến ưu tiên dựa trên lỗi thật, không chỉ tăng độ phủ: xử lý phủ định, biên KU, OSINT, chất lượng văn bản; thêm từ đồng nghĩa có bằng chứng.

**Sản phẩm:** báo cáo phân tích lỗi; script + từ điển v3 (nếu có); kết quả kiểm tra trên tập giữ riêng; bảng so sánh v1–v3 với cùng điều kiện.

## 3. Định hướng theo từng research gap sau kiểm định

| Hướng | Sau khi có kiểm định v1/v3 thì làm gì | Giới hạn phải giữ |
|---|---|---|
| **G1 — Chủ đề trong tập mới** | Trình bày phân bố KA/KU **từ nhãn đã rà trên 25 ca** như bằng chứng thăm dò/bổ trợ kiểm tra quy tắc, nêu rõ n rất nhỏ; không suy ra phân bố toàn 7.744 bài. | **Không kết luận tăng/giảm trước–sau 2020** nếu không có toàn văn kỳ cũ và cùng pipeline. Không bỏ qua thiên lệch chọn bài/thiếu toàn văn. |
| **G2 — Độ đúng nhãn KA/KU** | Đóng góp chính: quy trình rà mù, nhật ký thay 9 ID lộ nhãn, phiếu 25 case, đếm lỗi gán thêm/bỏ sót và phân tích lỗi; công khai vai trò AI (`assisted_review`, 17 ca cũ) và giới hạn n=25. | Không báo precision/recall/F1 tin cậy theo KU; không báo độ chính xác toàn 7.744 từ mẫu 25; không gọi v2/v3 đúng hơn v1 nếu chưa có số đo. |
| **G3 — Hai thể thức** | Chỉ **mô tả** khác biệt Jeopardy/Attack-Defense trong tập nhóm; nêu rõ chỉ 34 Attack-Defense và mẫu 25 không có Attack-Defense; nếu muốn có ca minh họa Attack-Defense thì chọn riêng, ghi rõ không đại diện. | Không khẳng định khác biệt thống kê, không dùng p-value như kết luận; không so hai giai đoạn. |
| **G4 — Kỹ năng quan sát được** | Chọn **2–3 write-up đủ đề + lời giải** (ưu tiên ca chưa dùng làm kiểm định hoặc đã chốt xong), lập phiếu phân biệt *kiến thức* và *thao tác/kỹ năng*, trích bằng chứng ngắn, ghi tiêu chí/tiêu chí đánh giá và giới hạn. | Không suy thành hiệu quả học tập nếu chưa đánh giá người học; không chứng minh mọi bài đều có kỹ năng tương ứng sâu. |
| **Đóng gói & tái lập** | README, báo cáo, slide, manifest SHA-256, phiên bản corpus/từ điển/quy tắc, hướng dẫn tái chạy lệnh không cần corpus, tuyên bố bản quyền/AI/an toàn. | Không push văn bản write-up; không đưa số liệu chưa kiểm định thành kết luận. |

## 4. Sản phẩm và tiêu chí hoàn thành

| # | Sản phẩm | Tiêu chí chấp nhận | Phụ thuộc |
|---|---|---|---|
| 1 | Phiếu 25 đã khóa + biên bản | Đủ 25 ID; không sửa sau khóa; có thời gian/hash | Người rà |
| 2 | Bảng chất lượng văn bản | Phân loại 25 ca, có mẫu số rõ | 1 |
| 3 | Bảng đồng thuận/bất đồng + nhãn tham chiếu | Có mô tả bất đồng/lý do chốt; κ chỉ định tính do n nhỏ | 1–2 |
| 4 | Báo cáo G2 (v1) | Đếm lỗi/FP/FN + ví dụ + giới hạn n=25; không hứa precision/recall/F1 KU | 3 |
| 5 | Phân tích lỗi + v3 (nếu kịp) | Có phiên bản quy tắc, tập phát triển tách riêng, kết quả trên tập giữ riêng | 4 |
| 6 | Phân bố G1 sau rà | Có nhãn tham chiếu thăm dò, không kết luận hai kỳ | 4–5 |
| 7 | Phiếu kỹ năng G4 (2–3 ca) | Có bằng chứng thao tác, tiêu chí, giới hạn | Có thể bắt đầu sau khi khóa phiếu |
| 8 | Báo cáo + slide + repo | Số liệu khớp nguồn, liên kết sống, ghi rõ trạng thái và giới hạn | 1–7 |

## 5. Phân công và lịch đề xuất

**Vai trò tối thiểu:** người rà (hiện có một phiếu 25 case; nếu cần hai người độc lập thì tạo bản sao riêng trước khi điền), người điều phối/chốt bất đồng. Nếu nhóm có 3 thành viên, có thể dùng người thứ ba làm trọng tài; nếu không, thảo luận sau khi khóa và ghi biên bản.

| Thời gian gợi ý | Việc | Kết quả |
|---|---|---|
| Ngày 1–2 | Người rà đọc 25 ca trong `blind_validation_25.csv` và điền phiếu; **không xem** `phan_loai/`, `review_predictions.csv`, `group_reviewed_cases.csv` | Phiếu 25 hoàn chỉnh |
| Ngày 3 | Khóa phiếu, kiểm tra chất lượng văn bản, bắt đầu đối chiếu (nếu có hai phiếu) | Biên bản khóa + bảng chất lượng |
| Ngày 4–5 | Chốt bất đồng, đánh giá thăm dò v1, viết danh sách lỗi | Nhãn tham chiếu + báo cáo G2 nháp |
| Tuần 2 | Nếu kịp: tập phát triển riêng → v3; chuẩn bị 2–3 ca G4 | v3 (đang thử) + phiếu G4 nháp |
| Tuần 3 | Kiểm tra giữ riêng, cập nhật G1/G3, chốt báo cáo/slide, rà repo & quyền dữ liệu | Bản trình bày cuối |

**Ưu tiên tối thiểu nếu thiếu thời gian:** hoàn tất **bước 1–4 (khóa phiếu + chất lượng + đồng thuận + G2 v1)** và cập nhật slide; v3 chỉ làm khi còn thời gian và phải tách khỏi kết quả kiểm định v1. Không bỏ bước 1–3 để chạy nhanh v3.

## 6. Rủi ro và cách xử lý

| Rủi ro | Dấu hiệu | Cách xử lý |
|---|---|---|
| Cỡ mẫu 25 quá nhỏ | Không đủ ca cho từng KU; metric bất ổn | Chỉ báo cáo thăm dò/đếm lỗi và giới hạn; không tuyên bố precision/recall/F1 cho KU hay độ chính xác toàn tập |
| Hai người bất đồng nhiều | Đồng thuận thấp, chênh ranh giới KU | Chốt bằng quy tắc/bằng chứng văn bản, ghi biên bản; không sửa phiếu gốc |
| Ca mới bị đưa lên chat | Nội dung/ID mới xuất hiện trong hội thoại | Loại khỏi mẫu mù, ghi lý do; nếu cần thay bằng ID cùng tầng và ghi nhật ký như đợt thay 9 ID |
| Làm v3 trên chính 25 ca hiện hành | Quy tắc “vừa khớp” mẫu kiểm định | Giữ 25 ca (và lịch sử 120) làm kiểm định; cần tập giữ riêng mới, lớn hơn cho v3 |
| Vượt phạm vi so sánh hai giai đoạn | Xuất hiện bảng “tăng/giảm so với 2020” không có cùng pipeline | Chặn ở mức trình bày; chỉ đối chiếu mô tả có giới hạn |
| Dữ liệu cá nhân/bản quyền | Chuẩn bị push văn bản hoặc ZIP | Dừng; chỉ công bố mã, URL, metadata, bảng tổng hợp |

## 7. Câu hỏi cần nhóm chốt trước khi thực hiện

1. Ai là người rà 1, người rà 2 và người điều phối/chốt bất đồng?
2. Hạn chót thuyết trình/báo cáo để quyết định có đủ thời gian làm v3 + tập giữ riêng không?
3. Hình thức báo cáo/slide cuối: giữ bản tiếng Việt + repo, có cần bản English abstract không?
4. Có cần liên hệ giảng viên/người hướng dẫn để xác nhận mẫu 2–3 ca G4 và tiêu chí đánh giá không?

## 8. Đường dẫn tài liệu liên quan

- **Phiếu rà hiện hành:** [`audit/kiem_dinh/blind_validation_25_guide.md`](audit/kiem_dinh/blind_validation_25_guide.md), [`blind_validation_25.csv`](audit/kiem_dinh/blind_validation_25.csv)
- Lịch sử phiếu 120 v2: [`audit/kiem_dinh/blind_validation_guide.md`](audit/kiem_dinh/blind_validation_guide.md)
- Định nghĩa KA/KU: [`KA_KU_DEFINITIONS.md`](KA_KU_DEFINITIONS.md), quy ước nhóm: [`KA_KU_REVIEW_GUIDE.md`](KA_KU_REVIEW_GUIDE.md)
- Manifest đầu vào: [`audit/du_lieu/corpus_sha256_manifest_v1.csv`](audit/du_lieu/corpus_sha256_manifest_v1.csv)
- Kết quả v1 thăm dò: [`audit/phan_loai/`](audit/phan_loai/), G1: [`audit/g1/`](audit/g1/)
- Báo cáo tổng hợp: [`../NT140.md`](../NT140.md); bản đồ repo: [`../PROJECT_FILES.md`](../PROJECT_FILES.md)

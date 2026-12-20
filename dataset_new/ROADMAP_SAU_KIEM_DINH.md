# Định hướng đồ án sau bước đánh giá v1 (tài liệu lịch sử; v3 đã thay v1)

**Cập nhật:** 16/12/2026; **chú thích 20/12/2026:** v3 đã thay thế v1 (OSINT→Human Security/Social Engineering, tự động hoàn toàn); các mục “v1” dưới đây là lịch sử, hiện hành dùng v3 và cần kiểm định chính thức v3. **Phạm vi:** đồ án NT140 — phân tích write-up CTF 2021–2026 theo CSEC2017. Tài liệu này trả lời câu hỏi *“đánh giá xong thì làm gì tiếp?”* và định nghĩa thứ tự công việc, sản phẩm kiểm tra được, vai trò và giới hạn cần giữ.

**Điều chỉnh 16/12/2026:** mẫu rà chẩn đoán là **100 case** (`audit/kiem_dinh/blind_validation_100_guide.md`, `blind_validation_100.csv`), chọn ngẫu nhiên phân bổ theo năm từ 7.520 ID đủ điều kiện. Phiếu 120 v2 và phiếu gọn 25 chỉ còn là lịch sử. Với n=100, nếu dùng được toàn bộ, sai số lấy mẫu worst-case 95% cho một tỷ lệ chung khoảng **±10 điểm %** — chỉ là ước lượng tổng thể **thăm dò**; không đủ mẫu cho precision/recall/F1 tin cậy theo từng KU.

**Cập nhật 20/12/2026:** đã tạo thêm **phiếu mù mới 50 case** cho kiểm định chính thức v3 (`audit/kiem_dinh/blind_validation_v3_holdout_50_guide.md`, `blind_validation_v3_holdout_50.csv`): seed `14020261220`, 50 ID từ 7.420 ID đủ điều kiện (loại 324 ID đã dùng), phân bổ 22/9/9/5/3/2, cả 50 Jeopardy, hiện trống chú giải. Nếu dùng LLM gợi ý nhãn, ghi `assisted_review_<ngày>` và gọi là **assisted review**, không phải tập kiểm định chính thức; xem mục 2b trong hướng dẫn.

## 0. Mốc đã chốt trước khi đánh giá

| Hạng mục | Trạng thái | Bằng chứng |
|---|---|---|
| Corpus đầu vào v1 | **Đã khóa**: 7.744 tệp dẫn xuất ứng viên (7.710 Jeopardy / 34 Attack-Defense; 624 sự kiện) | `dataset_new/audit/du_lieu/corpus_sha256_manifest_v1.csv`, `priority_ids.csv` |
| Từ điển/quy tắc | v0 254 từ/cụm từ, 8 KA/55 KU; v3 thêm quy tắc ngữ cảnh, đa KU, OSINT→Human Security/Social Engineering (thay v1) | `dataset_new/audit/phan_loai/`, `keywords_team_pilot_v0.json` |
| Định nghĩa KA/KU | Bản dịch tham khảo từ CSEC2017, 8 KA/55 KU | `dataset_new/KA_KU_DEFINITIONS.md`, `KA_KU_REVIEW_GUIDE.md` |
| **Mẫu kiểm định mù chẩn đoán (16/12/2026)** | **Phiếu 100 case**: chọn ngẫu nhiên bằng seed `14020261217` từ 7.520 ID sau khi loại 239 ID đã dùng/thảo luận; phân bổ năm 2021–2026: 45/19/18/10/5/3; cả 100 là Jeopardy; đã điền 50 case | `audit/kiem_dinh/blind_validation_100_guide.md`, `blind_validation_100.csv`, `dataset_new/make_blind_validation_sample_100.py` |
| **Mẫu mù mới cho v3 (20/12/2026)** | **Phiếu 50 case**: seed `14020261220`, 7.420 ID đủ điều kiện (loại 324 ID), phân bổ năm 22/9/9/5/3/2, cả 50 Jeopardy; **chưa điền chú giải** | `audit/kiem_dinh/blind_validation_v3_holdout_50_guide.md`, `blind_validation_v3_holdout_50.csv`, `dataset_new/make_blind_validation_v3_holdout_50.py` |
| Lịch sử mẫu cũ | Phiếu 25 và 120 v2 cũ đã được **lưu trữ ngoài repo**; danh sách 239 ID bị loại khỏi mẫu 100 ở file bên cạnh. | `audit/kiem_dinh/blind_validation_100_excluded_ids.csv` |

**Điều chưa có:** phiếu 50 case mù mới đã điền/khóa, số đo tin cậy độc lập của v3 (nếu có cũng chỉ thăm dò), kết luận G1/G3 đã kiểm định, phiếu kỹ năng G4. Nếu dùng LLM gợi ý nhãn cho mẫu mới thì chỉ gọi là **assisted review**; phiếu chẩn đoán 100 case cũng chưa khóa đủ 100.

## 1. Nguyên tắc xuyên suốt (không thay đổi)

1. **Không sửa âm thầm đầu vào.** Mọi thay đổi 7.744 tệp phải tạo phiên bản corpus mới; mã/tài liệu phải ghi rõ phiên bản.
2. **Không dùng AI hoặc hội thoại thay cho người rà độc lập.** Ca nào đã đưa lên chat để xin gợi ý thì không còn dùng làm ca kiểm định mù; ghi `assisted_review_<ngày>` và loại khỏi mẫu số chính.
3. **Không đồng nhất độ phủ với độ đúng.** Tỷ lệ 59,32% bài có KU v3 chỉ là độ phủ gợi ý.
4. **Không so sánh hai giai đoạn 2012–2020 vs 2021–2026** như hai phép đo cùng pipeline (thiếu toàn văn/bộ 1.623 từ khóa cũ).
5. **Không push toàn văn write-up** của bên thứ ba lên GitHub; dữ liệu tải về và tập sạch nằm ngoài Git.
6. **Phân biệt rõ:** nhãn tự động v3, 17 ca nhóm là lịch sử v1 (`group_reviewed_not_independent`), 10 ca `assisted_review`, và nhãn tham chiếu độc lập sắp có.

## 2. Các bước sau khi hoàn tất phiếu rà 100 case

### Bước 1 — Khóa phiếu và kiểm tra tính toàn vẹn

- Mỗi người rà (nếu có hai người, mỗi người giữ bản sao riêng từ file trống) nộp phiếu; ghi **thời điểm khóa** và SHA-256 của phiếu trước khi đối chiếu với người khác.
- Kiểm tra: đúng **100 ID**, không thiếu dòng, không sửa cột `id/year/format`; mọi cột chú giải bắt buộc (`text_quality`, `notes` khi cần) đã điền; không có nội dung dự đoán bị dán vào phiếu; đánh dấu các ca `assisted_review` nếu có.
- Nếu có hai người rà, hai phiếu không được trộn trước khi khóa. Chỉ sau khi ghi nhận trạng thái “locked” mới mở đối chiếu.

**Sản phẩm:** phiếu 100 đã điền + biên bản khóa (thời gian/hash), lưu riêng khỏi repo công khai nếu chứa nhận xét nội bộ.

### Bước 2 — Phân tích chất lượng văn bản trước khi chấm nhãn

- Thống kê `text_quality`: `full_enough` / `summary_or_link` / `unreadable_or_blocked` / `unclear`; tách cảnh báo bảo mật/không đọc được.
- Quy tắc báo cáo: **metric chính chỉ tính trên ca được đánh giá đủ chứng cứ (`full_enough`)** (nếu có hai người: ca cả hai đều thấy đủ); các ca tóm tắt/liên kết/không đọc được/assisted báo cáo **riêng** cùng mẫu số, không ép gán KU.
- Mẫu số dùng được sau loại trừ thường <100; nêu rõ tỷ lệ dùng được và sai số tăng tương ứng.

**Sản phẩm:** bảng chất lượng 100 bài; danh sách ca loại khỏi mẫu số chính kèm lý do.

### Bước 3 — Đo mức đồng thuận và chốt nhãn tham chiếu

- Với từng KU/KA: lập bảng đồng thuận giữa hai người rà (có/không) trên các ca đủ chứng cứ; nếu chỉ một người rà, ghi rõ không có kiểm tra đồng thuận.
- Báo cáo: tỷ lệ đồng thuận và **Cohen's κ** là **chỉ mô tả**, nhất là theo từng KU (100 ca vẫn quá ít để κ theo KU có ý nghĩa), danh sách bất đồng kèm bằng chứng văn bản ngắn.
- Bất đồng được chốt bởi **người điều phối/người thứ ba** (hoặc hai người thảo luận có biên bản) *sau khi khóa phiếu*; lý do giữ/bỏ từng KU được ghi lại. **OSINT được gộp vào Human Security / Social Engineering từ v3**, không phải KU thứ 56.
- Không ép mỗi bài phải có KU; bài không có KU phù hợp phải phân biệt với bài thiếu dữ liệu (`no_supported_KU` so với `unclear`/`unreadable_or_blocked`).

**Sản phẩm:** bảng nhãn tham chiếu (reference labels) cho 100 ID; bảng bất đồng + biên bản chốt; không dùng 17 ca cũ, 10 ca assisted hay lịch sử 25/120 làm nhãn tham chiếu cho mẫu này.

### Bước 4 — Đánh giá v3 (G2)

- So v3 với nhãn tham chiếu trên tập chính `full_enough` (tối đa 100 ca):
  - **Ước lượng tổng thể thăm dò:** tỷ lệ gợi ý đúng/sai (ví dụ lỗi gán thêm FP, bỏ sót FN) cho các ca dùng được; nêu rõ mẫu số thực tế và sai số lấy mẫu worst-case ~±10 điểm % chỉ đạt khi gần đủ 100 ca, chọn ngẫu nhiên, không loại nhiều.
  - **Không báo precision/recall/F1 tin cậy theo từng KU**: 100 ca chia cho 55 KU thì nhiều KU có 0–vài ca; chỉ định tính/đếm lỗi và ví dụ cho KU nổi bật, ghi rõ không kết luận cho từng KU.
  - Tách riêng lỗi **gán thêm (FP)** và **bỏ sót (FN)**; đếm riêng bài v3 để trống KU; đối chiếu tín hiệu OSINT (đã gộp vào Social Engineering).
  - KA: suy từ KU theo quy ước đã công bố; không tự ý cộng điểm hai lần.
- **Không báo “đúng x/100 = độ chính xác toàn tập”** nếu mẫu số nhỏ hơn nhiều do loại chất lượng/assisted hoặc không theo thiết kế; mẫu 100 chỉ đại diện xấp xỉ cho **7.520 ID đủ điều kiện**, **không suy rộng cho 239 ID đã loại** (đã dùng/thảo luận trước).
- Ghi rõ giới hạn: n=100, năm 2025/2026 chỉ có 5/3 ca nên không kết luận theo năm; **toàn bộ Jeopardy** (không có Attack-Defense); không kết luận xu hướng hay khác biệt thể thức.

**Sản phẩm:** báo cáo kiểm định v3: chất lượng văn bản, đồng thuận (nếu có), ước lượng tổng thể thăm dò/đếm lỗi có mẫu số, ví dụ FP/FN và giới hạn.

### Bước 5 — Phân tích lỗi và phát triển phiên bản mới (v3) có kiểm soát

- **Phân loại lỗi** từ các ca FP/FN: từ đa nghĩa, phủ định, câu lệnh bị bỏ qua, thiếu giải thích, chỉ script/tóm tắt, ngôn ngữ khác, rác HTML/link, quy ước mở rộng gây nhầm, OSINT bị gán KU hoặc ngược lại.
- **Tách mẫu phát triển:** lập một tập phát triển riêng (ví dụ 60–120 ID mới, seed lưu) loại mọi ID đã dùng: mẫu 60, 17 ca, 41 ca kiểm toán, toàn bộ 100 ca hiện hành, phiếu 25/120 và các ID thảo luận/assisted cũ. Có thể chấp nhận rà một người ở tập phát triển, nhưng phải ghi rõ.
- **Khóa quy tắc v3 trước khi kiểm tra.** Không tối ưu trực tiếp trên 100 ca hiện hành; muốn kiểm chứng v3 phải có **tập kiểm định giữ riêng mới, đủ lớn** (hoặc chấp nhận báo cáo v3 chỉ là thăm dò, chưa kiểm định). Giữ nguyên v0/v3/v2 đã công bố; mọi thay đổi từ điển/quy tắc là phiên bản mới có thay đổi ghi lại.
- Cải tiến ưu tiên dựa trên lỗi thật, không chỉ tăng độ phủ: xử lý phủ định, biên KU, OSINT, chất lượng văn bản; thêm từ đồng nghĩa có bằng chứng.

**Sản phẩm:** báo cáo phân tích lỗi; script + từ điển v3 (nếu có); kết quả kiểm tra trên tập giữ riêng; bảng so sánh v1–v3 với cùng điều kiện.

## 3. Định hướng theo từng research gap sau kiểm định

| Hướng | Sau khi có kiểm định v3 thì làm gì | Giới hạn phải giữ |
|---|---|---|
| **G1 — Chủ đề trong tập mới** | Trình bày phân bố KA/KU như ước lượng **thăm dò** trên mẫu 100 (nếu mẫu số dùng được đủ lớn), nêu rõ nguồn/luật chọn mẫu và sai số; không suy rộng cho 239 ID bị loại. | **Không kết luận tăng/giảm trước–sau 2020** nếu không có toàn văn kỳ cũ và cùng pipeline. Không bỏ qua thiên lệch chọn bài/thiếu toàn văn. |
| **G2 — Độ đúng nhãn KA/KU** | Đóng góp chính: quy trình rà mù, nhật ký thay 9 ID lộ nhãn, phiếu 100 case, đếm lỗi gán thêm/bỏ sót và phân tích lỗi; công khai vai trò AI (`assisted_review`, 17 ca cũ) và giới hạn n=100. | Không báo precision/recall/F1 tin cậy theo KU; không báo độ chính xác toàn 7.744 từ mẫu 100; không gọi v2/v3 đúng hơn v1 nếu chưa có số đo. |
| **G3 — Hai thể thức** | Chỉ **mô tả** khác biệt Jeopardy/Attack-Defense trong tập nhóm; nêu rõ chỉ 34 Attack-Defense và mẫu 100 không có Attack-Defense; nếu muốn có ca minh họa Attack-Defense thì chọn riêng, ghi rõ không đại diện. | Không khẳng định khác biệt thống kê, không dùng p-value như kết luận; không so hai giai đoạn. |
| **G4 — Kỹ năng quan sát được** | Chọn **2–3 write-up đủ đề + lời giải** (ưu tiên ca chưa dùng làm kiểm định hoặc đã chốt xong), lập phiếu phân biệt *kiến thức* và *thao tác/kỹ năng*, trích bằng chứng ngắn, ghi tiêu chí/tiêu chí đánh giá và giới hạn. | Không suy thành hiệu quả học tập nếu chưa đánh giá người học; không chứng minh mọi bài đều có kỹ năng tương ứng sâu. |
| **Đóng gói & tái lập** | README, báo cáo, slide, manifest SHA-256, phiên bản corpus/từ điển/quy tắc, hướng dẫn tái chạy lệnh không cần corpus, tuyên bố bản quyền/AI/an toàn. | Không push văn bản write-up; không đưa số liệu chưa kiểm định thành kết luận. |

## 4. Sản phẩm và tiêu chí hoàn thành

| # | Sản phẩm | Tiêu chí chấp nhận | Phụ thuộc |
|---|---|---|---|
| 1 | Phiếu 100 đã khóa + biên bản | Đủ 100 ID; không sửa sau khóa; có thời gian/hash; đánh dấu ca assisted | Người rà |
| 2 | Bảng chất lượng văn bản | Phân loại 100 ca, có mẫu số dùng được rõ | 1 |
| 3 | Bảng đồng thuận/bất đồng + nhãn tham chiếu | Có mô tả bất đồng/lý do chốt; κ chỉ định tính (nếu có 2 người) | 1–2 |
| 4 | Báo cáo G2 (v3) | Ước lượng tổng thể thăm dò/đếm lỗi + FP/FN + ví dụ + giới hạn n=100; không hứa PRF theo KU | 3 |
| 5 | Phân tích lỗi + v3 (nếu kịp) | Có phiên bản quy tắc, tập phát triển tách riêng, kết quả trên tập giữ riêng | 4 |
| 6 | Phân bố G1 sau rà | Có nhãn tham chiếu thăm dò, nêu mẫu số/sai số, không kết luận hai kỳ | 4–5 |
| 7 | Phiếu kỹ năng G4 (2–3 ca) | Có bằng chứng thao tác, tiêu chí, giới hạn | Có thể bắt đầu sau khi khóa phiếu |
| 8 | Báo cáo + slide + repo | Số liệu khớp nguồn, liên kết sống, ghi rõ trạng thái và giới hạn | 1–7 |

## 5. Phân công và lịch đề xuất

**Vai trò tối thiểu:** người rà (hiện có một phiếu 100 case; nếu cần hai người độc lập thì tạo bản sao riêng trước khi điền), người điều phối/chốt bất đồng. Nếu nhóm có 3 thành viên, có thể dùng người thứ ba làm trọng tài; nếu không, thảo luận sau khi khóa và ghi biên bản.

| Thời gian gợi ý | Việc | Kết quả |
|---|---|---|
| Ngày 1–3 | Người rà đọc 100 ca trong `blind_validation_100.csv` và điền phiếu; **không xem** `phan_loai/`, `review_predictions.csv`, `group_reviewed_cases.csv` | Phiếu 100 hoàn chỉnh |
| Ngày 4 | Khóa phiếu, kiểm tra chất lượng văn bản, bắt đầu đối chiếu (nếu có hai phiếu) | Biên bản khóa + bảng chất lượng |
| Ngày 5–6 | Chốt bất đồng, đánh giá thăm dò v3, viết danh sách lỗi | Nhãn tham chiếu + báo cáo G2 nháp |
| Tuần 2 | Nếu kịp: tập phát triển riêng → v3; chuẩn bị 2–3 ca G4 | v3 (đang thử) + phiếu G4 nháp |
| Tuần 3 | Kiểm tra giữ riêng, cập nhật G1/G3, chốt báo cáo/slide, rà repo & quyền dữ liệu | Bản trình bày cuối |

**Ưu tiên tối thiểu nếu thiếu thời gian:** hoàn tất **bước 1–4 (khóa phiếu + chất lượng + đồng thuận + G2 v3)** và cập nhật slide; kiểm định chính thức v3 chỉ làm khi còn thời gian và phải tách khỏi kết quả kiểm định v1. Không bỏ bước 1–3 để chạy nhanh v3.

## 6. Rủi ro và cách xử lý

| Rủi ro | Dấu hiệu | Cách xử lý |
|---|---|---|
| Loại nhiều bài do chất lượng/assisted | Mẫu số dùng được <100 đáng kể | Báo cáo đúng mẫu số; ước lượng chỉ còn thăm dò, sai số lớn hơn ±10 điểm % |
| Không đủ ca cho từng KU | Mỗi KU chỉ 0–vài ca | Chỉ báo cáo chung/định tính và ví dụ; không tuyên bố precision/recall/F1 cho KU |
| Hai người bất đồng nhiều | Đồng thuận thấp, chênh ranh giới KU | Chốt bằng quy tắc/bằng chứng văn bản, ghi biên bản; không sửa phiếu gốc |
| Ca mới bị đưa lên chat | Nội dung/ID mới xuất hiện trong hội thoại | Ghi `assisted_review` và loại khỏi mẫu số chính; không dùng làm ca kiểm định mù |
| Làm v3 trên chính 50/100 ca đã dùng | Quy tắc “vừa khớp” mẫu kiểm định | Giữ 50 case đã dùng làm chẩn đoán; cần tập giữ riêng mới cho v3 |
| Vượt phạm vi so sánh hai giai đoạn | Xuất hiện bảng “tăng/giảm so với 2020” không có cùng pipeline | Chặn ở mức trình bày; chỉ đối chiếu mô tả có giới hạn |
| Dữ liệu cá nhân/bản quyền | Chuẩn bị push văn bản hoặc ZIP | Dừng; chỉ công bố mã, URL, metadata, bảng tổng hợp |

## 7. Câu hỏi cần nhóm chốt trước khi thực hiện

1. Ai là người rà 1, người rà 2 và người điều phối/chốt bất đồng?
2. Hạn chót thuyết trình/báo cáo để quyết định có đủ thời gian làm v3 + tập giữ riêng không?
3. Hình thức báo cáo/slide cuối: giữ bản tiếng Việt + repo, có cần bản English abstract không?
4. Có cần liên hệ giảng viên/người hướng dẫn để xác nhận mẫu 2–3 ca G4 và tiêu chí đánh giá không?

## 8. Đường dẫn tài liệu liên quan

- **Phiếu chẩn đoán 100 case:** [`audit/kiem_dinh/blind_validation_100_guide.md`](audit/kiem_dinh/blind_validation_100_guide.md), [`blind_validation_100.csv`](audit/kiem_dinh/blind_validation_100.csv)
- **Phiếu mù mới 50 case cho v3:** [`audit/kiem_dinh/blind_validation_v3_holdout_50_guide.md`](audit/kiem_dinh/blind_validation_v3_holdout_50_guide.md), [`blind_validation_v3_holdout_50.csv`](audit/kiem_dinh/blind_validation_v3_holdout_50.csv), script [`make_blind_validation_v3_holdout_50.py`](make_blind_validation_v3_holdout_50.py)
- Script tạo mẫu 100: [`make_blind_validation_sample_100.py`](make_blind_validation_sample_100.py)
- Danh sách ID loại trừ của mẫu 100: [`audit/kiem_dinh/blind_validation_100_excluded_ids.csv`](audit/kiem_dinh/blind_validation_100_excluded_ids.csv). Các phiếu lịch sử 25/120 đã lưu trữ ngoài repo.
- Định nghĩa KA/KU: [`KA_KU_DEFINITIONS.md`](KA_KU_DEFINITIONS.md), quy ước nhóm: [`KA_KU_REVIEW_GUIDE.md`](KA_KU_REVIEW_GUIDE.md)
- Manifest đầu vào: [`audit/du_lieu/corpus_sha256_manifest_v1.csv`](audit/du_lieu/corpus_sha256_manifest_v1.csv)
- Kết quả v3 thăm dò: [`audit/phan_loai/`](audit/phan_loai/), G1: [`audit/g1/`](audit/g1/)
- Báo cáo tổng hợp: [`../NT140.md`](../NT140.md); bản đồ repo: [`../PROJECT_FILES.md`](../PROJECT_FILES.md)

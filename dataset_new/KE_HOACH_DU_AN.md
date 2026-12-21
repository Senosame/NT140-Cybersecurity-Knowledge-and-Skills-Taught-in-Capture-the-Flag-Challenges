# Kế hoạch dự án NT140

**Cập nhật:** 21/12/2026 (kế hoạch gốc 17/12; cập nhật trạng thái hiện hành ở §0 và §2C). **Đề tài:** phân tích kiến thức/kỹ năng an ninh mạng trong write-up CTF theo CSEC2017. **Cấu trúc kế hoạch:** (1) tái hiện bài báo → (2) nâng cấp dataset, bộ quét và cách quét/phân loại → (3) so sánh, phân tích kết quả.

## 0. Mục tiêu và nguyên tắc

**Mục tiêu cuối:** có bộ dữ liệu write-up CTF có thể kiểm toán, công cụ/quy trình phân loại KA/KU giải thích được, bằng chứng kiểm định chất lượng nhãn, và báo cáo phân tích có giới hạn rõ ràng.

**Sản phẩm chính:**

1. Báo cáo tái hiện bài báo 2012–2020, kèm mã/nhật ký/khác biệt so với bài gốc.
2. Tập dữ liệu 2021–2026 được nâng cấp (metadata, nguồn, chất lượng, phiên bản, băm SHA-256) và bộ quét/phương pháp phân loại có thể chạy lại.
3. Kết quả v4, G2 100 case tập phát triển (assisted review, in-sample), tập mù mới 100 case với nhãn AI tham chiếu, G3/G4 và bảng so sánh có giới hạn phương pháp.
4. Báo cáo, slide, repo và hướng dẫn tái chạy.

**Sáu nguyên tắc không thương lượng:**

- **Không công bố toàn văn write-up bên thứ ba lên GitHub**; chỉ chia sẻ mã, URL, metadata, bảng tổng hợp và manifest băm. Bản tải về/tập sạch giữ cục bộ, có kiểm soát.
- **Không sửa âm thầm corpus đã chốt.** Mọi thay đổi tệp/ID/phiên bản phải tạo phiên bản mới, ghi lý do và chạy lại các bảng liên quan.
- **Không đánh đồng độ phủ với độ đúng.** 67,77% bài có KU v4 là độ phủ gợi ý, không phải precision/recall.
- **Không suy rộng quá mẫu.** Mẫu 100 case chỉ cho ước lượng tổng thể thăm dò (sai số lý thuyết ~±10 điểm % nếu dùng được toàn bộ); không đủ cho precision/recall/F1 tin cậy theo từng KU, không suy rộng cho 239 ID đã loại hay toàn bộ 7.744 bài.
- **Không kết luận xu hướng 2012–2020 vs 2021–2026** nếu hai giai đoạn không được chạy bằng cùng một pipeline trên dữ liệu kiểm chứng tương đương.
- **Không dùng AI/hội thoại thay cho người rà độc lập.** Ca đã đưa lên chat để xin gợi ý phải ghi `assisted_review_<ngày>` và loại khỏi mẫu số chính; nhãn tự động, nhãn nhóm trao đổi và nhãn kiểm định chính thức phải tách riêng.

## Hiện trạng đầu vào (cập nhật 21/12/2026)

| Hạng mục | Đã có | Còn thiếu / cần làm |
|---|---|---|
| Tái hiện bài báo | Bạn cùng nhóm đã thực hiện; repo có mã analyzer gốc, 15.963 URL và tài liệu phương pháp | **Bàn giao/chốt hồ sơ tái hiện**: mã, nhật ký, bảng kết quả, từ điển tái hiện, khác biệt và nguồn kiểm chứng |
| Dataset mới | 14.713 URL → 11.836 tệp có văn bản → **7.744 tệp dẫn xuất chốt** (7.710 Jeopardy / 34 Attack-Defense; 624 sự kiện); manifest SHA-256 từng tệp | Kiểm tra chất lượng toàn văn còn thiếu; xử lý 141 tệp trùng nội dung; định rõ phạm vi nâng cấp nếu thêm nguồn mới |
| Bộ quét | Script tải/extract hiện có (`download_full_text.py`, `prepare_priority_texts.py`, `audit_corpus.py`...), có kiểm thử đơn vị cho downloader | Bổ sung kiểm thử hồi quy, báo cáo lỗi link/stub, giới hạn host/rate-limit, ghi phiên bản; **không tải lại/ghi đè bừa bãi** |
| Cách phân loại | Từ điển v0 254 từ/cụm từ cho 8 KA/55 KU; **v4 hiện hành** (`team_rules_v4_2026-12-21`) thêm 62 luật ngữ cảnh, đa KU, OSINT→Human Security/Social Engineering; các phiên bản cũ đã lưu trữ ngoài repo; định nghĩa KA/KU từ CSEC2017 | Chưa có nhãn người chốt cho tập mù mới; cần **kiểm định chính thức v4** trên tập giữ riêng mới nếu muốn kết luận chắc hơn |
| Đánh giá | G2 100 case tập phát triển (seed `14020261221`) đã khóa, v4 in-sample 96/100; tập mù mới 100 case (seed `14120261221`; v4 khóa trước khi rút mẫu) đã có nhãn AI tham chiếu: 36/100 khớp KU, 75/100 nếu lệch 1 KU; G3/G4 đã có bản định tính | Nhãn AI chưa qua người rà chốt; không gọi 96/100 hay 36,0% là kết quả chính thức; không tinh chỉnh v4 trên tập mù mới |
| Tài liệu | `NT140.md`, `BAO_CAO_DU_AN.md`, `README.md`, `PROJECT_FILES.md`, `KA_KU_DEFINITIONS.md`, `KA_KU_REVIEW_GUIDE.md`, `ROADMAP_SAU_KIEM_DINH.md`, slide notes | Đã đồng bộ số liệu v4/G2/tập mù/G3/G4; tiếp tục rà trước khi nộp |

## Giai đoạn 1 — Tái hiện bài báo (2012–2020)

**Mục tiêu:** có một bản tái hiện **được kiểm chứng và giải thích rõ khác biệt** so với bài báo Švábenský et al. (2020), đủ điều kiện làm mốc so sánh về sau.

### Việc cần làm

1. **Chốt hồ sơ bàn giao từ bạn cùng nhóm:** mã analyzer đã dùng, script lấy mẫu/tải, danh sách 15.963 URL → số bài tải được (ví dụ bản tái hiện cũ ghi 14.383 nếu đúng là số của nhóm), từ điển tái hiện (ví dụ 1.162 từ), log chạy, bảng kết quả 8 KA/55 KU theo năm và hai thể thức, các ca kiểm tra mẫu/độ nhạy.
2. **Đối chiếu với bài báo gốc:** lập bảng *bài gốc công bố* vs *bản tái hiện* cho RQ1/RQ2/RQ3; ghi rõ các khác biệt đã biết: 15.963 bài gốc, bộ 1.623 từ không được phát hành, repo chỉ có URL-only + JSON ví dụ 1 KA/1 KU; cách chọn CTFtime/GitHub; ngưỡng văn bản; cách tính tỷ trọng lượt khớp từ khóa chuẩn hóa vs cách nhóm tính.
3. **Kiểm tra tính tái lập:** xác nhận SHA-256/phiên bản mã, từ điển, đầu vào, bảng kết quả; nếu không thể chạy lại từ đầu, ghi rõ phần nào chỉ là báo cáo sẵn có và **không gọi là chạy lại cùng pipeline**.
4. **Kiểm tra độ nhạy đã báo cáo:** rà lại mẫu kiểm tra, phép thử bỏ từ khóa `payload` (nếu số liệu log còn), lỗi mã hóa/rác web; ghi nhận hạn chế mẫu nhỏ/có chủ đích.
5. **Tài liệu hóa** phương pháp tái hiện, nguồn, giới hạn pháp lý/bản quyền, tách khỏi dataset mới 2021–2026.

### Sản phẩm & nghiệm thu (Gate G1 — cuối tuần 1)

- [ ] Thư mục/tài liệu tái hiện có: mã + phiên bản, log, từ điển, bảng kết quả, mô tả khác biệt so với bài gốc.
- [ ] Bảng so sánh *bài báo vs tái hiện* RQ1–RQ3, mọi con số đều có nguồn (file/log/trang báo).
- [ ] Ghi chú giới hạn: không có toàn văn/bộ từ khóa gốc; không tuyên bố đây là bản sao chính xác 100%.
- [ ] Mọi vấn đề chưa kiểm chứng lại được đánh dấu rõ “chưa xác minh trong workspace”, không ghép với kết quả 2021–2026.

## Giai đoạn 2 — Nâng cấp dataset, bộ quét và cách quét/phân loại

**Mục tiêu:** từ bản tái hiện và dataset 2021–2026 hiện có, xây phiên bản dữ liệu/công cụ/phương pháp **tốt hơn, kiểm toán được và không phá vỡ tính so sánh**.

### 2A. Dataset

1. **Giữ nguyên corpus v1 đã khóa** (7.744 tệp, manifest `corpus_sha256_manifest_v1.csv`) làm nền; nếu thêm nguồn/bài mới hoặc sửa nội dung phải tạo **corpus v2** riêng, không ghi đè.
2. **Rà chất lượng & trùng lặp:** thống kê lý do loại (tóm tắt/liên kết/rác/ngôn ngữ/độ dài), xem 141 tệp trùng SHA-256 (giữ hay chỉ rõ quan hệ bản sao), ghi các ca thiếu toàn văn đã biết.
3. **Bổ sung metadata kiểm toán:** nguồn, năm sự kiện, thể thức, thời điểm tải, trạng thái, hash; phân biệt rõ “có văn bản” với “đủ lời giải”.
4. **Phạm vi nâng cấp (nếu làm):** xem xét bổ sung nguồn ngoài CTFtime/GitHub/folder (blog, PDF…) hoặc cải thiện độ phủ tiếng Việt/ngôn ngữ khác — chỉ làm nếu có thời gian, có kiểm soát chất lượng, ghi rõ **không so trực tiếp** với bản cũ khi thiếu tương đương.
5. **Không push văn bản gốc/dẫn xuất**; lưu ZIP/metadata cục bộ an toàn.

### 2B. Bộ quét

1. **Kiểm kê & phiên bản hóa:** chốt danh sách script, tham số, dependency, cách chạy; thêm ghi chú why/what thay đổi.
2. **Kiểm thử hồi quy:** mở rộng bộ test cho extractor/downloader/parser (URL CTFtime, GitHub raw/blob, HTML lỗi, redirect, link chết, rate-limit, kích thước lớn, mã hóa ký tự).
3. **Cải thiện an toàn & ổn định:** chỉ truy cập host cho phép; không thực thi mã/lệnh trong write-up; không bypass bảo vệ; ghi log lỗi; không ghi đè bản tải về nếu không có kiểm soát hash.
4. **Báo cáo chất lượng sau quét:** bảng `ok`/`no_full_text`/404/ngoài năm; tỷ lệ link stub; thống kê độ dài/ký tự; phân biệt lỗi nguồn với lỗi công cụ.
5. **Tuyệt đối không chạy crawler toàn tập chỉ để kiểm chứng bảng**; tôn trọng quyền sử dụng và giới hạn tần suất.

### 2C. Cách quét & phân loại KA/KU (phương pháp)

1. **G2 100 case tập phát triển (assisted review):** đã hoàn tất — phiếu khóa `g2_assisted_100_locked.csv`, thống kê `text_quality`, đối chiếu v4 in-sample 96/100, đếm FP/FN và viết báo cáo tóm tắt; LLM gợi ý, người rà chốt, gắn `assisted_review_2026-12-20`.
2. **Tách rõ các loại nhãn:** tự động v4, 17 ca nhóm trao đổi là lịch sử v1 (`group_reviewed_not_independent`), nhãn G2 100 case mới (assisted review); OSINT được gộp vào Human Security / Social Engineering từ v4, không phải KU thứ 56.
3. **Đối chiếu v4 trên tập mù mới & phát triển phiên bản kế tiếp:** đã có kết quả v4 khóa trước khi rút mẫu so với nhãn AI tham chiếu (36/100 khớp KU; 75/100 nếu lệch 1 KU). Nếu muốn kết quả chắc hơn, nhờ người rà chốt nhãn; nếu sửa quy tắc phải tạo phiên bản mới trên tập phát triển riêng, không tối ưu trực tiếp trên tập mù mới.
4. **Nếu muốn metric theo từng KU:** lập kế hoạch lấy mẫu chuyên biệt (đủ ca dương tính cho từng KU, thường hàng chục–hàng trăm ca/KU), ghi rõ nguồn lực; nếu không làm, chỉ báo cáo tổng thể thăm dò + đếm lỗi/ví dụ.
5. **Phương pháp phù hợp để nâng cấp:** ưu tiên bộ quy tắc có bằng chứng/trích dẫn; AI chỉ hỗ trợ thảo luận ca mới (ghi `assisted_review`), không tự gán nhãn hàng loạt; nếu thử trained model phải có tập phát triển/kiểm định tách biệt và công khai giới hạn.

### Sản phẩm & nghiệm thu (Gate G2 — cuối tuần 2)

- [x] Báo cáo G2 100 case tập phát triển (assisted review): chất lượng văn bản, kết quả khóa phiếu, FP/FN, ví dụ lỗi, giới hạn.
- [ ] Dataset/phiên bản ghi rõ (v1 giữ nguyên; nếu có v2: manifest/khác biệt/lý do).
- [ ] Bộ test quét/parse chạy được; log nâng cấp bộ quét; không push văn bản nguồn.
- [x] Quy tắc v4 hiện hành + kết quả G2 100 case tập phát triển (assisted review) + kết quả tập mù mới với nhãn AI tham chiếu; kế hoạch cải tiến trên tập phát triển riêng.

## Giai đoạn 3 — So sánh và phân tích kết quả

**Mục tiêu:** trả lời câu hỏi nghiên cứu bằng các bảng/biểu đồ có nguồn, đồng thời **không biến khác biệt phương pháp thành xu hướng giả**.

### 3A. Ba phép so sánh cần tách biệt

| Phép so sánh | Cách làm | Kết luận được phép |
|---|---|---|
| **Tái hiện vs bài báo gốc (2012–2020)** | Đặt cạnh nhau các bảng RQ1–RQ3, tỷ lệ/trọng số đã công bố; ghi rõ khác từ điển, mẫu, cách tính | Đánh giá mức tương đồng/khác biệt của tái hiện; **không** gọi là chạy lại đúng mã gốc nếu thiếu dữ liệu/từ điển |
| **Dataset mới 2021–2026 vs tái hiện/bài báo** | So sánh **mô tả** phân bố KA/KU, độ phủ, thể thức, năm; nêu rõ khác corpus, khác từ điển, khác đơn vị đo (tỷ lệ bài mang nhãn vs tỷ trọng lượt từ khóa) | Mô tả khác biệt quan sát được **kèm giới hạn**; **không** kết luận “tăng/giảm sau 2020” nếu không có cùng pipeline trên dữ liệu tương đương |
| **Nội bộ dataset mới: v4, năm, thể thức, chất lượng** | So sánh độ phủ, lỗi gán thêm/bỏ sót, độ nhạy từ điển, ảnh hưởng chất lượng văn bản; Attack-Defense chỉ mô tả (34 bài) | Đánh giá phương pháp/quy tắc, phạm vi tin cậy và xu hướng **thăm dò** trong corpus nhóm chọn; không suy rộng toàn bộ CTF |

> **Điều kiện để có so sánh trục thời gian chặt hơn:** phải có toàn văn kỳ cũ *và* chạy **cùng một pipeline, cùng từ điển/quy tắc, cùng tiêu chí chọn bài** trên cả hai kỳ (hoặc chạy cả hai pipeline trên cả hai corpus để đánh giá ảnh hưởng phương pháp). Nếu không có, chỉ được trình bày hai khung mô tả riêng cạnh nhau.

### 3B. Nội dung phân tích đầu ra

1. **Phân bố KA/KU:** bảng 8 KA/55 KU theo toàn tập, năm, thể thức; con số nào là “gợi ý v4”, con số nào là “nhãn kiểm định/thăm dò”; nêu mẫu số, tỷ lệ, số ca.
2. **Chất lượng nhãn & lỗi:** kết quả 100 ca kiểm định, danh sách lỗi điển hình (từ đa nghĩa, phủ định, thiếu toàn văn, mã hóa, OSINT, biên KU), tác động tới kết luận; nếu có v4, so sánh v1–v4 cùng điều kiện.
3. **Phân tích phương pháp:** so sánh cách bài báo và nhóm thu thập/lọc/tính (23.517→15.963 vs 14.713→11.836→7.744; 1.623 từ vs 254 từ + quy tắc); nêu rõ điểm không tương đương.
4. **Kỹ năng (G4):** 2–3 phiếu minh họa có đề + lời giải + bằng chứng thao tác, phân biệt *kiến thức* và *kỹ năng*, không suy thành hiệu quả đào tạo.
5. **Thảo luận & giới hạn:** chọn mẫu, thiếu blog/PDF/liên kết ngoài, 2026 chưa trọn kỳ, 34 Attack-Defense, mẫu 100 toàn Jeopardy, 141 tệp trùng, nhãn chưa phủ toàn tập, AI chỉ hỗ trợ; không tuyên bố quá dữ liệu.
6. **Khuyến nghị & bàn giao:** cải tiến bộ quét, mở rộng mẫu, hướng phát triển (nếu muốn metric theo KU cần lấy mẫu chuyên biệt); đóng gói repo, báo cáo, slide.

### Sản phẩm & nghiệm thu (Gate G3 — cuối tuần 3)

- [ ] Các bảng/biểu đồ kết quả có nguồn, mẫu số, ngày chốt; liên kết trong repo không gãy.
- [ ] Báo cáo nêu rõ 3 phép so sánh tách biệt, không có câu “chủ đề tăng/giảm so với 2020” khi chưa đủ điều kiện.
- [x] Slide thuyết trình đồng nhất với báo cáo; file ngoài repo/không push nội dung bản quyền được kiểm tra.
- [ ] Checklist tái chạy: lệnh không cần corpus chạy được; lệnh cần corpus ghi rõ yêu cầu dữ liệu cục bộ.

## 3. Mốc thời gian & phân công đề xuất

| Thời gian | Mốc chính | Đầu ra kiểm tra được | Vai trò gợi ý |
|---|---|---|---|
| **Tuần 1** (17–23/12) | Chốt tái hiện; kiểm kê dataset/bộ quét; tiếp tục rà phiếu 100 | Hồ sơ tái hiện + bảng khác biệt; báo cáo kiểm kê; nhãn 100 phong bì khóa (nếu xong) | Người phụ trách tái hiện bàn giao; người phụ trách dữ liệu kiểm kê; người rà phiếu |
| **Tuần 2** (24–30/12) | Hoàn thiện G2 100 case mới (assisted review); hoàn thiện test/phiên bản bộ quét | Báo cáo G2: quality + FP/FN + ví dụ; bộ test/cập nhật script | Người rà + người điều phối; người phụ trách mã; người phụ trách quy tắc |
| **Tuần 3** (31/12–06/01) | So sánh, phân tích; hoàn thiện báo cáo/slide/repo | Bảng/biểu đồ 3 phép so sánh; báo cáo + slide; checklist tái chạy | Trưởng nhóm tổng hợp; cả nhóm rà số liệu |
| **Dự phòng** (nếu còn thời gian) | Mở rộng mẫu kiểm định (>100 hoặc mẫu chuyên biệt theo KU); v4 + tập giữ riêng; G4 | Báo cáo bổ sung; không thay thế kết quả đã chốt | Phân công theo tiến độ |

**Gợi ý 3 vai trò chính (có thể kiêm nhiệm nếu nhóm ít người):**

- **Điều phối/tổng hợp:** giữ lịch, chốt phiên bản, kiểm tra liên kết/số liệu, viết báo cáo–slide, quản lý việc push (không push văn bản nguồn).
- **Dữ liệu & bộ quét:** bàn giao/đối chiếu tái hiện, quản lý manifest/version, viết test và cập nhật script quét/anchor an toàn, kiểm toán chất lượng.
- **Nhãn & phân tích:** hướng dẫn rà, phiếu 100, chốt nhãn tham chiếu, phân tích lỗi, bảng so sánh/biểu đồ; người thứ ba điều phối bất đồng nếu có.

## 4. Rủi ro & cách xử lý

| Rủi ro | Dấu hiệu | Cách xử lý |
|---|---|---|
| Tái hiện thiếu mã/log/dữ liệu | Không kiểm chứng lại được các số cũ | Chuyển sang ghi chú “tái hiện tham khảo chưa xác minh”; không dùng làm bằng chứng chính; xin artifact từ bạn cùng nhóm |
| Rà 100 ca bị trễ | Phiếu chưa khóa gần hạn | Ưu tiên hoàn tất mẫu chính; nếu buộc giảm, ghi rõ là pilot 50/25 và hạ mức kết luận (sai số ±14/±20 điểm %), không giả vờ ±10 |
| Ca bị thảo luận với AI | Nội dung/ID mới xuất hiện trong chat | Ghi `assisted_review_<ngày>`, loại khỏi mẫu số chính; không trộn lại làm mù |
| Ca từng dùng sửa quy tắc | Trùng mẫu 60/17 ca/25/120 | Loại trước khi chọn; lưu danh sách loại trừ; không tối ưu v4 trên 100 ca kiểm định |
| Nâng cấp corpus làm mất so sánh | Trộn bài mới/sửa bài cũ vào v1 | Tạo corpus v2 riêng có manifest; chạy lại bảng; ghi rõ khác biệt |
| Không đủ ca theo KU | Mỗi KU ít ca | Chỉ báo cáo tổng thể/định tính; muốn metric theo KU phải lấy mẫu chuyên biệt; không hứa hẹn quá mức |
| Công bố bản quyền/AI/sai số | Push văn bản hoặc nói “chính xác 7.744 bài” | Chặn ở bước rà repo/slide; chỉ công bố mã, URL, metadata, bảng tổng hợp; câu chữ có giới hạn |

## 5. Danh mục file cần cập nhật theo mốc

- **Tái hiện:** `NT140.md` §4.1/§9, tài liệu bàn giao tái hiện (bên bạn cùng nhóm), `dataset/README.md`.
- **Dataset/bộ quét:** `dataset_new/README.md`, `dataset_new/audit/du_lieu/` (manifest, quality), `PROJECT_FILES.md`, log kỹ thuật.
- **Nhãn/phân tích:** `dataset_new/audit/kiem_dinh/g2_assisted_100_summary.md`, `g2_assisted_100_locked.csv`, `g2_assisted_100_comparison.csv`, `dataset_new/audit/phan_loai/`, `dataset_new/KA_KU_DEFINITIONS.md`, `KA_KU_REVIEW_GUIDE.md`, `ROADMAP_SAU_KIEM_DINH.md`.
- **Trình bày:** `NT140.md`, `README.md`, slide ngoài repo (`/home/seno/Downloads/bo_sung_cho_slidev5.md`, `slide_progress_notes.md`), báo cáo cuối.

## 6. Checklist “hoàn thành” tối thiểu

- [ ] Có hồ sơ tái hiện bàn giao; bảng bài báo vs tái hiện; ghi rõ phần chưa kiểm chứng.
- [ ] Corpus v1 giữ nguyên + manifest; nếu nâng cấp có corpus v2 riêng và khác biệt được ghi.
- [ ] Bộ quét có kiểm thử và log lỗi; không có văn bản write-up bị push.
- [ ] Phiếu 100 đã khóa + báo cáo chất lượng/FP/FN; kết luận nêu đúng giới hạn n=100/Jeopardy/239 ID loại.
- [ ] Báo cáo/slide tách 3 phép so sánh, không kết luận xu hướng 2012–2020 vs 2021–2026 khi chưa có cùng pipeline.
- [ ] Tài liệu, liên kết, lệnh tái chạy và danh sách việc còn lại (kể cả phần chưa làm kịp) được ghi rõ trước khi nộp.

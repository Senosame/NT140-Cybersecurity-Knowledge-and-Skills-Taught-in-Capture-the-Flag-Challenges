# Bản đồ tệp và thư mục dự án NT140

**Cập nhật: 21/12/2026.** Tài liệu này dành cho người kiểm tra repository sau khi clone. Phân biệt rõ **dữ liệu tham khảo của bài báo**, **dữ liệu nhóm thu thập**, **mã xử lý** và **kết quả thăm dò chưa kiểm định**. Các số liệu 2021–2026 hiện chỉ nói về **7.744 bài ứng viên sơ bộ**, không phải 7.744 lời giải đã được xác nhận thủ công.

## 1. Tại gốc repository

| Tệp/thư mục | Công dụng |
|---|---|
| `README.md` | Trang giới thiệu dự án: mục tiêu, trạng thái, số liệu chính, cấu trúc repo và cách chạy nhanh. |
| [`BAO_CAO_DU_AN.md`](BAO_CAO_DU_AN.md) | Báo cáo dự án tổng hợp để chuẩn bị slide: bối cảnh, 3 giai đoạn, kết quả v4, G2 tập phát triển 100 case (in-sample), G3 audit v4 trên 34 bài Attack–Defense, G4, giới hạn và kết luận. |
| [`dataset_new/FLOW_DO_AN.md`](dataset_new/FLOW_DO_AN.md) | Sơ đồ và luồng công việc thực tế của đồ án từ tái hiện đến phân tích kết quả. |
| [`NT140.md`](NT140.md) | Báo cáo chi tiết phương pháp và kết quả: v4, G1 thăm dò, G2 tập phát triển (in-sample), G3 audit v4 trên 34 bài Attack–Defense, G4, hạn chế và kế hoạch tiếp theo. Các số liệu không phải kết luận xu hướng đã kiểm định. |
| `.gitignore` | Ngăn đưa `dataset_new/downloaded/` và `dataset_new/analysis_ready/` (có nội dung write-up bên thứ ba) vào Git. **Không dùng `git add -f` cho hai thư mục này.** |
| `dataset/` | Mã, ví dụ từ điển và chỉ mục URL do tác giả bài báo phát hành. |
| `dataset_new/` | Bộ công cụ và kết quả tập write-up 2021–2026 do nhóm xây dựng. |
| `PROJECT_FILES.md` | Tài liệu bạn đang đọc: chỉ đường tới từng tệp quan trọng và giới hạn kiểm chứng. |

Các tệp `ProjectNT140_draft.md`, `slide_progress_notes.md`, `project_file_audit.md`, bài báo `2101.01421.pdf` hiện nằm ở **thư mục cha bên ngoài repo**; chúng **không được đưa lên GitHub qua commit của repo này**.

## 2. Tài liệu/bản phát hành của bài báo: `dataset/`

| Đường dẫn | Công dụng và điều không được suy diễn |
|---|---|
| `README.md` | Mô tả gói tài liệu tác giả công bố và giới hạn bản quyền. |
| `LICENSE` | Giấy phép MIT của mã trong phần bài báo. |
| `requirements.txt` | Thư viện cho analyzer cũ; không nhất thiết tương thích môi trường crawler mới. |
| `src/writeup_analyzer.py` | Mã phân tích KA/KU gốc; cần toàn văn và từ điển đủ 8 KA/55 KU. Không dùng kết quả thử mới để gọi là chạy lại đúng phương pháp gốc. |
| `src/writeup_downloader.py` | **Mã giả/placeholder**, không phải crawler gốc đầy đủ. |
| `data/schema.json` | Schema hình dạng JSON của từ điển KA/KU. |
| `data/keywords.json` | Chỉ là **ví dụ 1 KA/1 KU**; bộ 1.623 từ khóa gốc **không được tác giả phát hành**. |
| `data_urls_only/writeups/<năm>/<thể thức>/<ID>.txt` | **15.963 tệp chỉ chứa URL** của tập bài báo; **không phải toàn văn**. Repo không có `dataset/data/writeups/` để chạy lại phép đo của bài báo. |
| `figures/ctf-counts.pdf`, `figures/ctf-counts.tex` | Biểu đồ số giải CTF và nguồn LaTeX. |
| `figures/graphical-abstract.pdf`, `figures/graphical-abstract.tex` | Tóm tắt đồ họa và nguồn LaTeX. |
| `figures/missing-knowledge-units.txt` | Danh sách KU tác giả báo là không khớp trong nghiên cứu gốc, không phải kết quả của nhóm. |

## 3. Tập dữ liệu mới: `dataset_new/`

| Đường dẫn | Công dụng và trạng thái Git |
|---|---|
| `README.md` | Hướng dẫn công cụ tải, cấu trúc dữ liệu, các phép thử v0/v4 và giới hạn. |
| `comparability_audit.md` | Vì sao không được coi kết quả giai đoạn mới và số bài báo là cùng một pipeline. |
| `KE_HOACH_DU_AN.md` | Kế hoạch dự án 3 giai đoạn: tái hiện bài báo → nâng cấp dataset/bộ quét/phương pháp → so sánh, phân tích; mốc, vai trò, rủi ro và checklist hoàn thành. |
| `HUONG_DAN_DEMO.md` | Kịch bản demo 6 phút: mở đầu, phễu dữ liệu, phương pháp v4, G1, G2 tập phát triển, G3 audit v4 trên 34 bài Attack–Defense, G4, lệnh tái chạy, câu hỏi phản biện và giới hạn an toàn. |
| `KA_KU_DEFINITIONS.md` | Định nghĩa tham khảo tiếng Việt cho 8 KA/55 KU theo CSEC2017, có ghi nguồn và phân biệt phần dịch mô tả KU với phần tổng hợp từ topic. |
| `ROADMAP_SAU_KIEM_DINH.md` | Định hướng lịch sử sau kiểm định v1 (cập nhật chú thích v4 là phiên bản hiện hành): quy trình khóa phiếu, đồng thuận, metric, kiểm định chính thức v4, G1–G4, phân công và rủi ro. |
| `KA_KU_REVIEW_GUIDE.md` | Hướng dẫn nhận diện và ranh giới gán nhãn KU theo quy ước CTF của nhóm. |
| `writeups/<ID>/<ID>.txt` | **14.713 tệp URL-only**, đã được Git theo dõi; ID write-up không phải năm diễn ra CTF. Không nhầm với toàn văn. |
| `downloaded/metadata/<ID>.json` | Metadata/trạng thái tải từng ID (năm sự kiện, thể thức, nguồn, hash); **chỉ nằm cục bộ, không được Git theo dõi**. |
| `downloaded/events/` | Cache thông tin sự kiện; **cục bộ**. |
| `downloaded/writeups/<năm>/<thể thức>/<ID>.txt` | **11.836 tệp văn bản gốc đã tải**; một số chỉ là tóm tắt/liên kết và nhiều tệp chứa đoạn rác. **Cục bộ, không push.** |
| `downloaded/quarantine_2026-12-09/`, `downloaded/*.log` | Tệp tách riêng và log đợt thu thập; **cục bộ**, không phải nguồn thống kê chủ đề chính thức. |
| `analysis_ready/writeups/<năm>/<thể thức>/<ID>.txt` | **7.744 bản dẫn xuất sạch** từ tập ID ưu tiên, bản tải về vẫn nguyên vẹn; **cục bộ, không push**. Vẫn có thể còn bài thiếu toàn văn chưa phát hiện. |
| `__pycache__/` | Cache Python, không phải dữ liệu nghiên cứu và không cần đưa lên Git. |

**Lưu ý cho người kiểm chứng:** Vì bản quyền/nguồn nội dung bên thứ ba, repository chỉ cung cấp **mã, URL, metadata tổng hợp, bảng kết quả và dấu vết phương pháp**. Sau khi clone sẽ **không có corpus văn bản tải về**; không thể tự chạy lại toàn bộ pipeline phân loại chỉ từ các tệp GitHub. Nếu cần kiểm tra từng lời giải, sử dụng URL gốc hợp pháp và cân nhắc nội dung CTFtime có thể thay đổi; không thực hiện lệnh nằm trong write-up không tin cậy.

## 4. Mã Python trong `dataset_new/` — dùng theo thứ tự

| Tệp | Công dụng |
|---|---|
| `ctf_per_folder.py` | Liệt kê URL write-up CTFtime tới ngưỡng ID; **không tải toàn văn**. Ngưỡng ID 25000 **không** tương đương năm 2021. |
| `download_full_text.py` | Tải từng trang, suy năm/thể thức từ sự kiện, lấy văn bản CTFtime hoặc tệp GitHub trực tiếp, lưu metadata và văn bản tách riêng; không bảo đảm mọi `ok` là lời giải đầy đủ. |
| `test_download_full_text.py` | Ba kiểm thử đơn vị cho việc suy năm sự kiện, file GitHub trực tiếp và từ chối một số URL không hỗ trợ; không phải kiểm thử chất lượng tất cả 14.713 URL. |
| `audit_corpus.py` | Kiểm toán offline; phát hiện/loại đoạn `ctftimecanary` **trong bộ nhớ** và chia nhóm ưu tiên/đợi duyệt/loại tạm, không sửa tệp gốc. |
| `analyze_priority_corpus.py` | Tạo danh sách ID ưu tiên sau sàng lọc và thống kê năm/thể thức, sự kiện/thử thách; không chứng nhận toàn văn. |
| `prepare_priority_texts.py` | Kiểm tra hash, tạo corpus dẫn xuất sạch ở `analysis_ready/` từ ID ưu tiên, không ghi đè bản gốc. |
| `prepare_analyzer.py` | Kiểm tra 8 KA/55 KU và thư mục đầu vào cho analyzer cũ; **không kiểm chứng ngữ nghĩa từ khóa**. `--install` chỉ dùng sau khi chốt phiên bản. |
| `build_pilot_keywords.py` | Nguồn tạo `keywords_team_pilot_v0.json` (254 từ/cụm từ thử nghiệm của nhóm); không tạo bộ từ khóa của bài báo. |
| `analyze_pilot_topics.py` | Phép dò v0 trên corpus sạch; ghi tổng hợp KA/KU theo năm/thể thức vào `pilot_ka.csv` và `pilot_ku.csv`. |
| `make_review_sample.py` | Chọn cố định 60 bài theo năm và trạng thái có/không khớp v0; tạo phiếu và bảng dự đoán riêng. |
| `build_corpus_manifest.py` | Tính SHA-256 từng tệp trong 7.744 bản dẫn xuất cục bộ và ghi `audit/du_lieu/corpus_sha256_manifest_v1.csv`. |
| `compare_reviewed_cases.py` | So 17 nhãn nhóm trao đổi với v0; **không** báo độ chính xác trên tập ngẫu nhiên/độc lập. |
| `classify_all_v4.py` | Phân loại thử **từng ID trong 7.744 bài** (và hỗ trợ `--mode old` cho tập 14.383), bổ sung quy tắc ngữ cảnh, matching biến thể, OSINT→Human Security/Social Engineering; giữ nguyên kết quả v0. |
| `classify_all_v5.py`, `test_classify_all_v5.py`, `compare_v5.py` | Luật sau audit, kiểm tra hồi quy và đối chiếu theo ID trong `audit/phan_loai/v5_comparison.md`. |
| `summarize_classifications.py` | Tính % theo KA/KU cho v4, ghi rõ mẫu số và phép chia đều nhãn (khác cách đếm từ khóa của bài báo). |
| `keywords_team_pilot_v0.json` | Từ điển 8 KA/55 KU, **254 từ/cụm từ bản v0**, chưa kiểm định; v4 dựa vào JSON này **cộng quy tắc trong mã**, không có tệp JSON gốc của bài báo. |

## 5. Kết quả/phiếu trong `dataset_new/audit/` (theo [bản đồ thư mục](dataset_new/audit/README.md))

| Tệp | Công dụng |
|---|---|
| `du_lieu/quality_report.md` | Số lượng và chất lượng tập tải: 14.713 URL → 11.836 tệp có văn bản → 7.744 ID ưu tiên sơ bộ; giới hạn của bộ lọc. |
| `du_lieu/manifest.csv` | Bảng **14.713 ID** với trạng thái tải/nhóm kiểm toán/năm/thể thức và nguồn; không chứa nguyên văn bài. |
| `du_lieu/manual_sample.csv` | 41 bài lấy mẫu trong bước kiểm toán chất lượng ban đầu; khác mẫu 60 bài gán KU. |
| `du_lieu/priority_ids.csv` | Danh sách **7.744 ID** dùng tạo corpus sạch và chạy các phép thử. |
| `du_lieu/corpus_sha256_manifest_v1.csv` | SHA-256, số byte và đường dẫn của **7.744 tệp dẫn xuất** khóa phiên bản đầu vào v1 (không chứa văn bản). |
| `phuong_phap/pilot_method.md` | Nguồn từ điển, công thức v0, quy tắc nhóm đã trao đổi, giới hạn/không so trực tiếp với bài báo. |
| `phan_loai/pilot_ka.csv`, `phan_loai/pilot_ku.csv` | Bảng **v0 chỉ dò từ khóa**; 2.906/7.744 bài khớp ít nhất một từ, không phải tỷ lệ phân loại đúng. |
| `phuong_phap/keywords_reference.md` | Bảng đọc được của 8 KA/55 KU và từ v0. |
| `kiem_dinh/review_sample.md` | Danh sách 60 ID và URL gốc; các liên kết **tệp sạch cục bộ sẽ không mở sau khi clone** vì `analysis_ready/` không được push. |
| `kiem_dinh/review_sample.csv` | Phiếu 60 bài dành cho hai người gán nhãn độc lập; **các cột reviewer hiện còn trống**, đừng coi là nhãn đã kiểm định. |
| `kiem_dinh/review_predictions.csv` | Nhãn máy v0 cho mẫu 60; chỉ xem **sau khi** người duyệt độc lập để tránh ảnh hưởng đánh giá. |
| `kiem_dinh/preliminary_manual_review.md` | Rà sơ bộ 60 bài của trợ lý và những nhãn nhóm đã chọn trong hội thoại; không phải tập nhãn chuẩn 60 bài. |
| `kiem_dinh/group_reviewed_cases.csv` | **17 ca** nhóm trao đổi của lịch sử v1 (nhãn đa KU, OSINT riêng, có căn cứ ngắn; `group_reviewed_not_independent`); **không áp dụng trong v4**. |
| `kiem_dinh/group_reviewed_vs_pilot_v0.csv` | So nhãn 17 ca đã trao đổi với dự đoán v0; **không suy ra precision/recall toàn corpus**. |
| `kiem_dinh/g2_assisted_100_summary.md` | Tóm tắt G2 100 case tập phát triển (assisted review): thiết kế mẫu, kết quả đối chiếu v4 in-sample 96/100, bảng lỗi và giới hạn; không phải kiểm định chính thức. |
| `g3/g3_full_review_34.csv`, `g3_full_review_summary.md`, `g3_overview.md`, `g3_qualitative_notes.csv` | **G3 — Audit v4 trên 34 bài Attack–Defense:** Trên cùng 34 bài, v4 và AI khớp toàn bộ tập KU ở **7/34** bài (4 bài cùng trống), tập KA ở **11/34** bài. Nhãn AI chưa qua người rà chốt; chỉ dùng để chẩn đoán sai khác, không đo độ chính xác chính thức. Đối chiếu với `g3_attack_defense_table.csv`, phân tích từng KU và đối chiếu v5 sau audit. |
| `g4/g4_skill_sheets.md` | 3 phiếu kỹ năng thực hành minh họa (`37971`, `38238`, `40450`): kiến thức nền, thao tác quan sát được, bằng chứng, tiêu chí và giới hạn. |
| `kiem_dinh/g2_assisted_100_locked.csv` | Phiếu nhãn đã khóa của 100 case mới: gợi ý LLM, nhãn người rà chốt, dấu `assisted_review_2026-12-20`, SHA-256. |
| `kiem_dinh/g2_assisted_100_comparison.csv` | Bảng từng case của 100 case mới: nhãn người rà chốt, nhãn v4, exact/FP/FN, TP/FP, OSINT signal. |
| `kiem_dinh/g2_assisted_100_lock.txt` | Thông tin khóa tập G2 100 case mới: thời điểm, chế độ assisted review, số dòng, SHA-256. |
| `phan_loai/classified_all_v4.csv`, `phan_loai/classified_all_v4.md` | **7.744 dòng** phân loại thăm dò v4 kèm trạng thái/chú giải và tóm tắt. Một dòng có thể để trống KU. |
| `phan_loai/v4_percentages.csv` | Tỷ lệ cho **8 KA/55 KU** theo toàn tập và từng năm; có cả % bài có nhãn và tỷ trọng chia đều nhãn trong bài có KU. **Không phải cùng phép đo % của bài báo.** |

## 6. Chạy được gì sau khi clone?

Từ **gốc repo**, có thể kiểm tra *bảng kết quả đã công bố trong repo* mà **không cần corpus cục bộ**:

```sh
python -B dataset_new/compare_reviewed_cases.py
python -B dataset_new/summarize_classifications.py v4
python -B dataset_new/test_download_full_text.py
```

Kiểm thử downloader yêu cầu `beautifulsoup4`. Các script có `classify_all`/`audit_corpus`/`prepare_priority_texts` **cần dữ liệu văn bản cục bộ** và sẽ không chạy end-to-end ngay sau khi clone. **Không chạy crawler toàn tập tự động chỉ để kiểm chứng bảng**: trang bên ngoài có thể thay đổi, cần tôn trọng quyền sử dụng và giới hạn tải.

## 7. Diễn giải số liệu đúng cách

- V0: **2.906/7.744** bài khớp ít nhất một từ; v4: **5.248/7.744** bài có ít nhất một KU gợi ý. **Độ phủ tăng không chứng minh độ chính xác tăng.** Các phiên bản cũ đã được lưu trữ ngoài repo, không dùng trong kết luận.
- KA/KU có thể **đa nhãn**. `prevalence_all_pct` dùng mẫu số **7.744 bài**, nên cộng các KA có thể vượt 100%. `mean_equal_label_share_among_KU_articles_pct` chia đều điểm giữa KU của từng bài **chỉ trong bài đã gán KU**; **không phải** tỷ trọng tần suất từ khóa trong bài như tác giả.
- OSINT được gộp vào **Human Security / Social Engineering** từ v4, **không phải** KU thứ 56; vẫn lưu `osint_signal` để truy vết. Một số mapping (ví dụ Base64→Cryptography, web content discovery→Implementation) là **quy ước mở rộng của nhóm**, phải ghi rõ khi báo cáo.
- 17 trường hợp nhóm trao đổi thuộc lịch sử v1, không áp dụng vào v4; v4 là **tự động hoàn toàn**. G2 100 case là tập phát triển (in-sample). **Không công bố precision/recall hoặc xu hướng so với bài báo như đã được kiểm chứng.**

**Nguồn chi tiết:** `dataset_new/audit/du_lieu/quality_report.md`, `dataset_new/audit/phuong_phap/pilot_method.md`, `dataset_new/audit/phan_loai/v4_percentages.csv`, `dataset_new/audit/kiem_dinh/g2_assisted_100_summary.md` và `dataset_new/comparability_audit.md`.

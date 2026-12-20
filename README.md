# NT140 — Phân tích kiến thức và kỹ năng an ninh mạng trong write-up CTF

Đồ án học phần **NT140.R12.ANTT**, Nhóm 9. Mục tiêu là kiểm tra **write-up Capture the Flag (CTF) giai đoạn 2021–2026** thể hiện những **Knowledge Area (KA)** và **Knowledge Unit (KU)** nào của khung [CSEC2017](https://cybered.hosting.acm.org/wp-content/uploads/2018/02/newcover_csec2017.pdf), và **phép ánh xạ từ văn bản có đáng tin hay không**.

Bài báo nền tảng: Švábenský, Čeleda, Vykopal và Brišáková, *Cybersecurity Knowledge and Skills Taught in Capture the Flag Challenges* (2020), DOI [10.1016/j.cose.2020.102154](https://doi.org/10.1016/j.cose.2020.102154).

> **Đọc nhanh:** báo cáo dự án để làm slide ở [`BAO_CAO_DU_AN.md`](BAO_CAO_DU_AN.md); luồng đồ án ở [`dataset_new/FLOW_DO_AN.md`](dataset_new/FLOW_DO_AN.md); kế hoạch dự án 3 giai đoạn ở [`dataset_new/KE_HOACH_DU_AN.md`](dataset_new/KE_HOACH_DU_AN.md); hướng dẫn demo 6 phút ở [`dataset_new/HUONG_DAN_DEMO.md`](dataset_new/HUONG_DAN_DEMO.md); báo cáo chi tiết ở [`NT140.md`](NT140.md); bản đồ từng tệp ở [`PROJECT_FILES.md`](PROJECT_FILES.md); hướng dẫn công cụ ở [`dataset_new/README.md`](dataset_new/README.md); sơ đồ kết quả kiểm toán ở [`dataset_new/audit/README.md`](dataset_new/audit/README.md).

## Trạng thái hiện tại

**Đây là kết quả thăm dò, chưa phải kết luận nghiên cứu đã kiểm định.** Nhóm đã có tập đầu vào, từ điển thử nghiệm và bảng phân loại **v3**; **chưa có** bộ nhãn tham chiếu vàng cho từng KU nên **chưa công bố precision/recall/F1 chính thức** (đã có **assisted review 100 case mới**), **chưa kết luận chủ đề tăng/giảm so với giai đoạn 2012–2020**.

- **G1 — Chủ đề trong tập mới:** đã có bảng/biểu đồ thăm dò theo năm, chưa kiểm định nhãn và chưa so sánh hai giai đoạn.
- **G2 — Độ đúng nhãn KA/KU:** **100 case mới — assisted review** (LLM gợi ý nhãn, người rà đã kiểm tra/chốt, seed `14020261221`, khóa `g2_assisted_100_locked.csv`): khớp đúng tập KU **27/100 (27,0%)**; 83 `full_enough`: **21/83 (25,3%)**, TP/FP/FN 54/32/75, micro P/R/F1 **0,628/0,419/0,502**; KA 38/100; OSINT đồng thuận 93/100; chi tiết `g2_assisted_100_summary.md`. Đây là **assisted review/thăm dò có hỗ trợ AI**, không phải kiểm định chính thức; không gọi các chỉ số trên là precision/recall/F1 chính thức.
- **G3 — Jeopardy vs Attack-Defense:** chỉ có **34 Attack-Defense** trong 7.744 ứng viên, nên chỉ mô tả, không khẳng định khác biệt thống kê.
- **G4 — Quan sát kỹ năng:** mới có quy ước phân biệt chủ đề với thao tác; chưa hoàn tất phiếu minh họa/rubric.

## Số liệu chính

| Chỉ tiêu | Số lượng |
|---|---:|
| URL write-up đã xử lý | **14.713** |
| Tệp có văn bản tải về (`ok`) | **11.836** |
| Tệp dẫn xuất sạch, chốt làm đầu vào corpus v1 | **7.744** (7.710 Jeopardy / 34 Attack-Defense, 624 sự kiện) |
| Bài có ≥1 KU gợi ý — v3 thăm dò | **4.594 / 7.744** (59,32%) |
| Bài khớp ≥1 từ — v0 dò từ | **2.906 / 7.744** (37,53%) |

**Theo năm sự kiện của 7.744 tệp ưu tiên:** 2021: 3.450 · 2022: 1.450 · 2023: 1.413 · 2024: 794 · 2025: 419 · 2026: 218 (2026 chưa trọn kỳ).

Ba điểm cần đọc đúng:

1. `ok` **không** chứng minh bài có lời giải đầy đủ; 7.744 là **ứng viên ưu tiên**, chưa được người xác nhận toàn văn từng bài.
2. Tỷ lệ **59,32% là độ phủ gợi ý**, không phải độ đúng; tăng so với v0 không chứng minh chính xác hơn.
3. Tỷ lệ của nhóm (**số bài mang nhãn / tổng bài**) **không cùng phép đo** với bài báo (**tỷ trọng lượt khớp từ khóa chuẩn hóa**), nên **không trừ hai bên để nói tăng/giảm**.

## Phương pháp tóm tắt

- **Thu thập:** liệt kê URL write-up theo trang CTFtime, tải văn bản bằng BeautifulSoup, lấy năm/thể thức từ metadata sự kiện (ID không phải năm), lưu metadata + hash và **giữ nguyên bản tải về gốc**.
- **Kiểm toán:** phát hiện và loại đoạn rác `ctftimecanary` **trong bản dẫn xuất**; chia nhóm theo độ dài, ưu tiên bản ≥200 ký tự sau khi làm sạch.
- **Phân loại:** từ điển **254 từ/cụm từ** do nhóm xây dựng theo **8 KA/55 KU** cộng quy tắc ngữ cảnh trong Python; cho phép **đa KU**. `OSINT` được gộp vào **Human Security / Social Engineering** từ v3, không phải KU thứ 56.
- **Vai trò AI:** chỉ hỗ trợ thảo luận một số ca; **17 ID nhóm đã trao đổi** của v1 được đánh dấu `group_reviewed_not_independent` (không áp dụng trong v3; v3 tự động hoàn toàn), **không phải nhãn kiểm định chính thức**. Không dùng AI gán nhãn hàng loạt 7.744 bài. Trong G2 100 case mới, LLM gợi ý nhãn theo rubric còn người rà kiểm tra và chốt nhãn cuối; mọi case gắn `assisted_review_2026-12-20`.

Chi tiết và ranh giới so sánh: [`dataset_new/audit/phuong_phap/`](dataset_new/audit/phuong_phap/), [`dataset_new/comparability_audit.md`](dataset_new/comparability_audit.md).

## Cấu trúc repository

```text
.
├── README.md                  # Trang giới thiệu này
├── NT140.md                   # Báo cáo tiến độ tổng hợp
├── PROJECT_FILES.md           # Bản đồ tệp và giới hạn kiểm chứng
├── dataset/                   # Tài liệu bài báo: mã analyzer, URL-only, hình
└── dataset_new/               # Tập 2021–2026 do nhóm xây dựng
    ├── README.md              # Hướng dẫn tải và phân loại
    ├── *.py                   # Mã thu thập, kiểm toán, phân loại, tổng hợp
    ├── writeups/              # 14.713 tệp chỉ chứa URL (được Git theo dõi)
    └── audit/
        ├── du_lieu/           # manifest, chất lượng, 7.744 ID ưu tiên
        ├── phuong_phap/       # từ điển, quy ước nhãn, đối chiếu bài báo
        ├── phan_loai/         # bảng v0 và v3 thăm dò
        ├── kiem_dinh/         # G2 100 case mới (assisted review), mẫu 60 & 17 ca nhóm
        └── g1/                # bảng/biểu đồ G1 thăm dò theo năm
```

**Không có trong repo:** toàn văn write-up của bên thứ ba. Các thư mục `dataset_new/downloaded/` và `dataset_new/analysis_ready/` bị `.gitignore` chặn vì chứa nội dung tải về; **không dùng `git add -f`** cho chúng.

## Chạy nhanh sau khi clone

Từ gốc repo, có thể kiểm tra các **bảng kết quả đã công bố** mà không cần corpus cục bộ:

```sh
python -B dataset_new/compare_reviewed_cases.py
python -B dataset_new/summarize_classifications.py v3
python -B dataset_new/build_g1_exploratory.py
python -B dataset_new/test_download_full_text.py
```

Kiểm tra bản corpus dẫn xuất cục bộ có khớp phiên bản v1 không: so SHA-256 tệp với `dataset_new/audit/du_lieu/corpus_sha256_manifest_v1.csv` (tạo lại bằng `python -B dataset_new/build_corpus_manifest.py` khi có đủ 7.744 tệp cục bộ).

Muốn tải lại dữ liệu cần `beautifulsoup4` và phải tự chịu trách nhiệm về quyền sử dụng:

```sh
python -m pip install beautifulsoup4
python dataset_new/download_full_text.py --limit 3   # thử mẫu trước
```

Các script `classify_all_*`, `audit_corpus.py`, `prepare_priority_texts.py` **cần văn bản cục bộ** nên không chạy end-to-end ngay sau khi clone. Không chạy crawler toàn tập chỉ để kiểm chứng bảng: nội dung CTFtime có thể thay đổi và cần tôn trọng giới hạn tải.

## Giới hạn, bản quyền và an toàn

- **Thiên lệch chọn bài:** chỉ theo danh sách CTFtime và liên kết GitHub trực tiếp; blog/PDF/link ngoài có thể không vào tập.
- **Văn bản không đồng nhất:** nhiều bài chỉ có đề, script, tóm tắt hoặc liên kết; chưa xác nhận thủ công toàn bộ 7.744 bài.
- **Nhãn chưa kiểm định:** từ đa nghĩa, câu phủ định và tên công cụ có thể gây gán nhầm/bỏ sót; KU trống **không** có nghĩa bài không chứa kiến thức an ninh mạng.
- **Bộ G2 100 case mới:** là assisted review (LLM gợi ý nhãn, người rà chốt), n=100 chỉ cho ước lượng thăm dò (sai số worst-case 95% khoảng ±10 điểm % cho một tỷ lệ chung); **không đủ mẫu cho precision/recall/F1 tin cậy theo từng KU**; không kết luận theo năm (2025–2026 chỉ 5/3 case); nhãn cuối có thể chịu ảnh hưởng của gợi ý LLM; kết quả chỉ mang tính thăm dò.
- **Không tái lập đầy đủ bài báo:** repo chỉ có 15.963 URL của tập cũ và từ điển ví dụ 1 KA/1 KU; bộ **1.623 từ khóa gốc không được phát hành**.
- **Bản quyền:** chỉ chia sẻ mã, URL, metadata và bảng tổng hợp; không công bố lại toàn văn write-up khi chưa rõ quyền.
- **An toàn:** nội dung write-up là dữ liệu không tin cậy; **không thực thi** lệnh hoặc mã nằm trong bài.

## Bước tiếp theo

1. ~~Khóa phiên bản đầu vào~~ — **đã có** `corpus_sha256_manifest_v1.csv`.
2. ~~Thay 9 ID đã lộ nhãn trong mẫu 120~~ — **đã thay** bằng 9 ID cùng tầng, giữ 111 ID (phiếu v2; lưu lịch sử).
3. ~~Rà 120/25 case~~ — **G2 dùng mẫu 100 case mới** (seed `14020261221`, 7.370 ID đủ điều kiện, phân bổ 45/19/18/10/5/3, cả 100 Jeopardy); đọc định nghĩa `dataset_new/KA_KU_DEFINITIONS.md` và `KA_KU_REVIEW_GUIDE.md`.
4. **Tính đến 20/12/2026:** đã khóa **assisted review 100 case mới** (`g2_assisted_100_locked.csv`, `g2_assisted_100_summary.md`): 27/100 khớp tập KU (27,0%), 21/83 `full_enough` (25,3%). Mọi diễn giải G1/G3/G4 vẫn phải ghi rõ giới hạn mẫu và chưa kết luận xu hướng 2012–2020 vs 2021–2026.

Nếu thay tập 7.744 tệp sau ngày chốt, phải tạo **phiên bản corpus mới** và chạy lại các thống kê liên quan, không sửa âm thầm kết quả v3.

Định hướng chi tiết sau bước kiểm định (quy trình khóa phiếu, đo đồng thuận, metric, kiểm định chính thức v3, G1/G3/G4, phân công và rủi ro): [`dataset_new/ROADMAP_SAU_KIEM_DINH.md`](dataset_new/ROADMAP_SAU_KIEM_DINH.md).

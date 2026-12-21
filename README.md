# NT140 — Phân tích kiến thức và kỹ năng an ninh mạng trong write-up CTF

Đồ án học phần **NT140.R12.ANTT**, Nhóm 9. Mục tiêu là kiểm tra **write-up Capture the Flag (CTF) giai đoạn 2021–2026** thể hiện những **Knowledge Area (KA)** và **Knowledge Unit (KU)** nào của khung [CSEC2017](https://cybered.hosting.acm.org/wp-content/uploads/2018/02/newcover_csec2017.pdf), và **phép ánh xạ từ văn bản có đáng tin hay không**.

Bài báo nền tảng: Švábenský, Čeleda, Vykopal và Brišáková, *Cybersecurity Knowledge and Skills Taught in Capture the Flag Challenges* (2020), DOI [10.1016/j.cose.2020.102154](https://doi.org/10.1016/j.cose.2020.102154).

> **Đọc nhanh:** báo cáo dự án để làm slide ở [`BAO_CAO_DU_AN.md`](BAO_CAO_DU_AN.md); luồng đồ án ở [`dataset_new/FLOW_DO_AN.md`](dataset_new/FLOW_DO_AN.md); kế hoạch 3 giai đoạn ở [`dataset_new/KE_HOACH_DU_AN.md`](dataset_new/KE_HOACH_DU_AN.md); hướng dẫn demo 6 phút ở [`dataset_new/HUONG_DAN_DEMO.md`](dataset_new/HUONG_DAN_DEMO.md); báo cáo chi tiết ở [`NT140.md`](NT140.md); bản đồ từng tệp ở [`PROJECT_FILES.md`](PROJECT_FILES.md); hướng dẫn công cụ ở [`dataset_new/README.md`](dataset_new/README.md); sơ đồ kiểm toán ở [`dataset_new/audit/README.md`](dataset_new/audit/README.md).

## Trạng thái hiện tại (21/12/2026)

**Đây là kết quả thăm dò, chưa phải kết luận đã kiểm định chính thức.** Bộ phân loại hiện hành là **v4** (`team_rules_v4_2026-12-21`; các phiên bản cũ đã lưu trữ ngoài repo). V4 gợi ý ≥1 KU cho **5.248/7.744 bài (67,77% độ phủ)**; đây **không phải độ đúng**.

- **G1 — Chủ đề trong tập mới:** có bảng/biểu đồ v4 thăm dò theo năm (`dataset_new/audit/g1/`); chưa kết luận tăng/giảm so với 2012–2020.
- **G2 — Độ đúng nhãn KA/KU:**
  - Tập phát triển G2 100 case (assisted review): v4 khớp đúng tập KU **96/100 (96,0%)** in-sample; 83 `full_enough`: **80/83 (96,4%)** — chỉ là kết quả trên tập đã dùng để điều chỉnh quy tắc, không phải kết quả chính thức.
  - Tập mù mới 100 case (khóa v4 trước khi rút mẫu; seed `14120261221`; 100/100 Jeopardy): đối chiếu **nhãn AI tham chiếu** (AI rà 10 batch, chưa qua người rà chốt) cho **36/100 (36,0%)** khớp đúng tập KU, **44/100 (44,0%)** khớp đúng tập KA; nếu chấp nhận lệch 1 KU là **75/100 (75,0%)**. TP/FP/FN 55/29/71; micro P/R/F1 0,655/0,437/0,524; OSINT đồng thuận 94/100. Chi tiết: `dataset_new/audit/kiem_dinh/v4_blind_100/v4_blind_100_ai_vs_v4_summary.md`.
- **G3 — Jeopardy vs Attack–Defense:** tập 7.744 có 34 Attack–Defense (14 sự kiện); thống kê tự động v4 25/34 có ≥1 KU; đã điền 7 ghi chú định tính minh họa (`dataset_new/audit/g3/`). Chỉ mô tả, không đại diện, không khẳng định khác biệt thống kê.
- **G4 — Quan sát kỹ năng:** đã có 3 phiếu kỹ năng minh họa (`37971`, `38238`, `40450`) tại `dataset_new/audit/g4/g4_skill_sheets.md`; không đo hiệu quả học tập.

## Số liệu chính (v4, thăm dò)

| Chỉ tiêu | Số lượng |
|---|---:|
| URL write-up đã xử lý | **14.713** |
| Tệp có văn bản tải về (`ok`) | **11.836** |
| Tệp dẫn xuất sạch, chốt làm đầu vào corpus v1 | **7.744** (7.710 Jeopardy / 34 Attack–Defense, 624 sự kiện) |
| Bài có ≥1 KU gợi ý — v4 | **5.248 / 7.744 (67,77%)** |
| Bài không có KU — v4 | **2.496** |
| Tín hiệu OSINT — v4 | **417** (đã gộp vào Human Security / Social Engineering) |
| Tái hiện 2012–2020 (log ngoài, từ điển 1.162 từ) | **14.383 bài; 8.455 (58,78%) có ≥1 KU v4 theo chạy mô tả**) |

**Theo năm sự kiện của 7.744 tệp ưu tiên:** 2021: 3.450 · 2022: 1.450 · 2023: 1.413 · 2024: 794 · 2025: 419 · 2026: 218 (2026 chưa trọn kỳ).

Ba điểm cần đọc đúng:

1. `ok` **không** chứng minh bài có lời giải đầy đủ; 7.744 là **ứng viên ưu tiên**, chưa được người xác nhận toàn văn từng bài.
2. Tỷ lệ **67,77% là độ phủ gợi ý**, không phải độ đúng; nhãn AI trên tập mù mới chưa được người rà chốt.
3. Tỷ lệ của nhóm (**số bài mang nhãn / tổng bài**) **không cùng phép đo** với bài báo (**tỷ trọng lượt khớp từ khóa chuẩn hóa**), nên **không trừ hai bên để nói tăng/giảm**.

## Phương pháp tóm tắt

- **Thu thập:** liệt kê URL write-up theo trang CTFtime, tải văn bản bằng BeautifulSoup, lấy năm/thể thức từ metadata sự kiện (ID không phải năm), lưu metadata + hash và **giữ nguyên bản tải về gốc**.
- **Kiểm toán:** phát hiện và loại đoạn rác `ctftimecanary` **trong bản dẫn xuất**; chia nhóm theo độ dài, ưu tiên bản ≥200 ký tự sau khi làm sạch.
- **Phân loại:** từ điển **254 từ/cụm từ** do nhóm xây dựng theo **8 KA/55 KU** cộng 62 luật ngữ cảnh trong `classify_all_v4.py`; cho phép **đa KU**. `OSINT` được gộp vào **Human Security / Social Engineering**, không phải KU thứ 56; vẫn lưu `osint_signal`.
- **Đo lường:** đơn vị so sánh là tập KU/KA cấp bài; đếm khớp đúng, TP/FP/FN, micro P/R/F1 (chỉ tham khảo); với tập mù mới có thêm mức lệch 1 KU và Jaccard. Không báo P/R/F1 theo từng KU, không suy rộng cho 7.744 bài.

## Cấu trúc repo

```text
├── README.md
├── BAO_CAO_DU_AN.md          # Báo cáo dự án chính (v4 + G3/G4)
├── NT140.md                  # Báo cáo chi tiết phương pháp/kết quả/giới hạn
├── PROJECT_FILES.md          # Bản đồ tệp
├── dataset/                  # Mã, URL-only và ví dụ từ điển của bài báo gốc
└── dataset_new/
    ├── classify_all_v4.py     # Bộ phân loại hiện hành
    ├── keywords_team_pilot_v0.json
    ├── KA_KU_DEFINITIONS.md, KA_KU_REVIEW_GUIDE.md
    ├── analysis_ready/        # 7.744 văn bản sạch (local, KHÔNG commit)
    ├── downloaded/            # bản tải về gốc (local, KHÔNG commit)
    └── audit/
        ├── du_lieu/           # manifest, quality_report, manual_sample
        ├── phuong_phap/       # từ điển/quy tắc/so sánh bài báo
        ├── phan_loai/         # classified_all_v4.csv/.md, v4_percentages.csv, pilot v0
        ├── phan_loai_old/     # classified_old_v4.csv/.md (tái hiện, mô tả)
        ├── g1/                # bảng/biểu đồ G1 v4 + đối chiếu mô tả bài báo
        ├── kiem_dinh/         # G2 100 case + v4_blind_100/ (mù mới, nhãn AI)
        ├── g3/                # thống kê 34 AD + 7 ghi chú định tính
        └── g4/                # 3 phiếu kỹ năng minh họa
```

`.gitignore` ngăn đưa `dataset_new/downloaded/` và `dataset_new/analysis_ready/` (có nội dung write-up bên thứ ba) vào Git. **Không dùng `git add -f` cho hai thư mục này.**

## Chạy lại các bảng không cần corpus

```bash
python3 -B dataset_new/summarize_classifications.py v4
python3 -B dataset_new/build_g1_exploratory.py
python3 -B dataset_new/build_g1_paper_reference.py
python3 -B dataset_new/compare_reviewed_cases.py
python3 -B dataset_new/test_download_full_text.py
```

Các bước kiểm toán/tải/phân loại toàn văn cần dữ liệu cục bộ hợp lệ; xem `dataset_new/README.md` và `dataset_new/audit/README.md`. Không chạy crawler toàn tập chỉ để kiểm chứng bảng.

## Giới hạn & liêm chính

- Bộ 100 case G2 là **assisted review** (LLM gợi ý, người rà chốt), dùng làm **tập phát triển**; kết quả 96/100 là in-sample, không phải kết quả chính thức.
- Tập mù mới 100 case có nhãn **AI tham chiếu** chưa qua người rà chốt; 36,0% khớp tuyệt đối/75,0% lệch ≤1 KU chỉ là đối chiếu thăm dò v4 ↔ AI.
- Không suy rộng cho 7.744 bài, không kết luận xu hướng 2012–2020 vs 2021–2026; 2026 chưa trọn kỳ; 34 Attack–Defense quá ít để so sánh thống kê.
- Không đưa toàn văn write-up lên GitHub; không thực thi mã/lệnh trong văn bản không tin cậy.

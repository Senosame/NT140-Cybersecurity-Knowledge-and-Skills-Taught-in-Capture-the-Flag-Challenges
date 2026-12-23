# CHỐT DỰ ÁN NT140 — v11 và 100 ID cuối cùng (22/12/2026)

**Trạng thái:** phiên bản phân loại chốt là **v11** (`team_rules_v11_2026-12-22`, 122 luật ngữ cảnh). v11 được khóa trước khi đánh giá và chỉ chạy một lần trên **100 ID cuối cùng đã khóa** (seed `22120261222`). Nhãn tham chiếu là **nhãn AI rà soát toàn bộ, chưa qua người rà chốt** (`ai_full_review_not_human_verified`); mọi số liệu đối chiếu với nhãn AI chỉ là **thăm dò**, không phải độ chính xác chính thức.

## 1. Phiên bản chốt và phạm vi

- **Bản chốt:** v11 = v10 + 6 luật ngữ cảnh; v10 = v9 + 5 luật; v9 = v7 + 24 luật. Tổng **122 luật ngữ cảnh**, giữ từ điển v0 254 từ/cụm từ + `V4_EXTRA_TERMS`, 8 KA/55 KU.
- **Dữ liệu phát triển:** chỉ G2, G3 và tập chẩn đoán cũ. Không dùng lỗi/chi tiết của 100 ID cuối để sửa v10/v11.
- **Khóa:** `v11_lock.txt` ghi SHA-256 của mã/từ điển trước đánh giá; `v11_eval_result_lock.txt` khóa kết quả. Kết quả trên 100 ID cuối của v9, v10, v11 **trùng nhau hoàn toàn (0/100 ID đổi nhãn/cờ)**.
- **Kiểm thử:** 32 test đạt (`test_classify_all_v11`, `test_classify_all_v10`, `test_classify_all_v9`, `test_classify_all_v7`, `test_classify_all_v6`, `test_classify_all_v5`, `test_download_full_text`).

## 2. Bài học và lỗi rút ra từ ba tập phát triển

### 2.1. Số liệu v11 trên ba tập phát triển (đều là in-sample)

| Tập phát triển | Nhãn tham chiếu | n | Khớp trọn KU (tổng / bài có ≥1 KU) | TP / FP / FN | Micro P / R / F1 | Sai khác còn lại của v11 |
|---|---|---:|---:|---:|---:|---|
| **G2** | Assisted review, người rà chốt (`assisted_review_2026-12-20`) | 100 | **97/100**; **85/88** | 137 / 3 / 0 | 0,9786 / 1,0000 / 0,9892 | 3 FP `26520`, `27052`, `36883` |
| **G3** | AI full review, chưa qua người rà chốt | 34 | **30/34**; **26/30** | 89 / 3 / 1 | 0,9674 / 0,9889 / 0,9780 | 4 bài: `28789`, `38238`, `38625`, `40107` |
| **Tập chẩn đoán cũ** | AI labels, chưa qua người rà chốt; đã bị xem lỗi để phát triển v9–v11 | 100 | **74/100**; **62/88** | 110 / 30 / 16 | 0,7857 / 0,8730 / 0,8271 | 26 bài sai (25 `full_enough`, 1 `summary_or_link`) |

Ghi chú bảng:

- “Khớp trọn KU” đếm cả cặp **nhãn trống – dự đoán trống**: G2 có 12, G3 có 4, tập chẩn đoán cũ có 12 cặp rỗng–rỗng. Cột “bài có ≥1 KU” loại các cặp này khỏi tử số/mẫu số.
- G2: 3 lỗi đều là **gán thừa** (`26520` Access Control, `27052` System Access, `36883` Cryptography). Trong đó `26517` và `26520` có **nội dung giống hệt nhau** nhưng phiếu G2 chỉ gán Access Control cho `26517`; một bộ phân loại tất định theo văn bản không thể khớp cả hai.
- G3: `28789` gán thừa Social Engineering, `38238` bỏ sót Access Control, `40107` và `38625` gán thừa Cryptography.
- Tập chẩn đoán cũ: **gán thừa Cryptography 11 lượt** vẫn là lỗi lớn nhất; tiếp theo là gán thừa Digital Forensics 4, Component Reverse Engineering 3, System Control 3; bỏ sót Social Engineering 4, Implementation 3. Có 30 FP và 16 FN trên 26 bài sai.

### 2.2. Những điều sai/giới hạn phải ghi rõ

1. **Không được gọi ba tập trên là kết quả khái quát.** Cả G2, G3 và tập chẩn đoán cũ đều đã tham gia điều chỉnh luật v4–v11, nên mọi tỷ lệ khớp là **in-sample**. Tập chẩn đoán cũ từng được gọi là “tập mù” ở v4 nhưng sau khi lấy lỗi của nó để phát triển v9–v11 thì **không còn là tập mù**; chỉ dùng làm dữ liệu phát triển/chẩn đoán.
2. **Nhãn tham chiếu không đồng nhất và chưa phải chuẩn vàng.** G2 là assisted review có người rà chốt; G3, tập chẩn đoán cũ và 100 ID cuối là nhãn AI chưa qua người rà chốt. G2 còn xung đột nhãn ở cặp trùng nội dung `26517`/`26520`. Không thể cộng/gộp các tập thành một “độ chính xác” chung hay so trực tiếp 97/100 với 30/34 khi khác nguồn nhãn, số nhãn/bài và thể thức.
3. **Khớp trọn bị thổi phồng bởi cặp rỗng–rỗng.** Ba tập phát triển có 28 cặp rỗng–rỗng; 100 ID cuối có 6 cặp rỗng–rỗng trong 7 bài nhãn AI rỗng. Phải báo song song “trên tất cả” và “trên bài có nhãn”. Micro P/R/F1 không bị cộng từ cặp rỗng–rỗng, nhưng cũng không thay thế được khớp trọn tập KU.
4. **Thêm luật hẹp không chuyển thành tổng quát hóa.** Trên tập chẩn đoán cũ, v9 đạt 67/100, v10 lên 71/100, v11 lên 74/100; nhưng v10–v11 thêm 11 luật nữa vẫn **0/100 ID đổi nhãn trên 100 ID cuối** so với v9. Quy tắc viết tay tăng lên 122 luật, ngày càng khớp cách diễn đạt của tập phát triển nhưng không cải thiện dữ liệu mới.
5. **Lỗi tập trung ở biên KU và độ phủ ngữ nghĩa.** Còn gán thừa Cryptography/Component Reverse Engineering/Digital Forensics/System Control; bỏ sót Social Engineering/Implementation/Cryptanalysis/CRE; các luật OSINT, web, reverse, audio/forensic, crypto tự chế còn hẹp so với cách diễn đạt, ngôn ngữ (Hàn/Nhật) và tên công cụ trong write-up.
6. **Hạn chế thiết kế mẫu.** G2, tập chẩn đoán cũ và 100 ID cuối đều là Jeopardy; chỉ G3 có 34 bài Attack–Defense. Không suy rộng cho 7.744 bài, không kết luận xu hướng 2012–2020 so với 2021–2026; 2026 chưa trọn kỳ; corpus còn 141 tệp trùng nội dung và nhiều bài chỉ là tóm tắt/liên kết.
7. **Kỷ luật đánh giá.** Không sửa v11 sau khi xem kết quả 100 ID cuối; mọi phân tích bổ sung (lệch 1 nhãn, bài chỉ có 1 nhãn, 18 bài dự đoán rỗng) chỉ là mô tả phát hiện, không dùng để tinh chỉnh.

## 3. Quét 100 ID cuối cùng bằng v11 (một lần, đã khóa)

### 3.1. Thiết kế mẫu

- 100 ID mới, seed `22120261222`; loại 605 ID đã dùng trước đó; còn **7.139 ID đủ điều kiện** trong corpus 7.744.
- Phân bổ năm 2021–2026: **45/19/18/10/5/3**; cả 100 Jeopardy (34 bài Attack–Defense đã nằm trong G3).
- Quy trình: khóa v11 → rút mẫu 100 ID → AI rà soát toàn bộ → đối chiếu một lần với v11; không dùng lỗi mẫu này để sửa luật.
- Nhãn AI: 93 bài có ≥1 KU, 7 bài rỗng; 82 bài `full_enough`, 10 `summary_or_link`, 7 `script_only`, 1 `unreadable_or_blocked` (theo phiếu AI).

### 3.2. Kết quả đối chiếu với nhãn AI

| Tập | n | Khớp trọn KU | Khớp trọn KA | TP / FP / FN | Micro P / R / F1 | OSINT đồng thuận |
|---|---:|---:|---:|---:|---:|---:|
| Tất cả 100 bài | 100 | **34/100** | **46/100** | 71 / 28 / 69 | 0,7172 / 0,5071 / 0,5941 | 92/100 |
| Chỉ 82 bài `full_enough` | 82 | **25/82** | **37/82** | 61 / 25 / 61 | 0,7093 / 0,5000 / 0,5865 | 75/82 |

Đọc kèm các con số sau để không hiểu sai 34/100:

- Trong 100 bài: 7 bài nhãn AI rỗng, v11 dự đoán rỗng đúng 6 bài (6 cặp rỗng–rỗng); 93 bài có ≥1 nhãn KU thì v11 khớp trọn **28/93 (30,1%)**; nhãn KA khớp trọn **40/93 (43,0%)**.
- Theo số nhãn KU tham chiếu: rỗng 6/7; **1 KU: 22/54 (40,7%)**; 2 KU: 6/31; **3 KU: 0/8**.
- Theo số nhãn KA tham chiếu: rỗng 6/7; 1 KA: 35/63; 2 KA: 5/26; 3 KA: 0/4.
- **Lệch đúng 1 nhãn (mô tả, không phải tiêu chí đạt):** KU 42/100 (thiếu 33, thừa 9), KA 38/100 (thiếu 31, thừa 7); lệch đúng 1 ở KU hoặc KA 45/100; ở cả KU và KA 35/100. Nếu nới thành “lệch ≤1” (chỉ mô tả): KU 76/100, KA 84/100.
- **0/100 ID đổi nhãn/cờ giữa v9, v10 và v11.**

### 3.3. 18 bài dự đoán rỗng trong nhóm có đúng 1 KU tham chiếu

Trong 54 bài có đúng 1 KU theo AI, v11 bỏ sót hoàn toàn 23 bài; 18 bài v11 dự đoán **rỗng** (không có từ khóa từ điển nào khớp và không có luật regex nào khớp), 5 bài dự đoán 1 KU khác.

- **Theo KU AI:** Implementation 7, Social Engineering 3, Digital Forensics 3, Component Reverse Engineering 3, Cryptography 1, System Control 1.
- **Chất lượng văn bản:** 15 `full_enough`, 3 `summary_or_link` — không phải chủ yếu do bài quá ngắn.
- **Nguyên nhân:** khoảng trống từ vựng/ngữ cảnh — web/Implementation mô tả thao tác (`inspect`, console, route, `curl`, Python gadget, IEEE-754), OSINT diễn đạt theo ảnh/video/Wikipedia/YouTube, reverse dùng GDB/ILSpy/Game Boy/Z3, forensic tín hiệu audio/WAV/Logic2 `.sal`, crypto tự chế, Java reflection. Ngoài ra có 3 bài OSINT mà v11 bỏ cả KU lẫn cờ OSINT.
- Danh sách 18 ID: `34060`, `28430`, `29561`, `39202`, `38598`, `40586`, `27465`, `30735`, `26775`, `34649`, `38760`, `36414`, `37741`, `25816`, `36476`, `33807`, `40814`, `27139`.

### 3.4. Quét mở rộng v11 toàn corpus (bổ sung 23/12/2026, mô tả thăm dò)

- Sau khi chốt, nhóm chạy v11 trên **7.744 tệp dẫn xuất ưu tiên** để mô tả G1 (không sửa v11, không thay đổi kết quả 100 ID cuối): **5.464/7.744 bài (70,56%)** có ≥1 KU; **444 bài (5,73%)** có tín hiệu OSINT.
- Theo năm: 2021: 2.407/3.450 (69,77%); 2022: 1.027/1.450 (70,83%); 2023: 1.015/1.413 (71,83%); 2024: 552/794 (69,52%); 2025: 299/419 (71,36%); 2026*: 164/218 (75,23%).
- Theo thể thức: Jeopardy 5.434/7.710 (70,48%); Attack–Defense 30/34 (88,24%).
- Đây vẫn là **độ phủ gợi ý**, không phải độ đúng; các dao động theo năm không dùng để kết luận xu hướng.

## 4. Giới hạn khi trình bày và câu chữ chốt

**Không được nói/ghi:**

- “Độ chính xác 34%”, “độ chính xác 59,41%”, “kết quả kiểm định chính thức”, hay bất kỳ tên gọi nào ngụ ý 100 ID cuối là một tập kiểm định chính thức hoặc tập mù.
- “v11 cải thiện so với v9/v10 trên 100 ID cuối” — thực tế 0/100 ID đổi nhãn.
- “76/100 hoặc 84/100 là tỷ lệ đúng” — đây chỉ là thống kê mô tả độ lệch ≤1 nhãn.
- Kết luận xu hướng 2012–2020 so với 2021–2026, hoặc suy rộng 34/100 cho 7.744 bài.

**Câu chốt dùng cho báo cáo/slide:**

> v11 là bản chốt được xây dựng từ ba tập phát triển G2, G3 và tập chẩn đoán cũ, sau đó khóa và đối chiếu một lần trên 100 ID cuối đã khóa. Trên 100 bài, v11 khớp trọn tập KU ở 34/100 (28/93 bài có nhãn KU; 25/82 bài `full_enough`), TP/FP/FN 71/28/69, micro F1 59,41%; 0/100 ID đổi nhãn so với v9/v10. Nhãn tham chiếu là nhãn AI chưa qua người rà chốt, nên kết quả chỉ là đối chiếu thăm dò, không phải độ chính xác chính thức; cần người điền `v9_eval_human_check.csv` nếu muốn chốt nhãn tham chiếu.

## 5. Tệp và kiểm tra

- Mã chốt: `dataset_new/classify_all_v11.py` — SHA-256 `4ddcf3ec7bd29efd8d6a0505225ef2cc5a8a778072eadf86bd705f513770d463`.
- Khóa v11: `dataset_new/audit/v11_eval/v11_lock.txt`.
- Kết quả 100 ID cuối: `dataset_new/audit/v11_eval/v11_eval_predictions.csv`, `v11_eval_comparison.csv`, `v11_eval_summary.md`, `v11_eval_result_lock.txt`.
- Mẫu 100 ID và nhãn AI: `dataset_new/audit/v9_eval/v9_eval_sample.csv`, `v9_eval_ai_review.csv`; phiếu người rà: `v9_eval_human_check.csv` (hiện chưa điền).
- Khóa hồ sơ chốt: `dataset_new/audit/CHOT_DU_AN_LOCK.txt`.
- Kiểm tra lại: xem SHA-256 của các tệp trong `CHOT_DU_AN_LOCK.txt`; chạy 32 test tại mục 1; không chạy lại 100 ID cuối để tinh chỉnh.

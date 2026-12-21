# V4 đã khóa vs nhãn AI trên tập mù mới 100 case — đối chiếu thăm dò

**Trạng thái:** quy tắc v4 được khóa trước khi rút mẫu (`v4_blind_100_lock.txt`); dự đoán v4 nằm trong `v4_blind_100_predictions.csv`. Sau đó 100 case được AI rà nhãn theo rubric trong 10 batch riêng, **không xem trước dự đoán v4**, lưu tại `v4_blind_100_ai_labels.csv`. Đây là **nhãn AI, chưa được người rà kiểm tra/chốt**, không phải nhãn chuẩn và không phải kết quả chính thức; v3 vẫn là bản hiện hành. Không dùng kết quả này để tinh chỉnh v4 rồi tiếp tục gọi cùng tập là tập mù.

## 1. Thiết kế và trạng thái nhãn

- Mẫu: 100 ID mới, seed `14120261221`, từ 7.239 ID đủ điều kiện; phân bổ năm 2021–2026: 45/19/18/10/5/3; **100/100 Jeopardy**.
- Nhãn AI: 10 batch (1–12 case/batch, chia theo độ dài văn bản); mỗi batch đọc `KA_KU_REVIEW_GUIDE.md` + toàn văn case và ghi nhãn riêng, không đọc file dự đoán/classifier/nhãn cũ. Không có bước người rà kiểm tra hay chốt nhãn AI.
- Chất lượng văn bản theo AI: **83 `full_enough`**, 15 `summary_or_link`, 1 `unclear`, 1 `unreadable_or_blocked`.
- AI gán ≥1 KU cho **88/100** case (v4: **58/100**); AI bật OSINT `yes` cho **8/100** (v4: 2/100).

## 2. Kết quả đối chiếu v4 với nhãn AI

Đơn vị: tập KU/KA cấp bài (đa nhãn), chuẩn hóa chữ hoa/thường và khoảng trắng.

| Tập | n | Khớp đúng tập KU | Khớp đúng tập KA | TP / FP / FN | Micro Precision | Micro Recall | Micro F1 | OSINT đồng thuận |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Tất cả 100 case | 100 | **36 (36,0%)** | **44 (44,0%)** | **55 / 29 / 71** | **0,655** | **0,437** | **0,524** | 94/100 |
| Chỉ 83 case AI đánh `full_enough` | 83 | **26 (31,3%)** | **33 (39,8%)** | **51 / 27 / 64** | **0,654** | **0,443** | **0,528** | 77/83 |

- Có **64/100 case** khác tập KU giữa v4 và nhãn AI.
- Kết quả này thấp hơn nhiều so với 96/100 trên tập G2 cũ; lưu ý 96/100 là in-sample (v4 đã được điều chỉnh trên chính 100 case G2), còn đây là tập mù mới. Vì nhãn tham chiếu ở đây do AI tạo và chưa được người rà chốt, con số 36,0% chỉ là **đối chiếu thăm dò v4 ↔ AI**.

## 3. Lỗi nổi bật (v4 so với nhãn AI)

| KU | AI gán | V4 gán | TP | FN (AI có, v4 thiếu) | FP (v4 thừa) |
|---|---:|---:|---:|---:|---:|
| Implementation | 35 | 21 | 20 | **15** | 1 |
| Cryptanalysis | 18 | 4 | 3 | **15** | 1 |
| Digital Forensics | 20 | 17 | 13 | **7** | 4 |
| Cryptography | 15 | 19 | 9 | **6** | **10** |
| System Control | 6 | 3 | 0 | **6** | 3 |
| Social Engineering | 8 | 2 | 2 | **6** | 0 |
| Component Reverse Engineering | 13 | 12 | 8 | **5** | 4 |
| System Access | 5 | 1 | 0 | **5** | 1 |

- V4 bỏ sót nhiều case có KU (chỉ 58/100 case có ≥1 KU so với 88/100 theo AI), đặc biệt nhóm `Cryptanalysis`, `Implementation`, `Digital Forensics`, `System Control`, `System Access`, `Social Engineering`.
- V4 còn gán thừa `Cryptography` (10 FP), `Component Reverse Engineering` (4 FP), `Digital Forensics` (4 FP), `System Control` (3 FP).
- Bảng nhãn AI từng case: `v4_blind_100_ai_labels.csv`; dự đoán v4: `v4_blind_100_predictions.csv`; form gốc để trống nhãn: `v4_blind_100_form.csv`.

## 4. Giới hạn bắt buộc

- Nhãn AI **không phải nhãn người rà**; có thể sai, thiên lệch theo prompt/rubric hoặc do văn bản dài/ảnh ngoài; nếu người rà kiểm tra lại, tỷ lệ có thể thay đổi.
- Không gọi 36,0% là độ chính xác chính thức, không suy rộng cho 7.744 bài, không dùng để kết luận xu hướng 2012–2020 vs 2021–2026.
- Không tiếp tục sửa quy tắc v4 trên chính 100 case này rồi vẫn gọi đây là tập mù; mọi thay đổi quy tắc phải là phiên bản mới.

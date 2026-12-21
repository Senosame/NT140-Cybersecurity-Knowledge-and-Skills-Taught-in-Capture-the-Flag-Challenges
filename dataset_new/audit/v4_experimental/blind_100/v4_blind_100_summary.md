# V4 thử nghiệm — tập mù mới 100 case (khóa quy tắc trước khi rút mẫu)

**Trạng thái:** đã khóa quy tắc v4 trước khi rút mẫu; đã rút ngẫu nhiên 100 ID mới chưa dùng trước đó và chạy dự đoán v4. Form gốc vẫn để trống nhãn người rà; đã có **nhãn AI tham chiếu** (chưa được người rà kiểm tra/chốt) trong `v4_blind_100_ai_labels.csv`. Đối chiếu v4 với nhãn AI: **36/100 (36,0%)** khớp đúng tập KU trên tất cả 100 case; 26/83 (31,3%) trên 83 case AI đánh `full_enough` — xem `v4_blind_100_ai_vs_v4_summary.md`. Đây không phải kết quả chính thức; v3 vẫn là bản hiện hành.

## 1. Thiết kế mẫu

- Seed: `14120261221`; lấy ngẫu nhiên không lặp từ **7,239 ID đủ điều kiện** trong corpus 7.744, sau khi loại **505 ID** đã xuất hiện trong các mẫu/phiếu rà trước đó.
- Phân bổ năm 2021–2026: **45/19/18/10/5/3** (tổng 100); thể thức: **100/100 Jeopardy (100,0%)**, 0 Attack–Defense.
- Không dùng dự đoán v3/v4 để chọn mẫu. Không có toàn văn write-up trong repo; form chỉ chứa metadata/đường dẫn tệp local.
- Quy tắc v4 được khóa trước khi rút mẫu: xem `v4_blind_100_lock.txt` (SHA-256 script, từ điển, form, predictions).

## 2. Dự đoán v4 (mô tả, chưa phải độ đúng)

- Có ≥1 KU: **58/100 (58,0%)**; OSINT signal: **2/100**.
- KA: Data Security 33; Software Security 21; Component Security 12; Connection Security 5; System Security 4; Human Security 2.
- KU (đa nhãn): Implementation 21; Cryptography 19; Digital Forensics 17; Component Reverse Engineering 12; Cryptanalysis 4; System Control 3; Network Implementations 2; Social Engineering 2; Network Defense 1; System Access 1; Physical Media 1; Network Services 1.

## 3. Việc còn thiếu và giới hạn

- Form gốc `v4_blind_100_form.csv` vẫn để trống các cột nhãn (`text_quality`, `KA`, `KU`, `osint_signal`, `notes`). Đã có **nhãn AI tham chiếu** trong `v4_blind_100_ai_labels.csv` (chưa được người rà kiểm tra/chốt) và đối chiếu v4 ↔ AI tại `v4_blind_100_ai_vs_v4_summary.md`; cần người rà chốt nhãn nếu muốn kết quả chính thức hơn.
- Để đối chiếu khách quan, người rà nên điền form mà không xem trước `v4_blind_100_predictions.csv`; sau khi khóa form mới mở dự đoán v4. Nếu dùng gợi ý LLM và người rà chốt thì ghi rõ là assisted review, không gọi là kết quả chính thức.
- Không dùng các dự đoán v4 trên tập này để tiếp tục tinh chỉnh v4 rồi vẫn gọi đây là tập mù; mọi thay đổi quy tắc sau thời điểm khóa phải là phiên bản khác.

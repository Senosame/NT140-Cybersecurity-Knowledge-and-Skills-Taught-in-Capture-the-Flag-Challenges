# V11 — kết quả trên tập 100 ID mới đã khóa

**Trạng thái:** v11 được khóa trước khi đánh giá (`v11_lock.txt`, SHA-256 mã/từ điển); chỉ một lần chạy trên tập 100 ID mới đã khóa. Nhãn tham chiếu là nhãn AI rà soát độc lập, chưa qua người rà chốt (`ai_full_review_not_human_verified`); không phải kết quả chính thức.

## Thiết kế

- Mẫu: seed `22120261222`, 45/19/18/10/5/3 theo năm, 100 Jeopardy; loại 605 ID cũ; 7.139 ID đủ điều kiện.
- Phát triển v11 chỉ từ G2, G3 và tập chẩn đoán cũ; không đọc hoặc dùng lỗi/chi tiết của tập mới để sửa luật.
- v11 = v9 đã khóa + 5 luật ngữ cảnh (cookie, Solidity, same-origin/SAN, bearer token) + 6 luật ngữ cảnh v11; tổng 122 luật.

| Tập | Phiên bản | n | Khớp trọn KU | Khớp trọn KA | TP / FP / FN | Micro P / R / F1 | OSINT đồng thuận |
|---|---|---:|---:|---:|---:|---:|---:|
| Tất cả 100 bài | v9 | 100 | 34/100 | 46/100 | 71 / 28 / 69 | 0.7172 / 0.5071 / 0.5941 | 92/100 |
| Tất cả 100 bài | v11 | 100 | 34/100 | 46/100 | 71 / 28 / 69 | 0.7172 / 0.5071 / 0.5941 | 92/100 |
| Chỉ 82 bài full_enough | v9 | 82 | 25/82 | 37/82 | 61 / 25 / 61 | 0.7093 / 0.5000 / 0.5865 | 75/82 |
| Chỉ 82 bài full_enough | v11 | 82 | 25/82 | 37/82 | 61 / 25 / 61 | 0.7093 / 0.5000 / 0.5865 | 75/82 |

- Số ID đổi tập KU hoặc cờ OSINT giữa v9 và v11 trên mẫu: **0/100**.

## Giới hạn

- Kết quả là đối chiếu thăm dò khóa v11 với nhãn AI chưa qua người rà chốt; không gọi là độ chính xác chính thức.
- Cần người điền `v9_eval_human_check.csv` để chốt nhãn tham chiếu cho 100 ID này.
- V11 được phát triển trên G2/G3/tập cũ nên đây là đánh giá trên tập mới; kết quả không dùng để sửa v11.

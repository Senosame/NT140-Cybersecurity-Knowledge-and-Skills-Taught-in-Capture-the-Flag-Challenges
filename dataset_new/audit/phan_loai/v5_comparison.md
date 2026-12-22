# V5 — Đối chiếu với v4 trên cùng 7.744 ID

Có **89 bài** thay đổi tập KU hoặc cờ OSINT. Xem [danh sách theo ID](v5_changes.csv). Mỗi bài có thể mang nhiều KU.

| Trên 7.744 bài | v4 | v5 |
|---|---:|---:|
| Có ≥1 KU | 5248 | 5239 |
| Deployment and Maintenance | 2 | 21 |
| Network Defense | 38 | 4 |
| Systems Administration | 39 | 0 |
| OSINT | 417 | 420 |

## Đối chiếu nhãn theo ID

G2 là tập phát triển có người rà chốt. G3 là AI full review chưa qua người rà chốt. V5 được xây dựng sau khi xem G3, nên kết quả trên cả hai tập là **in-sample**. Các số đếm chỉ chẩn đoán sai khác, không ước lượng độ chính xác trên 7.744 bài.

| Tập / luật | Khớp tập KU | Trong đó cùng trống | Khớp tập KA | KU chung | KU chỉ luật | KU chỉ phiếu | Khớp cờ OSINT |
|---|---:|---:|---:|---:|---:|---:|---:|
| G2 / v4 | 96/100 | 11 | 97/100 | 136 | 3 | 1 | 100/100 |
| G2 / v5 | 96/100 | 11 | 97/100 | 136 | 3 | 1 | 100/100 |
| G3 / v4 | 7/34 | 4 | 11/34 | 35 | 16 | 55 | 32/34 |
| G3 / v5 | 7/34 | 4 | 17/34 | 52 | 11 | 38 | 33/34 |

Khớp tập xét toàn bộ nhãn trên một bài, không xét thứ tự. Ba cột KU chung/riêng đếm theo cặp (ID, KU). OSINT là cờ riêng, không tạo KU mới.

## G3 — Các nhãn chịu tác động

| Nhãn/cờ | v4 | v5 | AI | ID chỉ v5 so với AI | ID chỉ AI so với v5 |
|---|---:|---:|---:|---|---|
| Deployment and Maintenance | 0 | 15 | 15 | — | — |
| Network Defense | 4 | 0 | 0 | — | — |
| Systems Administration | 2 | 0 | 0 | — | — |
| OSINT | 1 | 4 | 3 | 28789 | — |

Cần người rà xác nhận các bất đồng và kiểm tra cả các nhãn bị loại ở những bài khác. G3 không có ví dụ dương theo AI cho hai KU mạng và quản trị, nên chưa đo được khả năng giữ lại nhãn phù hợp của hai luật này.

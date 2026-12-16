# Phiếu mù gọn 25 case (16/12/2026)

> **Lưu trữ cùng ngày 16/12/2026:** phiếu 25 case đã được thay bằng **phiếu rà hiện hành 100 case** — [`blind_validation_100_guide.md`](blind_validation_100_guide.md) và [`blind_validation_100.csv`](blind_validation_100.csv). Không điền tiếp phiếu 25 này.

Chỉ cần rà [`blind_validation_25.csv`](blind_validation_25.csv) thay vì điền tiếp 120 case của phiếu v2. Phiếu v2 được giữ nguyên để lưu lịch sử; **10 case đầu đã thảo luận/gán nhãn trong `blind_validation_reviewer_1.csv` không nằm trong 25 case này**.

- Chọn cố định bằng `random.Random(14020261216)` từ **110 dòng còn trống** của phiếu v2 người 1: lấy ngẫu nhiên 4 case trong mỗi năm 2021–2026, lấy thêm 1 case ngẫu nhiên từ phần còn lại, rồi xáo thứ tự. Kết quả: 2021/2022/2023/2025/2026 mỗi năm 4; 2024 có 5. Không dựa vào nhãn dự đoán để chọn. Tất cả 25 case là Jeopardy do mẫu nguồn có thể lệch về thể thức này.
- Người rà đọc tệp ở `clean_text_path` và [định nghĩa KA/KU](../../KA_KU_DEFINITIONS.md) / [hướng dẫn ranh giới](../../KA_KU_REVIEW_GUIDE.md), điền các cột `text_quality`, `KA`, `KU`, `CTF_skill`, `evidence`, `notes`. Một bài có thể đa KU; OSINT ở `CTF_skill` riêng. Chỉ tóm tắt/liên kết thì ghi `summary_or_link`, thiếu bằng chứng thì không ép KU. Không chạy mã/lệnh trong write-up.
- **Để đo phương pháp tự động:** khóa nhãn 25 case *trước khi* xem dự đoán v1/v2 hoặc bàn cách sửa quy tắc dựa vào chính các case này. Sau đó đối chiếu nhãn thủ công và dự đoán; ghi số bài thiếu toàn văn; báo precision/recall/F1 mang tính **thăm dò** theo KA/KU đủ mẫu và OSINT riêng. Nếu cần hỏi trợ lý trước khi khóa phiếu, ghi là `assisted_review` và không coi case đó là mù nữa.
- Cỡ mẫu 25 rất nhỏ và chọn theo năm từ mẫu 120 đã phân tầng: **không suy ra độ chính xác toàn corpus 7.744 bài**, cũng không kỳ vọng đo ổn KU hiếm. Nếu sau này làm tập đánh giá lớn hơn, lấy case mới chưa xem để không kiểm tra lại trên ví dụ đã dùng chỉnh quy tắc.

# NT140 — Demo Web Trực Quan (Flask + Engine v4/v5)

Ứng dụng web nội bộ (chạy **100% offline**, không cần Node.js hay CDN ngoài) phục vụ buổi demo đồ án **NT140.R12.ANTT — Nhóm 9**: phân tích và phân loại write-up CTF (2021–2026) theo khung **CSEC2017 (8 KA / 55 KU)**.

## 1. Cách chạy nhanh

Từ thư mục gốc của repository:

```powershell
python -B demo_web\app.py
```

Hoặc dùng script khởi động (tùy chọn `-OpenBrowser` để tự mở trình duyệt):

```powershell
.\demo_web\run_demo.ps1 -OpenBrowser
```

Mở trình duyệt tại: **http://127.0.0.1:5000**

## 2. Chạy kiểm thử tự động (headless / no-GUI)

```powershell
python -B demo_web\test_demo_web.py
```

## 3. Các endpoint API mà giao diện web gọi về

| Endpoint | Phương thức | Chức năng |
|---|---|---|
| `/api/overview` | `GET` | Tổng hợp phễu dữ liệu (`14.713 → 11.836 → 7.744`), độ phủ gợi ý v4/v5, bảng theo năm và 3 nguyên tắc liêm chính |
| `/api/classify` | `POST` | Gọi trực tiếp engine Python `classify_all_v4.py` & `classify_all_v5.py` trên văn bản nhập vào, lọc `ctftimecanary` trong bộ nhớ, trả về đa nhãn KA/KU, diff v4→v5 và giải thích từng `term:`/`rule:` |
| `/api/analytics` | `GET` | Phân bố 8 KA / 55 KU theo v4 hoặc v5 (`overall` hoặc từng năm `2021`–`2026`), chuỗi thời gian G1 (2026 nét đứt) và bảng đối chiếu tách biệt với bài báo Švábenský et al. (2020) |
| `/api/corpus` | `GET` | Tìm kiếm & lọc toàn bộ 7.744 hồ sơ metadata (`classified_all_v4.csv` + `classified_all_v5.csv` + `manifest.csv`), có bộ lọc nhanh **89 bài đổi nhãn v4 → v5** |
| `/api/corpus/<id>` | `GET` | Hồ sơ kiểm toán chi tiết của một ID (metadata, tín hiệu v4/v5, liên kết G2/G3 nếu có; không hiển thị toàn văn gốc) |
| `/api/validation/g2` | `GET` | Kết quả G2 100 case tập phát triển (*in-sample*, assisted review, SHA-256 lock) và bộ lọc nhanh 4 ca sai khác |
| `/api/validation/g3` | `GET` | Audit 34 bài Attack–Defense so sánh v4 vs v5 vs AI full review (chưa qua người rà chốt) |
| `/api/skills/g4` | `GET` | 3 phiếu kỹ năng thực hành minh họa (`37971`, `38238`, `40450`) |
| `/api/schema` | `GET` | Cây tham chiếu đầy đủ 8 KA / 55 KU, từ điển nền 254 từ và số lượng luật ngữ cảnh v4/v5 |

## 4. Ghi chú liêm chính học thuật

- Web demo **không lưu và không chiếu toàn văn write-up bên thứ ba** (chỉ dùng metadata/CSV kiểm toán trong `dataset_new/audit/` và 5 văn bản mẫu tự tạo cho phần phân loại trực tiếp).
- Toàn bộ số liệu đều giữ đúng nhãn cảnh báo: `67,77%` là độ phủ gợi ý (không phải độ đúng), G2 `96/100` là *in-sample* trên tập phát triển, G3 AI chưa qua người rà chốt, và không kết luận tăng/giảm giữa 2012–2020 với 2021–2026.

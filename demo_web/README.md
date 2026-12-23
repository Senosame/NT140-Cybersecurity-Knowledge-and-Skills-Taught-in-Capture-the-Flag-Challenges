# NT140 — Demo Web Trực Quan (Flask + Bản chốt v11)

Ứng dụng web nội bộ (chạy **100% offline**, không cần Node.js hay CDN ngoài) phục vụ demo đồ án **NT140.R12.ANTT — Nhóm 9**, cập nhật đầy đủ theo **bản chốt v11 (`team_rules_v11_2026-12-22`, 122 luật ngữ cảnh)**.

## 1. Cách chạy nhanh

```powershell
python -B demo_web\app.py
```

Hoặc:

```powershell
.\demo_web\run_demo.ps1 -OpenBrowser
```

Truy cập: **http://127.0.0.1:5000**

## 2. Chạy kiểm thử tự động (headless / no-GUI)

```powershell
python -B demo_web\test_demo_web.py
```

## 3. Các endpoint API

| Endpoint | Phương thức | Chức năng |
|---|---|---|
| `/api/meta` | `GET` | Thông tin bản chốt v11 (122 luật), tóm tắt corpus 7.744 bài, 3 điểm chốt và 5 mẫu demo |
| `/api/classify` | `POST` | Gọi trực tiếp `classify_all_v4.py` (62 luật) và `classify_all_v11.py` (122 luật), lọc `ctftimecanary` trong bộ nhớ, trả về đa nhãn KA/KU, diff v4→v11 và giải thích `term:`/`rule:` |
| `/api/classify-file` | `POST` | Tải tệp văn bản (`multipart/form-data`, tối đa 2 MB, `.txt`/`.md`/`.log`...) từ trình chọn tệp hoặc kéo thả và chạy phân loại v4 & v11 ngay lập tức |
| `/api/analytics` | `GET` | Thống kê G1 theo v11 (70,56%) hoặc v4 (67,77%), chuỗi theo năm 2021–2026*, bảng thay đổi v4→v11 và đối chiếu tách biệt với bài báo Švábenský et al. (2020) |
| `/api/corpus` | `GET` | Tìm kiếm & lọc 7.744 hồ sơ metadata (`classified_all_v11.csv` + `classified_all_v4.csv` + `manifest.csv`), có bộ lọc các bài đổi nhãn v4→v11 |
| `/api/corpus/<id>` | `GET` | Hồ sơ kiểm toán chi tiết của một ID (metadata, tín hiệu v4/v11, liên kết 100 ID cuối / G2 / G3) |
| `/api/validation/v11_final` | `GET` | Kết quả đối chiếu 1 lần bản chốt v11 trên **100 ID cuối đã khóa** (`34/100` KU, `71/28/69`, micro F1 `59,41%`, `0/100` đổi nhãn so với v9/v10) |
| `/api/validation/g2` | `GET` | Tập phát triển G2 100 case *in-sample* (`v4: 96/100 → v11: 97/100`) |
| `/api/validation/g3` | `GET` | Tập phát triển/chẩn đoán G3 34 bài Attack–Defense *in-sample* (`v4: 7/34 → v11: 30/34`) |

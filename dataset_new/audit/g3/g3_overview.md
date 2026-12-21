# G3 — thống kê tự động (34 Attack–Defense) — nhãn v3

- Tổng: **34** bài, **14** sự kiện.
- Theo năm: 2021: 10; 2022: 5; 2023: 8; 2024: 7; 2025: 3; 2026: 1
- Số ký tự sạch: min 216; trung vị 6,444; max 14,820.
- Có ≥1 KU v3: **24/34 (70.59%)**; OSINT signal: **0**.
- Trạng thái nhãn v3: automatic_exploratory: 24; unclassified: 10

## KA (đa nhãn)
| KA | Số bài AD |
|---|---:|
| Data Security | 13 |
| Component Security | 8 |
| Connection Security | 6 |
| Software Security | 5 |
| Organizational Security | 5 |
| System Security | 3 |

## KU (đa nhãn)
| KU | Số bài AD |
|---|---:|
| Cryptography | 12 |
| Component Reverse Engineering | 8 |
| Systems Administration | 5 |
| Network Defense | 4 |
| Analysis and Testing | 3 |
| Implementation | 3 |
| Cryptanalysis | 3 |
| Network Services | 3 |
| Common Systems Architecture | 2 |
| Data Integrity and Authentication | 2 |
| System Control | 1 |
| Digital Forensics | 1 |
| System Access | 1 |
| Network Implementations | 1 |

---

## Ghi chú định tính G3 — 7 bài minh họa (không đại diện cho 34 bài Attack–Defense)

**Trạng thái:** đã điền **7/34** dòng `g3_qualitative_notes.csv` cho 7 bài `solution_like` được chọn; 27 dòng còn lại để trống (không chọn). Đây là **minh họa định tính**, không dùng để suy rộng hay kết luận thống kê cho 34 bài Attack–Defense hoặc toàn corpus.

- 7 ID: `29098`, `34556`, `37971`, `38238`, `39483`, `40450`, `41122` — trải 6 năm (2021–2026) và 7 sự kiện (1328, 1598, 2011, 2049, 2351, 2780, 3312).
- `37971` và `38238` là 2 bài tiếng Anh bổ sung để review; `29098` tiếng Nga, `41122` tiếng Trung; 5 bài còn lại tiếng Anh.
- Toàn văn chỉ lưu cục bộ ngoài repo (không đưa lên GitHub); bảng dưới đây chỉ chép phần ghi chú định tính đã thống nhất.

| ID | Năm | Event | Tóm tắt 1 câu | Nhóm chủ đề thao tác | Chất lượng văn bản | Ghi chú |
|---|---:|---:|---|---|---|---|
| 29098 | 2021 | 1328 | Write-up phân tích binary dịch vụ Secure Database (CTFZone 2021), nhận diện MurmurHash2 và tạo dữ liệu đầu vào để lợi dụng truy vấn SQL lấy flag. | Reverse engineering + SQL injection | `full_enough` | Bài dài, có code và các bước phân tích; 1/34 bài AD; chỉ minh họa định tính, không suy rộng RQ2. |
| 34556 | 2022 | 1598 | Write-up phân tích web app viết bằng Emacs/org-mode, khai thác `#+MACRO` eval Lisp để chạy lệnh đọc `flag.org`, rồi vá `export.el` để chặn các từ khóa. | Web exploitation + vá phòng thủ (Attack–Defense) | `full_enough` | Có cả exploit và bản vá; 1/34 bài AD; chỉ minh họa định tính, không suy rộng RQ2. |
| 37971 | 2023 | 2011 | Write-up FaustCTF 2023 tic-tac-toe: vá ELF header bị hỏng và anti-debug `ptrace`/SIGTRAP để dịch ngược bằng Ghidra/GDB; lợi dụng hàm so sánh mật khẩu chỉ kiểm tra phần đầu và lệnh ẩn `trollolo` để brute-force 2 ký tự đầu mật khẩu của flagbot, đăng nhập và lấy flag. | Reverse engineering + binary exploitation / auth bypass (pwn/rev) | `full_enough` | Bài tiếng Anh bổ sung để review; nhiều ảnh minh họa dùng link ngoài nên một số bước phụ thuộc ảnh, nhưng phần giải thích và script khai thác đủ theo dõi; 1/34 bài AD; chỉ minh họa định tính, không suy rộng RQ2. |
| 38238 | 2023 | 2049 | Write-up Django Bells (web service): khai thác parser XML tự viết (ghi đè entity mặc định và smuggling request qua endpoint `/read`) để đọc `db.sqlite3`, và lỗi truyền sai thứ tự tham số khi sinh token để dự đoán token đọc bài riêng tư. | Web exploitation: XML parser / request smuggling + predictable token | `full_enough` | Bài tiếng Anh bổ sung để review; ngắn gọn, có code khai thác cho cả 2 lỗi; không thấy phần vá/defense chi tiết; 1/34 bài AD; chỉ minh họa định tính, không suy rộng RQ2. |
| 39483 | 2024 | 2351 | Write-up mô tả binary chat `achat` của FaustCTF 2024, phân tích lỗi kiểm tra session lỏng và buffer overflow/format string để tìm flag. | Binary exploitation / reverse engineering | `full_enough` | Bài ngắn, đủ thao tác; 1/34 bài AD; chỉ minh họa định tính, không suy rộng RQ2. |
| 40450 | 2025 | 2780 | Write-up phân tích web Flask Birthdaygram (FaustCTF 2025): JWT secret cố định, lỗi phân quyền bình luận ảnh riêng tư và cập nhật profile trái phép, kết hợp zsteg để lấy flag. | Web exploitation (JWT, access control) + steganography | `full_enough` | Có mô tả lỗ hổng và script khai thác; 1/34 bài AD; chỉ minh họa định tính, không suy rộng RQ2. |
| 41122 | 2026 | 3312 | Write-up phân tích service NekoVM + SQLite `imc` (FAUST CTF 2026), khai thác chuỗi lỗi SQLite double-quote fallback, thiếu `return` trong `catch` và thiếu kiểm tra NULL để đọc flag giữa các tenant; kèm đề xuất bản vá. | Phân tích mã nguồn + SQL injection / logic flaws | `full_enough` | Bài chi tiết, có nhiều bước kỹ thuật và bản vá; 1/34 bài AD; chỉ minh họa định tính, không suy rộng RQ2. |

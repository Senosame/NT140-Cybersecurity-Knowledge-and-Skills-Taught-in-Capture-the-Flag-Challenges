# G4 — Phiếu kỹ năng thực hành: 3 write-up Attack–Defense minh họa

**Phạm vi:** 3 bài `solution_like` trong `dataset_new/analysis_ready/writeups/` (không đưa toàn văn lên repo). Đây là **minh họa định tính**, không phải đo lường hiệu quả học tập, không suy rộng cho 34 bài Attack–Defense hay 7.744 bài; bằng chứng dựa trên bài tự thuật, không có quan sát trực tiếp/think-aloud.

---

## Phiếu 1 — ID `37971` (2023, event 2011, Attack–Defense): FaustCTF 2023 *tic-tac-toe*

- **Văn bản local:** `dataset_new/analysis_ready/writeups/2023/Attack-Defense/37971.txt`
- **Tóm tắt thử thách & lời giải:** binary chơi tic-tac-toe có ELF header bị hỏng và anti-debug `ptrace`; tác giả sửa header, dùng Ghidra/GDB phân tích menu/login, phát hiện hàm so sánh mật khẩu rút gọn và lệnh ẩn `trollolo`, rồi brute-force 2 ký tự đầu mật khẩu của user flagbot để đọc flag.
- **Kiến thức nền liên quan:** Component Security → Component Reverse Engineering; Software Security → Implementation (lỗi so sánh mật khẩu); System Security → System Access (vượt đăng nhập) — đây là gợi ý theo rubric, không phải nhãn chuẩn.
- **Thao tác/kỹ năng quan sát được:**

| Thao tác/kỹ năng | Bằng chứng ngắn trong write-up | Tiêu chí quan sát |
|---|---|---|
| Sửa ELF header bằng hex editor để debugger nhận binary | “patching them with some hex editor (e.g. `hexedit`)”; “make GDB & co. understand” | Nêu được trường header bị hỏng và sửa đúng để chạy/debug |
| Đọc binary tĩnh bằng Ghidra, lần theo menu và con trỏ hàm | “look at it statically using Ghidra”; tìm menu, strings lệnh, indirect call trong `.bss` | Xác định được hàm xử lý lệnh và nơi con trỏ được gán |
| Dynamic debugging + patch anti-debug | “attaching ... is already traced”; tìm `ptrace`, “overwriting it with multiple `NOP (0x90)`” | Giải thích được vì sao GDB bị chặn và cách vô hiệu hóa |
| Quan sát hành vi dịch vụ/DB để lần ra nơi lưu flag | “sqlite3”; flagbot password chứa flag; lệnh `trollolo` in mật khẩu | Liên hệ dữ liệu trong DB với luồng đăng nhập/flag |
| Viết script khai thác và brute-force có kiểm soát | Script `pwntools`: gửi chuỗi `login`, thử các cặp 2 ký tự, gửi `trollolo`, regex lấy mật khẩu, xoay chuỗi `FAUST` | Script chạy được; hiểu giới hạn độ dài mật khẩu và vì sao chỉ cần 2 ký tự |

- **Tiêu chí đánh giá gợi ý:** người học có thể tự lặp lại quy trình sửa header → phân tích tĩnh → patch `ptrace` → hiểu bug so sánh → viết script brute-force; giải thích được từng bước, không chỉ chạy script.
- **Giới hạn:** nhiều bước minh họa bằng ảnh ngoài nên khó tự kiểm chứng một phần; write-up tự thuật; không đo thời gian/thành thạo thực tế.

---

## Phiếu 2 — ID `38238` (2023, event 2049, Attack–Defense): *Django Bells*

- **Văn bản local:** `dataset_new/analysis_ready/writeups/2023/Attack-Defense/38238.txt`
- **Tóm tắt thử thách & lời giải:** web app có frontend/API backend; tác giả đọc mã nguồn, khai thác parser XML tự viết (ghi đè entity, smuggling request qua `/read`) để đọc `db.sqlite3`, và lỗi truyền sai thứ tự tham số khi tạo token (`Token(stamp, nonce)`) để dự đoán token đọc bài riêng tư.
- **Kiến thức nền liên quan:** Software Security → Implementation (parser/input validation, request smuggling, lỗi kiểm tra token); Data Security → Data Integrity and Authentication / Access Control (token dự đoán được, đọc nội dung riêng tư) — gợi ý theo rubric, không phải nhãn chuẩn.
- **Thao tác/kỹ năng quan sát được:**

| Thao tác/kỹ năng | Bằng chứng ngắn trong write-up | Tiêu chí quan sát |
|---|---|---|
| Đọc source Python/Django, lần luồng frontend → API | “api ‘backend’ and a ‘frontend’”; endpoint `/create`, `/list`, `/read/<post_id>/<post_token>`, `/report` | Vẽ/lần được luồng request và xác định chỗ xử lý dữ liệu |
| Nhận diện lỗi custom XML parser | “custom parser that seems buggy”; `secure=true` chặn thêm entity nhưng chỉ so độ dài `len(self.xe)>5`; thay entity mặc định | Chỉ ra điều kiện kiểm tra bị vượt và cách lợi dụng |
| Kết hợp endpoint `/read` để smuggling request tới backend | `make_api_call` dùng `requests.get(unquote(url))`; payload base64 + URL encode gửi qua `/read` tới `report` | Tự tạo payload URL encode và giải thích đường đi của request |
| Viết script khai thác web | Script `urllib`, `base64` + `quote` gửi payload, đọc phản hồi `db.sqlite3` | Script tái tạo được; hiểu vì sao encode hai lớp |
| Phát hiện lỗi sinh token & dự đoán token | `Token(stamp, nonce)` khác `__init__(nonce, time_stamp)`; lấy timestamp từ `/list`, `hashlib.md5(str(timestamp).encode())` | Chỉ ra lỗi thứ tự tham số; tái tạo token và đọc bài riêng tư |

- **Tiêu chí đánh giá gợi ý:** giải thích được cả hai lỗi độc lập; tự xây payload XML/base64/URL encode và script dự đoán token; nêu được hệ quả bảo mật (đọc dữ liệu riêng tư).
- **Giới hạn:** bài ngắn, không có phần vá/defense chi tiết; không kiểm chứng được môi trường API thật từ văn bản; tự thuật một lần.

---

## Phiếu 3 — ID `40450` (2025, event 2780, Attack–Defense): *Birthdaygram*

- **Văn bản local:** `dataset_new/analysis_ready/writeups/2025/Attack-Defense/40450.txt`
- **Tóm tắt thử thách & lời giải:** web Flask có đăng ký/đăng nhập, upload ảnh, bình luận và kiểm soát riêng tư; tác giả lợi dụng JWT secret mặc định để tạo token, lỗi phân quyền bình luận/ảnh riêng tư và cập nhật profile trái phép, kết hợp tải ảnh và chạy `zsteg` để lấy flag.
- **Kiến thức nền liên quan:** Software Security → Implementation; Data Security → Data Integrity and Authentication (JWT secret yếu); Data Security → Access Control; System Security → System Access (vượt quyền xem ảnh/bình luận, đổi profile); Data Security → Digital Forensics theo quy ước stego/artifact của nhóm; Human Security → Social Engineering + `osint_signal=yes` do tra cứu `teams.json` công khai theo quy ước v4 — gợi ý theo rubric.
- **Thao tác/kỹ năng quan sát được:**

| Thao tác/kỹ năng | Bằng chứng ngắn trong write-up | Tiêu chí quan sát |
|---|---|---|
| Đọc source Flask, xác định JWT secret cấp phát từ biến môi trường có giá trị mặc định | “JWT secret ... defaults to a predictable value”; `jwt.encode(..., SECRET, algorithm="HS256")` | Chỉ ra nguyên nhân token bị giả mạo và cách ký lại |
| Tạo JWT giả danh user/admin và gửi bằng requests.Session | `create_admin_jwt`; `session.cookies.set("session", token)`; gọi `/profile`, `/view/...`, `/image/...` | Tự tạo token hợp lệ giả và truy cập endpoint được bảo vệ |
| Khai thác lỗi phân quyền bình luận/ảnh riêng tư và cập nhật profile | Các đoạn exploit 2 và 3: đọc bình luận ảnh riêng tư, đổi `username` qua `/updateProfile/username`, sinh token cho tài khoản bị chiếm | Chỉ ra thiếu kiểm tra authorization và mô tả được hệ quả |
| Xử lý artifact ảnh: base64 decode, ghi file tạm, chạy `zsteg` | `zsteg_from_base64`; `subprocess.run(['zsteg', temp_file_path])`; đọc kết quả `results.txt` | Tự thực hiện đúng các bước trích dữ liệu ẩn từ ảnh |
| Viết script tự động hóa chuỗi exploit web | Dùng `requests`, `jwt`, `base64`, `subprocess`; tách hàm `create_admin_jwt`, `zsteg_from_base64` | Script chạy lại được các bước; giải thích được thứ tự khai thác |

- **Tiêu chí đánh giá gợi ý:** tái tạo được chuỗi JWT giả → truy cập/leo quyền → lấy ảnh → `zsteg`; phân biệt được lỗi xác thực (JWT) và lỗi phân quyền (authorization).
- **Giới hạn:** bài dài, một số bước gắn với môi trường challenge cụ thể; không đo được khả năng làm lại dưới áp lực thời gian; tự thuật.

---

## Tổng hợp giới hạn G4

- Chỉ 3 write-up minh họa, không phải mẫu đại diện; không suy thành “sinh viên đã đạt kỹ năng” khi chưa có đánh giá người học trước–sau.
- Bằng chứng là **tự thuật trong write-up**; không có quan sát trực tiếp, phỏng vấn hay think-aloud.
- 3 phiếu giúp minh họa cách phân biệt **kiến thức (KA/KU)** với **thao tác/kỹ năng** và tiêu chí đánh giá; nếu tiếp tục mở rộng có thể chọn thêm ca ngoài 3 bài này và nhờ người rà chốt.

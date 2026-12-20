# 3 case gợi ý cho demo G2 — 100 case mới (assisted review)

**Mục đích:** minh họa ngắn 3 kiểu lỗi tiêu biểu của v3 trên bộ G2 100 case mới đã khóa. Các case đều là `full_enough`, văn bản ngắn (781–1.013 ký tự), nằm trong `g2_assisted_100_locked.csv` / `g2_assisted_100_comparison.csv`.

> **Lưu ý khi trình bày:** đây là nhãn **assisted review** (LLM gợi ý, người rà chốt), không phải nhãn chuyên gia độc lập hay kết quả kiểm định chính thức. Chỉ chiếu metadata + 2–3 dòng trích ngắn; **không chiếu toàn văn** write-up lên màn hình.

| Case | ID / năm | Nhãn người rà chốt | v3 gán | Lỗi chính | Thông điệp demo |
|---|---|---|---|---|---|
| **53** | `25692` / 2021 | Software Security — `Implementation` | Data Security — `Cryptography` | FN `Implementation`; FP `Cryptography` | Base64 chỉ là bước phụ; thao tác chính là chèn payload PHP thực thi lệnh (`system('more index.php')`) để đọc flag → v3 bỏ sót `Implementation` và gán thừa `Cryptography` vì thấy giải mã Base64. |
| **71** | `27433` / 2021 | Data Security — `Cryptanalysis` | Data Security — `Cryptography` | FN `Cryptanalysis`; FP `Cryptography` | Bài cho ciphertext XOR khóa 5 byte; lời giải dùng crib `actf{` và bộ giải XOR để **phá mã / khôi phục bản rõ**, không phải chỉ áp dụng mã hóa → v3 nhầm `Cryptography` thay vì `Cryptanalysis`. |
| **26** | `30925` / 2021 | Data Security — `Digital Forensics` | Data Security + Connection Security — `Digital Forensics`; `Network Defense`; `Network Services` | TP `Digital Forensics`; FP `Network Defense`; FP `Network Services` | Bài dùng Wireshark lọc `ftp.response.code == 230` và Follow TCP Stream để lấy mật khẩu từ PCAP → v3 nhận đúng `Digital Forensics` nhưng gán thêm `Network Defense`/`Network Services` dù không phân tích cơ chế phòng thủ hay dịch vụ. |

## Ghi chú nhanh từng case

### Case 53 — ID `25692` (2021)
- **Tệp local:** `dataset_new/analysis_ready/writeups/2021/Jeopardy/25692.txt`
- **URL:** https://ctftime.org/writeup/25692
- **Tóm tắt:** web challenge có tham số ẩn `url` được Base64; decode ra code PHP đánh giá `User-Agent`; người giải gửi payload Base64 chứa PHP thực thi lệnh (`system('more index.php')`) để đọc flag.
- **Gợi ý lời nói (~30 giây):** “Ở case 53, v3 thấy Base64 nên gán `Cryptography`, nhưng thao tác giải bài là khai thác lỗi thực thi lệnh trong web — thuộc `Implementation`. Đây là ví dụ vừa bỏ sót KU chính vừa gán thừa KU phụ.”

### Case 71 — ID `27433` (2021)
- **Tệp local:** `dataset_new/analysis_ready/writeups/2021/Jeopardy/27433.txt`
- **URL:** https://ctftime.org/writeup/27433
- **Tóm tắt:** ciphertext XOR khóa 5 byte; dùng crib `actf{` và decoder XOR (dcode.fr) để khôi phục bản rõ.
- **Gợi ý lời nói (~30 giây):** “Case 71 là bài phá XOR bằng crib và công cụ giải mã — trọng tâm là `Cryptanalysis`. v3 gán `Cryptography`; đây là lỗi nhầm giữa dùng mã hóa và phá mã, một nhóm lỗi lặp lại trong bộ 100 case.”

### Case 26 — ID `30925` (2021)
- **Tệp local:** `dataset_new/analysis_ready/writeups/2021/Jeopardy/30925.txt`
- **URL:** https://ctftime.org/writeup/30925
- **Tóm tắt:** phân tích packet capture bằng Wireshark, lọc phản hồi FTP thành công `ftp.response.code == 230`, Follow TCP Stream để lấy mật khẩu plaintext.
- **Gợi ý lời nói (~30 giây):** “Case 26 minh họa lỗi gán thừa theo ngữ cảnh mạng: đọc PCAP để lấy mật khẩu là `Digital Forensics`, nhưng v3 bật thêm `Network Defense` và `Network Services`. Cần siết quy tắc để chỉ gán KU mạng khi bài thực sự phân tích cơ chế dịch vụ/phòng thủ.”

**Dự phòng nếu cần ví dụ v3 bỏ trống hoàn toàn:** case 35 — ID `28204` (2021), người rà chốt `Software Security / Implementation`, v3 không gán KU nào (thoát pager `more` trong REPL Python bằng tiền tố `!` để đọc `flag.txt`).

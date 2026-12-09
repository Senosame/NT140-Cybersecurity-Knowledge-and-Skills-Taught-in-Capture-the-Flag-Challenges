# Rà sơ bộ 60 bài mẫu — nhãn gợi ý, KHÔNG phải nhãn chuẩn

Ngày 09/12/2026. Đọc văn bản sạch tại `review_sample.md`, không mở/chạy lệnh hay liên kết trong write-up. So với `review_predictions.csv` sau khi đọc. Đây là **một lượt đọc của trợ lý**, không phải hai người gán nhãn độc lập hoặc phép đánh giá độ chính xác của từ điển. Bốn bài `25940`, `27550`, `31320`, `29668` đã được người dùng đề xuất nhãn trong hội thoại; không coi là nhãn mù/độc lập. `28791` đã được trợ lý gợi ý nhãn trước lượt rà này. Mẫu chọn chủ đích 30 bài khớp/30 không khớp, **không đại diện tỷ lệ ngoài mẫu**.

Ký hiệu: `D/Forensics` = Data Security / Digital Forensics; `D/Crypto` = Data Security / Cryptography; `D/Cryptanalysis` = Data Security / Cryptanalysis; `D/Integrity` = Data Security / Data Integrity and Authentication; `S/Implementation` = Software Security / Implementation; `S/Testing` = Software Security / Analysis and Testing; `C/Reverse` = Component Security / Component Reverse Engineering; `N/Defense` = Connection Security / Network Defense; `Y/Access` = System Security / System Access; `Y/Control` = System Security / System Control. Dấu `?` nghĩa là cần người duyệt quyết định. *Không khớp* ở bảng dưới nghĩa là máy không phát hiện KU nào.

| ID | KU máy v0 | Nhãn nội dung gợi ý / quyết định sơ bộ |
|---|---|---|
| 28791 | C/Reverse | C/Reverse; S/Implementation (phụ: lỗi giới hạn stack). |
| 25940 | C/Reverse | C/Reverse; phân tích ELF bằng Cutter/angr. Người dùng đã chọn. |
| 27550 | D/Crypto; D/Forensics | **Chỉ D/Forensics**: dùng Volatility trích khóa từ memory dump; `RSA` chỉ là loại khóa tìm được. Người dùng đã chọn. |
| 31320 | C/Reverse | C/Reverse; đọc assembly để suy ra PIN. Người dùng đã chọn. |
| 29668 | D/Crypto | **D/Forensics**: điều tra SMS/Discord/Notes trên tablet; `decrypt` chỉ là bước mở ghi chú bằng mật khẩu đã tìm. Người dùng đã chọn. |
| 28467 | không khớp | D/Forensics?: xem metadata PDF và giải mã giá trị hex của ID. |
| 31120 | không khớp | S/Implementation: vượt bộ lọc đầu vào PHP để injection. |
| 28749 | không khớp | S/Implementation: vượt kiểm tra hash bằng cách đưa array vào PHP; **không phải tìm va chạm SHA-256 thực**. |
| 28981 | không khớp | **Loại/đợi toàn văn**: chỉ có đề bài và liên kết `denylist.json`, không có bước giải. |
| 29343 | không khớp | **D/Forensics (quy ước mở rộng của nhóm) + kỹ năng CTF bổ sung: OSINT**. Dùng `dig` xem bản ghi A hiện tại rồi tra lịch sử DNS công khai trên SecurityTrails để tìm IP cũ; **không phân tích tệp DNS/PCAP**. Bài này thiên về điều tra nguồn mở; ghi rõ phần Digital Forensics là quy ước mở rộng, không diễn giải là digital forensics nghiêm ngặt của CSEC2017. |
| 32341 | không khớp | **Đợi toàn văn**: chỉ tóm tắt một câu về lỗi xác thực dựa trên hash/factorization; gợi ý D/Integrity hoặc D/Cryptanalysis nhưng không đủ bước giải để kiểm tra. |
| 33725 | không khớp | S/Implementation; Y/Control? Tận dụng buffer overflow, ROP; thiếu biến thể `bufferoverflow` trong từ điển. |
| 34294 | C/Reverse | C/Reverse: đảo ngược phép tính kiểm tra từng ký tự trong binary. |
| 32720 | S/Implementation | S/Implementation: XSS qua URL parser/host header. |
| 36363 | không khớp | **D/Forensics + Connection Security / Network Implementations (nhóm chọn hai nhãn)**: đọc PCAP để tìm chuỗi TCP SYN rồi phát lại gói để mở backdoor. Bài ngắn/tiếng Pháp, không có căn cứ gán Component Reverse Engineering. |
| 33138 | không khớp | **Không thấy KU CSEC2017 phù hợp**: tự động giải 1.000 phép tính; nhắc `eval()` nguy hiểm nhưng không khai thác. |
| 32521 | không khớp | **D/Forensics (quy ước nhóm cho steganography) + kỹ năng CTF bổ sung: OSINT**. Tìm tên qua tra cứu ngược ảnh, tìm tài khoản và tweet đã xóa bằng Wayback Machine; flag **ẩn trong cách biểu diễn Unicode của tweet**, không phải trong ảnh. |
| 34483 | S/Implementation; Y/Control | Hai nhãn phù hợp: khai thác binary và bypass/đoán ASLR. |
| 34873 | D/Crypto | D/Crypto: giải XOR để khôi phục bản rõ. |
| 34143 | C/Reverse | **Loại/đợi toàn văn**: chỉ một câu “Pwn (ret2win) ... ghidra” và hai liên kết; khớp `Ghidra` nhưng thiếu bước giải. |
| 37943 | D/Crypto | **Nhóm đã chốt bốn KU:** D/Crypto + D/Cryptanalysis (từ `msg_id XOR encmsgid` suy ra khóa XOR), S/Implementation + Y/Access (endpoint `/staff/supply/:fn` kiểm tra file của người đăng nhập nhưng trả về file theo tên do yêu cầu cung cấp, đọc được file người khác). Máy v0 chỉ khớp D/Crypto. |
| 36860 | D/Crypto | D/Crypto: dùng công cụ RSA giải ciphertext. |
| 37109 | C/Reverse | C/Reverse: phân tích chương trình bằng Ghidra. |
| 36772 | không khớp | **S/Implementation (quy ước mở rộng của nhóm cho web content discovery)**: gợi ý trong `robots.txt` dẫn đến `tobors.txt`, lấy danh sách đường dẫn rồi crawl các trang để tìm flag. Đây là khám phá endpoint/tài nguyên web chưa được liệt kê, **không chứng minh có lỗi mã nguồn hay tấn công giao thức mạng**; không thêm KU Network Services/Defense chỉ vì dùng HTTP. |
| 38362 | C/Reverse | C/Reverse: đọc binary bằng Ghidra và đảo phép XOR/check đầu vào. |
| 37851 | không khớp | S/Implementation; Y/Access? MongoDB injection vượt đăng nhập và tìm danh sách người dùng. Tiếng Nhật. |
| 36671 | không khớp | **Không thấy KU phù hợp**: giải trò chơi cờ và ghép chuỗi nước đi. |
| 36077 | S/Implementation; C/Reverse | **Nhóm đã chốt hai KU: S/Implementation + C/Reverse**. Bài hiển thị mã giả `main`, `getFeedback`, `win` trích từ Ghidra rồi giải thích kích thước `read`, canary và ret2csu để khai thác tràn bộ đệm; không chỉ liệt kê công cụ. |
| 37383 | không khớp | **KA/KU CSEC2017: chưa có nhãn phù hợp; kỹ năng CTF bổ sung: OSINT**. Tìm hồ sơ mạng xã hội và xác định nhà hàng từ thông tin công khai. Đây là quy tắc bổ sung của nhóm, không phải KU thứ 56. |
| 36827 | không khớp | D/Crypto **theo quy ước mở rộng của nhóm**: đảo phép mã hóa base26 từ mã nguồn để lấy flag. |
| 39633 | D/Crypto | D/Crypto; D/Cryptanalysis: khai thác điểm yếu RSA để phục hồi khóa và giải mã kho bí mật. |
| 40243 | không khớp | S/Implementation; Y/Control?: khai thác lỗi QEMU, truy cập OOB và ROP để thoát VM. |
| 38392 | không khớp | D/Forensics?: trích phụ đề/font từ tệp MKV để lấy flag. |
| 39032 | không khớp | **D/Forensics (theo quy ước nhóm)**: mở PCAP bằng Wireshark, tìm flag và mật khẩu trong frame 6 như chứng cứ mạng; không có bước phòng vệ mạng. |
| 39074 | không khớp | D/Cryptanalysis? / Secure Communication Protocols?: tóm tắt lỗi BB84 và dẫn đến write-up ngoài; **đợi toàn văn** trước khi chốt nhãn. |
| 38974 | D/Crypto | D/Crypto **theo quy ước mở rộng của nhóm**: giải mã “base727” để lấy flag; không mô tả đây là thuật toán mật mã an toàn. |
| 38701 | không khớp | **S/Implementation + Y/Access (nhóm đã chốt hai nhãn)**: đọc mã ứng dụng web, xóa cookie `iso` để vượt quy tắc chặn theo quốc gia và lấy flag. Lỗi xử lý cookie thuộc Implementation; vượt quy tắc truy cập thuộc System Access. |
| 38926 | D/Crypto | D/Crypto: khôi phục tham số giải mã từ chương trình/log. |
| 39398 | S/Implementation | S/Implementation: SQL injection dẫn tới use-after-free và ghi bộ nhớ. |
| 38839 | D/Crypto | D/Crypto; D/Cryptanalysis?: thao tác đầu vào để dự đoán khối AES-ECB, cần quy ước việc khai thác chế độ ECB. |
| 40450 | không khớp | **S/Implementation + Y/Access + D/Integrity (nhóm đã chốt ba nhãn trọng tâm)**: JWT secret đoán được cho phép tạo token người khác; lỗi kiểm soát quyền khi bình luận ảnh riêng tư và cập nhật hồ sơ. Có bước `zsteg` trên ảnh lấy được nhưng nhóm không chọn Digital Forensics làm nhãn trọng tâm ở lượt này. |
| 39934 | không khớp | D/Forensics?: xem metadata EXIF và chọn khung hình để tìm flag. |
| 40444 | không khớp | D/Forensics: khôi phục ảnh màn hình từ `dwm.exe.dmp`. |
| 40481 | D/Crypto | **S/Implementation; Y/Access?** SSRF vào `/admin`; `ROT13`/`cipher` chỉ là tính năng ứng dụng, không phải cách lấy flag. |
| 40114 | không khớp | **D/Forensics + D/Crypto (nhóm đã chốt hai nhãn)**: lần theo email, shortcut và script như hiện vật số; giải Base64 trong script để lấy flag. `Cryptography` ở đây dùng quy ước CTF mở rộng (encoding), không gán Component Reverse Engineering chỉ vì đọc script. |
| 40451 | không khớp | S/Implementation; Y/Access?: bypass Nginx và template injection để thực thi lệnh. |
| 40285 | Y/Access | Y/Access; S/Implementation: lợi dụng shell expansion không trích dẫn và `ssh-keygen -D` để leo quyền. |
| 40065 | D/Crypto | D/Crypto; D/Cryptanalysis?: khóa Diffie–Hellman yếu do chọn `g=p-1`; cần quy ước phân biệt triển khai và phân tích mật mã. |
| 40007 | D/Crypto | D/Crypto; D/Cryptanalysis?: giải discrete log ma trận để tìm khóa AES. |
| 40448 | D/Crypto; D/Cryptanalysis | Cả hai hợp lý: khai thác mã thay thế từng ký tự, phân tích tần suất. |
| 41122 | S/Testing | **S/Implementation; Y/Access?** SQL injection và lỗi kiểm soát truy cập; `fuzzing` nằm trong câu “**No** ... **fuzzing** was involved”. Đây là **khớp sai rõ** do phủ định. |
| 40576 | không khớp | S/Implementation: SSRF đi qua lọc IP và dùng oracle để trích flag. |
| 40772 | không khớp | **C/Reverse (mức cơ bản, theo quy ước nhóm)**: chạy `strings` trên ELF rồi lọc theo mẫu flag bằng `grep`; đây là kiểm tra tĩnh binary, chưa phân tích assembly/luồng điều khiển. Máy v0 bỏ sót vì chưa nhận diện kiểu thao tác này. |
| 40728 | không khớp | D/Crypto **theo quy ước mở rộng** (giải nhiều lớp Base64) và D/Cryptanalysis? / D/Integrity? (phá hash NTLM bằng hashcat); phân biệt hai thao tác trong lý do gán nhãn. |
| 40589 | D/Crypto; D/Cryptanalysis | Cả hai hợp lý: chosen-plaintext phá AES tự chế với S-box va chạm. |
| 40699 | không khớp | D/Crypto **theo quy ước mở rộng của nhóm**: chuyển space/tab thành bit rồi giải thông điệp để lấy flag; chỉ là encoding, không phải thuật toán mã hóa bảo mật. |
| 40568 | không khớp | S/Implementation; Y/Access?: LFI qua `view_receipt` đọc `.lock` và file chứa flag. Tiếng Trung. |
| 40705 | D/Crypto | **C/Reverse + D/Crypto (nhóm đã chốt hai nhãn)**: đọc netlist Verilog và phân tích T-table/S-box AES để trích khóa rồi giải mã; máy bỏ sót nhãn reverse/hardware. Tiếng Nga. |
| 40591 | D/Crypto | D/Crypto; D/Cryptanalysis?: dùng oracle trên RSA để phục hồi khóa AES. |
| 40730 | D/Crypto | D/Crypto; D/Cryptanalysis?: giải Beaufort bằng known plaintext và phân tích mã thay thế. |

## Chỉ gửi người dùng các ca cần quyết định

1. **Dữ liệu chưa phải lời giải đủ bước:** `28981`, `32341`, `34143`, `39074`. Tạm không lấy làm bằng chứng kiểm định nhãn/từ khóa.
2. **Sai rõ do chỉ khớp chữ, bỏ qua ngữ cảnh:** `27550` (`RSA` trong khóa thu hồi), `29668` (`decrypt` là mở ghi chú sau điều tra), `40481` (`cipher` là tính năng ROT13; lời giải là SSRF), `41122` (`no fuzzing`).
3. **Không khớp dù lời giải có chủ đề:** `28467`, `31120`, `33725`, `37851`, `38392`, `39032`, `40243`, `40444`, `40450`, `40451`, `40568`, `40576`; xem thêm các dòng có dấu `?` trước khi sửa từ điển.
4. **Cần thống nhất ranh giới KU, không tự thêm từ khóa theo tag:** `40705` (AES + reverse engineering). **Các quy ước do người dùng chọn:** (a) đọc PCAP/Wireshark để thu hồi bằng chứng, ví dụ `39032`, gán *Data Security → Digital Forensics* (network forensics); (b) bài lấy flag bằng giải Base64/hex/đổi cơ số hoặc biểu diễn bit được phép gán *Data Security → Cryptography* **theo nghĩa giáo dục CTF mở rộng**, dù encoding không đồng nghĩa encryption theo nghĩa mật mã kỹ thuật; (c) tìm thông tin từ nguồn công khai, kể cả geolocation qua ảnh khi có bước tìm nguồn/đối chiếu vị trí, được gán **kỹ năng CTF bổ sung: OSINT**, để riêng ngoài 8 KA/55 KU CSEC2017 (ví dụ `37383`); (d) giải thông điệp giấu trong hiện vật số (`32521`, Unicode trong tweet) có thể gán *Data Security → Digital Forensics*; tra lịch sử bản ghi DNS công khai để phục dựng IP cũ (`29343`) cũng được nhóm gán *Digital Forensics* **theo quy ước mở rộng**, đồng thời giữ nhãn OSINT; (e) kiểm tra tĩnh binary với `strings`/`grep` để lấy flag (`40772`) được xếp *Component Security → Component Reverse Engineering* **mức cơ bản**, không nói bài đã dịch ngược assembly hoặc phân tích luồng; (f) khám phá tài nguyên/đường dẫn web bằng gợi ý `robots.txt` rồi crawl endpoint (`36772`) được xếp *Software Security → Implementation* **theo nghĩa web content discovery mở rộng**, không suy diễn rằng đã chứng minh lỗi triển khai hay tấn công giao thức mạng. Cần nêu rõ (d), (f) là **quy ước gán nhãn của nhóm**, không đồng nhất với định nghĩa KU gốc của CSEC2017; tránh gọi DNS history là tệp DNS hoặc PCAP. Không phải mọi bài nhắc PCAP, Base64, DNS, `strings`, HTTP hoặc mạng xã hội đều tự động nhận nhãn: cần xem thao tác trong lời giải. Nếu bài ngoài phạm vi KU, để *không nhãn KA/KU* là lựa chọn hợp lệ.

## Bước kế tiếp

Cho người dùng chọn quy tắc ở mục 4 và kiểm tra lại **một vài ca khó**, không cần đọc toàn bộ mẫu ngay. Sau đó một người khác gán nhãn độc lập (không xem bảng này/dự đoán máy), đối chiếu bất đồng và mới cân nhắc từ điển v1. Không sửa từ điển dựa trên chính mẫu rồi báo độ chính xác trên cùng mẫu; cần giữ mẫu kiểm tra riêng.

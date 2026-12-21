# V4 thử nghiệm — đối chiếu in-sample trên 100 case G2 (tập phát triển)

**CẢNH BÁO:** Đây là kết quả **in-sample trên tập phát triển**, không phải kiểm định chính thức, không phải kết quả của một mẫu mới, và **không thay thế v3**. Tập 100 case G2 đã khóa (`g2_assisted_100_locked.csv`) đã được dùng để chẩn đoán lỗi và điều chỉnh quy tắc v4; vì vậy các chỉ số dưới đây chỉ có giá trị mô tả mức khớp trên chính tập đã dùng để phát triển. Không đưa các số này vào báo cáo/slide/demo như kết quả chính thức, không suy rộng cho 7.744 bài và không kết luận xu hướng 2012–2020 so với 2021–2026.

## 1. Thiết lập

- Nhãn đối chiếu: `final_KA`, `final_KU`, `final_text_quality`, `final_osint_signal` trong phiếu G2 đã khóa (assisted review, 20/12/2026; SHA-256 `bca873e874063819c71dbfe175b2e656ef6be8ed26302f96fb0c551a7ae14f0d`).
- Phiên bản đối chiếu: `team_rules_v4_experimental_2026-12-20b` (mã `dataset_new/classify_all_v4_experimental.py`).
- Cùng đơn vị so sánh với báo cáo G2 của v3: tập KU/KA cấp bài (đa nhãn), chuẩn hóa chữ hoa/thường và khoảng trắng; TP = cùng gán, FP = v4 gán thêm, FN = nhãn người rà chốt có nhưng v4 bỏ sót.
- Tệp từng case: [`g2_v4_insample_comparison.csv`](g2_v4_insample_comparison.csv) (chỉ metadata + nhãn, không có toàn văn).

## 2. Kết quả in-sample (chỉ để chẩn đoán phát triển)

| Tập so sánh | n | Khớp đúng tập KU | Khớp đúng tập KA | TP / FP / FN | Micro Precision | Micro Recall | Micro F1 | OSINT signal đồng thuận |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Tất cả 100 case | 100 | **96 (96,0%)** | 97 (97,0%) | **136 / 3 / 1** | **0,978** | **0,993** | **0,986** | 100/100 |
| Chỉ 83 case `full_enough` | 83 | **80 (96,4%)** | 81 (97,6%) | **128 / 2 / 1** | **0,985** | **0,992** | **0,988** | 83/83 |

Chất lượng văn bản (nhãn đã khóa): 83 `full_enough`, 8 `summary_or_link`, 7 `unclear`, 2 `unreadable_or_blocked`.

Để tham chiếu nội bộ, v3 hiện hành đạt 27/100 (27,0%) khớp đúng tập KU trên cùng phiếu khóa trong đối chiếu thăm dò assisted review (`g2_assisted_100_summary.md`). **Không diễn giải khoảng cách này như bằng chứng v4 tốt hơn trên dữ liệu mới**: v4 được điều chỉnh trực tiếp sau khi xem 100 case này, nên 96/100 là kết quả in-sample.

## 3. Bốn sai khác còn lại trên tập phát triển

| Case | ID | Chất lượng | Nhãn người rà chốt | V4 dự đoán | Sai khác | Ghi chú |
|---:|---|---|---|---|---|---|
| 05 | `25752` | `unclear` | (trống) | `Implementation` | FP `Implementation` | Văn bản chỉ là đoạn tóm tắt ngắn có nhắc "ROP chain"; người rà để trống vì chất lượng `unclear`. Không thêm luật riêng cho trường hợp này. |
| 25 | `27052` | `full_enough` | `Data Integrity and Authentication; Implementation` | thêm `System Access` | FP `System Access` | Bài có cụm "login bypass problem" nên luật bắt thêm System Access; đây là giới hạn của luật dựa trên cụm từ và không được vặn riêng cho một case. |
| 77 | `36883` | `full_enough` | `Cryptanalysis` | thêm `Cryptography` | FP `Cryptography` | Bài có mã RSA và từ `decrypt` nên tín hiệu Cryptography mạnh vẫn giữ; ranh giới Cryptography/Cryptanalysis trong trường hợp này chưa tách được bằng luật hiện tại. |
| 78 | `26517` | `full_enough` | `Access Control; Implementation; System Access; Social Engineering` | thiếu `Access Control` | FN `Access Control` | Văn bản giống hệt case 70 (`26520`) nhưng nhãn người rà của case 70 không có Access Control; v4 khớp đúng case 70. Không thể tách hai văn bản giống nhau bằng luật văn bản. |

## 4. Các nhóm thay đổi chính của v4 so với v3

- **Giữ nguyên schema:** 8 KA/55 KU; OSINT vẫn gộp vào Human Security / Social Engineering + `osint_signal` (không tạo KU thứ 56); không gán nhãn từ dữ liệu người rà hay nhãn lịch sử ngoài quy tắc.
- **OSINT:** yêu cầu từ khóa nguồn công khai + hành động tra cứu trong cửa sổ ngắn; bỏ các cụm tìm kiếm kỹ thuật chung (`google search`, `search engine`); với Twitter/GitHub yêu cầu ngữ cảnh tài khoản/hồ sơ/repo/bài đăng; loại tra cứu thất bại và lời tự quảng bá cuối bài.
- **Implementation:** bổ sung luật cho web/pwn/content discovery (ví dụ SQLi/SSTI/deserialization/command injection đã có, thêm bắt gói tin, header spoof, hidden/secret option, bypass restriction, HTTP desync, eval/blacklist, ROP/GOT/pop_rdi/cyclic/leak_libc, shellcode/shellcraft, out-of-bounds read/write, lỗi `fgets`/newline, logic "always return true", CSP/iframe/baseURI, tệp nguồn web rõ ràng); siết `v4_web_content_discovery` để không bắt mọi câu "source code ... found", sửa biên từ `sqli` để không khớp `SQLite`, và giữ bộ lọc trang HTML rỗng.
- **System Access / Access Control:** thêm ngữ cảnh token/credential/root/SGID/SUID/quyền bị blacklist, `getfacl`/ACL/file permission; bỏ `sudo` đơn lẻ vì xuất hiện rất nhiều như lệnh chạy công cụ; restricted shell/hydra/brute form vẫn có ngữ cảnh.
- **Component Reverse Engineering:** thêm luật `v4_binary_structure_table` nhận diện phân tích cấu trúc binary (bảng symbol/gadget/struct/field/function kèm địa chỉ/offset/instruction, hoặc cụm gadget trong binary) để không phụ thuộc hoàn toàn vào tên tool như Ghidra/IDA/objdump.
- **System Control / System Thinking / Information Storage Security:** thêm ngữ cảnh exploit chain (GOT/malloc_hook/one_gadget), stack pivot (`v4_stack_pivot_context`: cụm `stack pivot`/`pivot stack` hoặc gadget `mov rsp, <reg>; ret`), sandbox/syscall filter (Qiling/seccomp/allowed_syscalls), chuỗi dịch vụ cross-mounted/cross-service, và mã hóa lưu trữ (ZFS/dataset/disk/filesystem gắn encryption/key object/passphrase); bỏ nhánh "encrypted block" chung chung.
- **Cryptography / Cryptanalysis:** loại từ khóa thô quá nhiễu (`cipher`, `cryptography`, `disassembler`) và thay bằng luật ngữ cảnh (base64/hex/ROT13/Caesar, cipher + decode/encrypt, `cryptography` + hành động, Sage `EllipticCurve`/`lift_x`/generator point); thêm luật cryptanalysis cho seed/passphrase space nhỏ, oracle, brute-force khóa/mật khẩu có ngữ cảnh mã hóa; giữ tín hiệu `AES/RSA/decrypt` mạnh khi có hành động mã hóa.
- **Data Integrity and Authentication:** chỉ giữ chữ ký/JWT/cookie/hash collision, MD5/SHA/NTLM/bcrypt cracking rõ ràng, `crackstation`; bỏ nhắc John/Hashcat đơn lẻ và cụm "MD5 hash" chung chung.
- **Digital Forensics:** thêm lịch sử lệnh được đọc trực tiếp (`.mysql_history`/history file), giữ PCAP/artifact_forensics, QR/GIF/EXIF/metadata và ảnh chụp bị lộ/rò rỉ; bỏ `frames?`/`screenshot` chung chung và `filesystem` khỏi luật disk để tránh dương tính giả; giữ quy ước CTF: giải nén tệp lưu trữ/đọc PCAP để lấy flag là Digital Forensics.
- **Connection / Organizational:** siết `conn_traffic_analysis` (không bắt câu "detected unusual network traffic" trong đề), bỏ `tunnel` khỏi Network Services, bỏ `lambda` trần khỏi Distributed Systems Architecture, yêu cầu `org_admin_hardening` gần đối tượng hệ thống; giữ các luật ngữ cảnh có hành động.

## 5. Giới hạn

- Đây là **in-sample trên tập phát triển**; không phải kiểm định chính thức, không thay thế v3 và không dùng để suy rộng cho 7.744 bài.
- 100 case G2 là mẫu nhỏ, nhãn assisted review và có một số khác biệt quy ước giữa các bài tương tự (ví dụ case 70/78 có cùng văn bản; case 77 chỉ gán Cryptanalysis dù có RSA/decrypt); v4 vẫn là hệ quy tắc thăm dò, không phải ground truth.
- Các điều chỉnh v4 cần một mẫu người rà riêng chưa dùng để phát triển quy tắc nếu muốn có đánh giá khách quan hơn.

## 6. Kiểm tra bổ sung trên 2 writeup BackdoorCTF pwn (ví dụ phát triển mới)

Hai writeup `Chron` và `muss` (BackdoorCTF pwn, lưu local ngoài repo, không chép toàn văn vào repo) được dùng làm **ví dụ phát triển mới** để kiểm tra các luật v4; đây không phải kết quả chính thức và không phải mẫu đánh giá chính thức.

- Chấm thủ công theo rubric nhóm: cả hai nên có `Implementation; Component Reverse Engineering; System Control`.
- Trước khi bổ sung luật mới: v3 bỏ trống `Chron` và thiếu `Implementation` ở `muss`; v4 ra `Implementation` cho `Chron` (thiếu `Component Reverse Engineering`, `System Control`) và đủ 3 KU cho `muss`.
- Đã bổ sung 2 luật tổng quát:
  - `v4_binary_structure_table` cho `Component Reverse Engineering`;
  - `v4_stack_pivot_context` cho `System Control`.
- Sau khi bổ sung: v4 ra đủ 3 KU cho cả `Chron` và `muss`; đối chiếu in-sample trên 100 case G2 vẫn giữ nguyên **96/100 (96,0%)** khớp đúng tập KU (các chỉ số TP/FP/FN và P/R/F1 không đổi).

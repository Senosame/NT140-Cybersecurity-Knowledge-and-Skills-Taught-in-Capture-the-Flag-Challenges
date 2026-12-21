# Hướng dẫn nhận diện 8 KA / 55 KU khi đọc write-up CTF

**Mục đích:** tài liệu giải thích **đặc điểm và ranh giới gán nhãn**, để người đọc không phải suy KU chỉ từ tên thử thách hoặc một từ khóa. Danh mục tên KA/KU lấy theo [CSEC2017](https://www.acm.org/binaries/content/assets/education/curricula-recommendations/csec2017.pdf), đúng cấu trúc 8 KA/55 KU trong [`keywords_team_pilot_v0.json`](keywords_team_pilot_v0.json); **định nghĩa gốc tham khảo** ở [`KA_KU_DEFINITIONS.md`](KA_KU_DEFINITIONS.md). **Các mô tả và ví dụ CTF dưới đây do nhóm diễn giải để rà bài**, không phải trích nguyên văn định nghĩa CSEC2017, không phải bộ 1.623 từ khóa chưa công bố của bài báo và chưa được kiểm định làm rubric chuẩn.

**KA** (Knowledge Area) là mảng kiến thức lớn; **KU** (Knowledge Unit) là đơn vị kiến thức nằm trong KA. Một bài có thể có **nhiều KU, kể cả từ các KA khác nhau**; KA được suy từ những KU có bằng chứng. Tên loại đề **Pwn/Web/Crypto/Rev/Forensics/Misc/OSINT không tự động là KU**. Từ v4 (21/12/2026), `OSINT` được gộp vào **Human Security / Social Engineering** (không tạo KU thứ 56); vẫn lưu `osint_signal` để truy vết.

## Cách gán nhãn cho một bài

1. Đọc **thao tác thực sự được dùng để đi tới flag**, không chỉ đề bài, danh sách công cụ, câu phủ định hay kỹ thuật tác giả nói đã thử nhưng bỏ qua.
2. Ghi **động từ + đối tượng + mục đích/kết quả**: “phân tích bộ nhớ để khôi phục tệp” có căn cứ hơn “bài có chữ memory”. Chỉ gán thêm KU nếu có **bằng chứng độc lập cho KU đó**.
3. Đánh dấu chất lượng tệp: **đủ để đọc**, **chỉ tóm tắt/liên kết**, **chỉ script nhưng có thể nhận kỹ thuật**, **không thể đọc**. Script có thể chứng minh kỹ thuật; thiếu lời giải bằng lời vẫn phải ghi chú và không tự suy ra nguyên nhân gốc ngoài những gì script cho thấy.
4. Nếu không đủ chứng cứ, để nhãn trống và ghi `cần xem lại`/`thiếu toàn văn`; **không ép 55 KU phải xuất hiện**. Nếu đủ nội dung nhưng không có KU phù hợp, ghi “không có KU được chứng minh” — khác với bài thiếu dữ liệu.
5. Quy ước **mở rộng CTF của nhóm**, cần ghi rõ khi dùng: đọc PCAP để tìm chứng cứ → Digital Forensics; giải Base64/hex/đổi cơ số để lấy flag → Cryptography *theo nghĩa CTF nhập môn*; khám phá đường dẫn/nội dung web để tìm flag → Implementation *theo nghĩa mở rộng*. Những trường hợp này **không mặc nhiên tương đương nghĩa kỹ thuật chặt của CSEC2017**.

Trong các bảng dưới, **“Cần thấy”** là dấu hiệu thao tác đủ hữu ích để người rà đi tìm bằng chứng, **không phải** điều kiện máy tự động hay danh sách từ khóa đầy đủ. **“Đừng suy từ”** là cảnh báo gán nhầm phổ biến.

## 1. Data Security — An toàn dữ liệu (8 KU)

**Trọng tâm KA:** bảo vệ, xác thực, khôi phục, phân tích hoặc giữ riêng tư cho **dữ liệu**; không phải cứ đọc được flag là Data Security.

| KU | Đặc điểm / cần thấy trong lời giải | Đừng suy từ |
|---|---|---|
| **Cryptography** | Dùng/hiểu phép mã hóa, giải mã, thuật toán, khóa hoặc chữ ký để xử lý dữ liệu. Quy ước CTF nhập môn của nhóm cho phép bài giải **encoding** lấy flag, nhưng phải chú thích là nghĩa mở rộng. | Chỉ thấy `XOR` trong bytecode tự giải mã, tên AES/RSA trong đề, hay `MD5` chỉ dùng để tra cứu. |
| **Digital Forensics** | Điều tra **hiện vật số**: PCAP, ảnh, metadata, bộ nhớ, ổ đĩa, log/tệp lưu trữ; trích xuất và đối chiếu dấu vết để tìm thông tin. | Chỉ đọc source/binary để tìm lỗi; chỉ có chữ “forensic” ở tên đề. Steganography cần xem thao tác phân tích hiện vật thật. |
| **Data Integrity and Authentication** | Kiểm tra/giả mạo **tính xác thực hoặc toàn vẹn của dữ liệu**: MAC, chữ ký, token ký, mật khẩu băm; ví dụ chứng minh JWT secret yếu rồi tạo token hợp lệ. | Mọi bài có hash, JWT được nhắc thoáng qua, hoặc chỉ đăng nhập thành công mà không phân tích xác thực dữ liệu. |
| **Access Control** | Quy tắc **ai được đọc/sửa tài nguyên nào**: ACL, vai trò, quyền trên đối tượng; chứng minh lỗi kiểm soát quyền ở cấp dữ liệu/tài nguyên. | Mọi lần lấy được flag hay shell; nếu trọng tâm là vượt bước đăng nhập/trở thành admin, cân nhắc System Access. |
| **Secure Communication Protocols** | Phân tích cơ chế bảo vệ **kênh giao tiếp**: TLS, chứng chỉ, xác minh đầu cuối, trao đổi khóa, IPsec; thao tác thực sự dựa trên cơ chế đó. | Chỉ gửi HTTP/HTTPS, dùng `curl` hoặc đọc lưu lượng PCAP mà không xét bảo vệ kênh. |
| **Cryptanalysis** | **Phá/suy yếu cơ chế mật mã**: khai thác nonce lộ/thiên lệch, tấn công known/chosen plaintext, giải bài toán khóa bằng đại số/LLL; khôi phục khóa hoặc bản rõ nhờ điểm yếu. | Chỉ gọi hàm giải mã với khóa đã biết, nhắc ECDSA hay giải Base64. |
| **Data Privacy** | Bảo vệ/khai thác việc lộ **thông tin riêng tư trong dữ liệu**: ẩn danh, tái nhận dạng, suy thông tin nhạy cảm từ tập dữ liệu. | Mọi bài đọc một tệp bí mật/flag; việc lộ flag không tự động là bài về privacy. |
| **Information Storage Security** | Bảo vệ dữ liệu **khi lưu trữ**: mã hóa ổ đĩa/CSDL, quản lý khóa lưu trữ, xóa an toàn, kiểm soát lưu trữ. | Đọc một file trên đĩa hoặc thấy `database` mà không có biện pháp an toàn lưu trữ. |

## 2. Software Security — An toàn phần mềm (7 KU)

**Trọng tâm KA:** nguyên tắc, thiết kế, triển khai, kiểm thử và duy trì **phần mềm an toàn**. Web/pwn thường gặp ở đây, nhưng không phải mọi bài Web/Pwn đều chỉ có một KU này.

| KU | Đặc điểm / cần thấy trong lời giải | Đừng suy từ |
|---|---|---|
| **Fundamental Principles** | Giải thích và vận dụng **nguyên tắc thiết kế bảo mật** như least privilege, kiểm tra đầy đủ, mặc định an toàn, phân tách trách nhiệm. | Chỉ xuất hiện khẩu hiệu “least privilege” trong phần đề. |
| **Design** | Phân tích quyết định **kiến trúc/luồng tin cậy** của ứng dụng, mô hình đe dọa, ranh giới tin cậy và thiết kế biện pháp. | Chỉ thấy sơ đồ ứng dụng hoặc một lỗi trong một dòng mã; lỗi code thường là Implementation. |
| **Implementation** | Tìm/khai thác lỗi **triển khai hoặc xử lý đầu vào**: SQLi/SSTI, tràn bộ đệm, use-after-free, format-string của Python, kiểm tra đầu vào sai, lỗi logic. Quy ước CTF mở rộng có thể bao gồm khai phá đường dẫn web để tìm flag, phải chú thích. | Thấy từ “web”, “pwn”, tên trình quét, hoặc lỗi được báo nhưng không được dùng trong lời giải. |
| **Analysis and Testing** | Thực sự thực hiện **kiểm thử/phân tích an ninh** phần mềm: fuzzing, phân tích tĩnh/động, viết và kiểm chứng test, so sánh hành vi đầu vào để tìm lỗi. | Chỉ nhắc Burp/GDB, hoặc văn bản nói **“no fuzzing”**; dùng công cụ để giải bài không luôn là KU kiểm thử. |
| **Deployment and Maintenance** | Bảo mật lúc **triển khai/vận hành/cập nhật**: cấu hình an toàn, bản vá, phiên bản phụ thuộc, quy trình bảo trì. | Một lệnh cài gói/khởi chạy ứng dụng; cần giải thích hệ quả an ninh của cấu hình/bản vá. |
| **Documentation** | Viết/đánh giá **tài liệu bảo mật** như hướng dẫn cài đặt an toàn, đặc tả bảo đảm hoặc quy trình hỗ trợ người dùng. | Bản thân write-up là tài liệu: **không gán KU này cho mọi write-up**. |
| **Ethics** | Quyết định có căn cứ về **trách nhiệm khi phát triển/kiểm thử/công bố** lỗi phần mềm, phối hợp công bố, quy tắc đạo đức nghề. | Chỉ có lời nhắc “for educational purposes” hoặc đề bài gắn nhãn ethical hacking. |

## 3. Component Security — An toàn thành phần (4 KU)

**Trọng tâm KA:** thành phần phần cứng/phần mềm ở mức cấu phần, thiết kế/nguồn cung/kiểm thử và **phân tích ngược**. Trong quy ước nhóm, đọc disassembly/bytecode/netlist để hiểu cơ chế giải bài là bằng chứng cho Component Reverse Engineering; không chỉ dựa vào tag `rev`.

| KU | Đặc điểm / cần thấy trong lời giải | Đừng suy từ |
|---|---|---|
| **Component Design** | Phân tích thiết kế **thành phần** bảo mật: chống can thiệp, PUF, phần cứng bảo mật, rò rỉ vật lý do thiết kế. | Chỉ có ELF/binary hoặc từ “component”. |
| **Component Procurement** | Nguồn gốc, lựa chọn và rủi ro **chuỗi cung ứng thành phần**, tính tin cậy của nhà cung cấp/firmware. | Chỉ tải thư viện/đính kèm từ GitHub. |
| **Component Testing** | Kiểm thử **một cấu phần** về tính đúng đắn/an toàn: kiểm tra mạch, firmware hoặc mô-đun với tiêu chí/bằng chứng cụ thể. | Mọi lần chạy thử exploit trên binary; thử khai thác thường không đủ để gọi là kiểm thử thành phần. |
| **Component Reverse Engineering** | Thực sự **dịch ngược, disassemble, decompile, theo dõi bytecode/assembly, netlist** để hiểu chương trình/cấu phần và rút kết luận giải bài. | Chỉ nêu tên Ghidra/IDA, tải ELF bằng pwntools, đọc source được cho sẵn, hay tiêu đề nói “reverse engineer” nhưng cách giải không làm. |

## 4. Connection Security — An toàn kết nối (8 KU)

**Trọng tâm KA:** môi trường, kiến trúc, giao thức và dịch vụ **kết nối** giữa các hệ thống. Không gán vì lời giải có URL, cổng TCP hay kết nối remote.

| KU | Đặc điểm / cần thấy trong lời giải | Đừng suy từ |
|---|---|---|
| **Physical Media** | Đặc tính/an toàn của **môi trường truyền vật lý** như radio, quang, cáp; phân tích tín hiệu hoặc nguy cơ thực tế. | Từ “payload”, “wire” trong mã, hay chỉ dùng mạng không dây. |
| **Physical Interfaces and Connectors** | Vai trò/rủi ro **đầu nối hoặc giao diện vật lý**: USB, serial, chân giao tiếp, chuẩn đầu nối. | Chỉ thấy từ USB trong tên file/đề hoặc tải tệp qua USB. |
| **Hardware Architecture** | Kiến trúc kết nối phần cứng/bus/firmware interface và hệ quả an ninh của cách các thành phần giao tiếp. | Mọi bài nhắc CPU/kiến trúc x86 mà không phân tích kiến trúc kết nối. |
| **Distributed Systems Architecture** | Cơ chế an toàn phát sinh do **nhiều nút/dịch vụ**: cloud, microservice, phân tán trạng thái/quyền tin cậy giữa các bên. | Một ứng dụng web đơn lẻ hoặc chỉ gọi API qua mạng. |
| **Network Architecture** | Cấu trúc mạng, phân đoạn, định tuyến, topology và ảnh hưởng tới truy cập/đường đi dữ liệu. | Chỉ thấy địa chỉ IP hoặc chạy port scan. |
| **Network Implementations** | Hoạt động/thiếu sót của **giao thức khi triển khai**: xử lý TCP, ARP, thứ tự gói, bắt tay, port knocking; ví dụ tái tạo chuỗi SYN là bước giải. | Chỉ bắt PCAP để đọc payload (có thể là Forensics), hoặc dùng TCP/HTTP như phương tiện tải flag. |
| **Network Services** | Cơ chế, cấu hình và lỗ hổng của **dịch vụ mạng** (DNS, SMTP, RPC...) khi bản thân dịch vụ là đối tượng phân tích. | Chỉ tra lịch sử DNS trên website công khai, hoặc máy chủ có DNS nhưng lời giải không phân tích dịch vụ. |
| **Network Defense** | Giám sát, phát hiện, lọc/phòng thủ lưu lượng: IDS, firewall, honeypot, traffic analysis **để đưa ra kết luận phòng thủ**. | Tên tệp `firewall`, đọc gói để lấy flag nhưng không xem cơ chế bảo vệ hay phát hiện. |

## 5. System Security — An toàn hệ thống (7 KU)

**Trọng tâm KA:** bảo vệ một hệ thống **trọn vẹn**: quyền truy cập, cấu hình/quản trị, cơ chế phòng thủ và vòng đời. Cần phân biệt “lỗi phần mềm đã khai thác” với “cơ chế kiểm soát quyền hệ thống bị vượt”.

| KU | Đặc điểm / cần thấy trong lời giải | Đừng suy từ |
|---|---|---|
| **System Thinking** | Xét hệ thống như một tổng thể: ranh giới tin cậy, phụ thuộc, đường lan truyền rủi ro và tương tác nhiều thành phần. | Một lời giải có vài bước nối tiếp nhưng không phân tích cấp hệ thống. |
| **System Management** | Quản trị cấu hình, cập nhật, giám sát và chính sách vận hành **hệ thống** với mục tiêu an ninh. | Chạy `ls`, cài package hay đổi tham số cho riêng một script. |
| **System Access** | Đăng nhập, định danh, phân quyền để **đi vào hệ thống hoặc đạt quyền mới**: bypass xác thực, leo thang đặc quyền, giả danh người dùng có chứng cứ. Có thể đồng thời với Implementation nếu có **hai bằng chứng riêng**. | Mọi lần nhận được shell/flag; chỉ thấy tên “admin” hay cookie mà không chứng minh bước vượt quyền. |
| **System Control** | Cơ chế kiểm soát/phòng thủ hệ thống: ASLR, sandbox, malware behavior, exploit chain nhiều bước; cần nêu **cơ chế hệ thống được khảo sát/vượt qua**. | Chỉ thấy từ “ransomware” trong kết quả tra cứu VirusTotal hoặc câu “get root” mà không phân tích cơ chế. |
| **System Retirement** | Kết thúc vòng đời hệ thống an toàn: hủy/sanitization, tháo bỏ dịch vụ, xử lý tài sản và dữ liệu còn sót. | Xóa file tạm sau khi giải CTF. |
| **System Testing** | Đánh giá/an toàn của **toàn hệ thống** bằng test/kiểm chứng có kế hoạch, khác test một hàm (Software) hay cấu phần (Component). | Chạy thử một exploit trên một dịch vụ mà không có kiểm thử cấp hệ thống. |
| **Common Systems Architecture** | Kiến trúc bảo mật của hệ thống phổ biến như VM, IoT, hệ nhúng, ICS/SCADA; chính **kiến trúc đó** quyết định bước giải. | Tên “VM” chỉ là máy dùng để chạy tool hoặc binary giả lập VM trong thử thách rev. |

## 6. Human Security — An toàn con người (7 KU)

**Trọng tâm KA:** danh tính, nhận thức, hành vi, khả năng sử dụng công cụ và rủi ro riêng tư **của con người**. Ít khớp từ khóa trong dữ liệu tự động không chứng minh chủ đề này không tồn tại.

| KU | Đặc điểm / cần thấy trong lời giải | Đừng suy từ |
|---|---|---|
| **Identity Management** | Quản lý vòng đời danh tính, phương thức xác thực như MFA/sinh trắc, liên kết tài khoản và nhà cung cấp định danh. | Mọi trang login; lỗi auth đơn lẻ thường xem System Access/Implementation trước. |
| **Social Engineering** | Thao túng **con người** qua phishing, giả mạo, pretext để lấy hành vi/thông tin. | Chuỗi email được đọc như hiện vật pháp y mà không có thao tác lừa người thật. |
| **Personal Compliance with Cybersecurity Rules/Policy/Ethical Norms** | Hành vi cá nhân tuân thủ hoặc vi phạm quy tắc bảo mật, với chính sách/chuẩn mực là trọng tâm. | Có câu nhắc “don't hack” hoặc tác giả làm theo luật chơi. |
| **Awareness and Understanding** | Nhận thức, hiểu biết rủi ro, giáo dục/hướng dẫn người dùng bảo vệ tài khoản và thiết bị. | Người giải học được một kỹ thuật; KU này nói về **nhận thức an ninh của người dùng**. |
| **Social and Behavioral Privacy** | Hệ quả riêng tư từ **hành vi/chia sẻ trên mạng xã hội**, mối liên hệ giữa ứng xử và lộ thông tin. | Chỉ tìm tài khoản/tweet công khai để lấy flag; có thể là OSINT nhưng chưa đủ là bài về privacy. |
| **Personal Data Privacy and Security** | Dữ liệu cá nhân, định danh, bảo vệ PII và rủi ro lộ danh tính. | Bất kỳ tên người dùng/email giả trong đề mà không phân tích dữ liệu cá nhân. |
| **Usable Security and Privacy** | Tính dễ dùng của cơ chế bảo mật/riêng tư và ảnh hưởng tới **quyết định của người sử dụng**. | Một giao diện web dễ dùng hoặc UX được nhắc thoáng qua. |

## 7. Organizational Security — An toàn tổ chức (9 KU)

**Trọng tâm KA:** rủi ro, chính sách, điều phối con người/công cụ và hoạt động **ở cấp tổ chức**. Không gán chỉ vì lời giải có công cụ nghiệp vụ hay nhắc doanh nghiệp.

| KU | Đặc điểm / cần thấy trong lời giải | Đừng suy từ |
|---|---|---|
| **Risk Management** | Nhận diện, đánh giá, ưu tiên và xử lý **rủi ro có bối cảnh tổ chức**; cân đối tác động/khả năng xảy ra/biện pháp. | Chỉ dùng từ “risk” trong mô tả lỗ hổng. |
| **Security Governance and Policy** | Cơ cấu quản trị, quy định/chính sách an ninh, trách nhiệm và tuân thủ ở cấp tổ chức. | Một điều kiện của đề CTF hoặc policy của website giả. |
| **Analytical Tools** | Công cụ **phân tích an ninh phục vụ quyết định/vận hành tổ chức**: SIEM, threat intelligence nhiều nguồn, correlation, phân loại cảnh báo. | Chỉ tra một hash trên VirusTotal để lấy tên malware; thao tác đó có thể được nhóm ghi OSINT riêng. |
| **Systems Administration** | Quản trị nhiều máy/dịch vụ, hardening và thay đổi cấu hình **theo hoạt động tổ chức**. | Chỉ có quyền root trong một container thử thách. |
| **Cybersecurity Planning** | Lập kế hoạch, ưu tiên năng lực và lộ trình bảo vệ an ninh mạng cho một đơn vị. | Chuẩn bị chiến lược khai thác một bài CTF. |
| **Business Continuity, Disaster Recovery, and Incident Management** | Duy trì/khôi phục dịch vụ và phối hợp xử lý **sự cố tổ chức**, bằng chứng về quy trình ứng phó/khôi phục. | Chỉ thấy log mã độc hoặc từ “incident” trong đề. |
| **Security Program Management** | Quản lý chương trình an ninh: mục tiêu, ngân sách, nhân sự, chỉ số và cải tiến liên tục. | Quản lý dự án/đội giải CTF. |
| **Personnel Security** | Tuyển dụng, phân quyền nhân sự, kiểm tra lý lịch, rủi ro insider và đào tạo liên quan đến nhân sự. | Tác giả nhắc một nhân vật “employee” trong câu chuyện đề. |
| **Security Operations** | Hoạt động SOC/triage cảnh báo, giám sát và điều phối ứng phó theo ca trực/quy trình. | Chỉ chạy công cụ quét lỗ hổng trên một bài. |

## 8. Societal Security — An toàn xã hội (5 KU)

**Trọng tâm KA:** hệ quả pháp lý, đạo đức, quyền riêng tư, chính sách và tội phạm ở **cấp xã hội**. Không lấy hành vi giả định trong cốt truyện CTF làm bằng chứng.

| KU | Đặc điểm / cần thấy trong lời giải | Đừng suy từ |
|---|---|---|
| **Cybercrime** | Bản chất/hoạt động của tội phạm mạng, gian lận, thị trường tội phạm và tác động xã hội là nội dung được phân tích. | Nhãn “criminal” hoặc mẫu malware chỉ làm bối cảnh cho flag. |
| **Cyber Law** | Phân tích **quy định pháp luật**, nghĩa vụ và ranh giới hợp pháp của hành vi công nghệ. | Chỉ có thông báo “hacking illegal” hoặc tên đạo luật trong đề. |
| **Cyber Ethics** | Lập luận đạo đức/nghĩa vụ xã hội của hành vi số, cân nhắc hậu quả và chuẩn mực nghề nghiệp. | Chỉ có chữ “ethical” hoặc lời nhắc lịch sự. |
| **Cyber Policy** | Chính sách an ninh mạng ở cấp **quốc gia/quốc tế**, quản trị công và tác động tới cộng đồng. | Chính sách của một ứng dụng/doanh nghiệp (có thể là Organizational Security). |
| **Privacy** | Quyền riêng tư của cá nhân/cộng đồng ở quy mô xã hội, giám sát và luật/quy tắc bảo vệ quyền riêng tư. | Chỉ trích xuất flag hoặc tên một cá nhân; có thể là Data Privacy/Human Security nếu bối cảnh khác. |

## OSINT và những ranh giới cần chú ý

**OSINT (gộp vào Human Security / Social Engineering từ v4):** thực sự **tra cứu nguồn công khai** (ảnh, bản đồ, bài đăng, lưu trữ web, lịch sử DNS, tra cứu hash trên dịch vụ công cộng...) để xác minh/suy ra manh mối. V4 ánh xạ tín hiệu này vào `Human Security → Social Engineering` (không tạo KU thứ 56) và lưu `osint_signal`; nếu bài đồng thời điều tra hiện vật PCAP/ảnh hoặc phân tích cơ chế mạng, gán thêm KU tương ứng khi có bằng chứng riêng.

| Dễ nhầm | Cách phân biệt khi rà bài |
|---|---|
| Cryptography vs Cryptanalysis | **Sử dụng/giải mã** bằng cơ chế/khóa đã có khác **phá cơ chế, suy khóa, khai thác nonce/lỗ hổng mật mã**. Có thể đa nhãn nếu cả hai quá trình được trình bày. |
| Digital Forensics vs Component Reverse Engineering | Đọc **dấu vết/hiện vật** để phục hồi thông tin khác với phân tích **lệnh/mã/cấu trúc chương trình** để suy hành vi. Một bài có thể làm cả hai. |
| Implementation vs System Access vs Access Control | Lỗi **code/logic ứng dụng**; hành vi **vượt đăng nhập/quyền hệ thống**; và **chính sách ai được thao tác tài nguyên nào** là ba trọng tâm khác nhau. Chỉ đa nhãn khi có chứng cứ cho từng trọng tâm. |
| Analysis and Testing vs dùng công cụ giải bài | Ghidra/Burp/GDB xuất hiện chưa đủ; phải có **hoạt động kiểm thử/phân tích an ninh** là một bước có ý nghĩa, không chỉ là tên tool hoặc thử lệnh đơn giản. |
| Network Implementations vs Digital Forensics | Phân tích **giao thức/trạng thái gói** để tái tạo hành vi khác với đọc **PCAP như hiện vật chứng cứ**. Có thể cùng xuất hiện. |
| Data Integrity and Authentication vs System Access | Tạo/kiểm chứng **token/chữ ký/MAC** khác với kết quả **đăng nhập/leo thang quyền**; JWT secret yếu được khai thác có thể có hai KU nếu cả hai được trình bày. |
| OSINT vs Analytical Tools/Forensics | Tra nguồn công khai để tìm đáp án được gộp vào **Human Security / Social Engineering** (không tự động là vận hành SIEM/threat intelligence cấp tổ chức hoặc điều tra hiện vật số). |
| CTF tag “rev/web/pwn/crypto/misc” vs KU | Tag mô tả **loại thử thách**, KU phải bám vào **thao tác giải thực tế**. Tên bài có thể cố ý đánh lạc hướng. |

## Khi dùng tài liệu này để nghiên cứu

- Danh mục tên chuẩn và **mô tả năng lực chính thức**: tra CSEC2017 ở nguồn trên hoặc bản dịch tham khảo có ghi nguồn tại [`KA_KU_DEFINITIONS.md`](KA_KU_DEFINITIONS.md); bảng này là **hướng dẫn thao tác của nhóm**, không thay thế văn bản gốc.
- [`audit/phuong_phap/keywords_reference.md`](audit/phuong_phap/keywords_reference.md) liệt kê **từ khóa v0 của nhóm**; từ khóa chỉ để tìm ứng viên, **không phải nhãn chuẩn**.
- [`audit/phuong_phap/pilot_method.md`](audit/phuong_phap/pilot_method.md) ghi rõ các quy ước CTF mở rộng và ca đã trao đổi. [`audit/kiem_dinh/g2_assisted_100_summary.md`](audit/kiem_dinh/g2_assisted_100_summary.md) là tóm tắt G2 100 case tập phát triển (assisted review, kết quả in-sample); tập mù mới 100 case có nhãn AI tham chiếu chưa qua người rà chốt tại [`audit/kiem_dinh/v4_blind_100/`](audit/kiem_dinh/v4_blind_100/).
- Nếu có bất đồng: mỗi người ghi KU và chứng cứ độc lập, sau đó thống nhất **lý do giữ/bỏ từng KU**, không ép mọi bài có một KA. Các ví dụ nhóm từng trao đổi **không phải** tập kiểm định chính thức; v1/v2 là sàng lọc tự động chưa kiểm định.

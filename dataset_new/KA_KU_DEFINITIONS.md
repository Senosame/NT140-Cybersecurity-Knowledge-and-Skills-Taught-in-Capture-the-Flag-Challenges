# Định nghĩa 8 Knowledge Areas / 55 Knowledge Units theo CSEC2017

**Nguồn chính thức:** Joint Task Force on Cybersecurity Education, *Cybersecurity Curricula 2017: Curriculum Guidelines for Post-Secondary Degree Programs in Cybersecurity* (CSEC2017), Version 1.0, 31/12/2017 — [PDF của ACM](https://www.acm.org/binaries/content/assets/education/curricula-recommendations/csec2017.pdf), truy cập 15/12/2026, các mục §4.1–§4.8.

**Lưu ý về bản dịch:** Đây là bản **tiếng Việt tham khảo** do nhóm biên soạn từ CSEC2017, không phải bản dịch chính thức. Mô tả cấp KA được dịch từ đoạn mở đầu mỗi mục §4.1–§4.8. Với từng KU, cột **Cơ sở** ghi:
- `Mô tả KU`: dịch/tóm sát câu mô tả KU trong bảng CSEC2017;
- `Topic`: CSEC2017 không có câu định nghĩa riêng ở cấp KU cho KU đó, nên định nghĩa được tổng hợp từ **các topic chính thức** của KU trong bảng CSEC2017. Đây không phải văn bản trích nguyên văn.

Tài liệu này chỉ để **tra định nghĩa**. Quy ước áp dụng khi đọc write-up CTF (ví dụ encoding → Cryptography; từ v4, OSINT được gộp vào Human Security / Social Engineering) nằm ở [`KA_KU_REVIEW_GUIDE.md`](KA_KU_REVIEW_GUIDE.md); danh mục từ khóa thử nghiệm của nhóm ở [`audit/phuong_phap/keywords_reference.md`](audit/phuong_phap/keywords_reference.md). `OSINT` **không phải** KU thứ 56.

## Tổng quan

| # | Knowledge Area | Tiếng Việt | Số KU |
|---|---|---|---:|
| 1 | Data Security | An toàn dữ liệu | 8 |
| 2 | Software Security | An toàn phần mềm | 7 |
| 3 | Component Security | An toàn thành phần | 4 |
| 4 | Connection Security | An toàn kết nối | 8 |
| 5 | System Security | An toàn hệ thống | 7 |
| 6 | Human Security | An toàn con người | 7 |
| 7 | Organizational Security | An toàn tổ chức | 9 |
| 8 | Societal Security | An toàn xã hội | 5 |
| | **Tổng** | | **55** |

---

## 1. Data Security — An toàn dữ liệu (8 KU)

> **Nguyên văn CSEC2017 §4.1:** “The Data Security knowledge area focuses on the protection of data at rest, during processing, and in transit. This knowledge area requires the application of mathematical and analytical algorithms to fully implement.”

**Tóm tắt:** Bảo vệ dữ liệu khi lưu trữ, trong quá trình xử lý và khi truyền đi; đòi hỏi áp dụng các thuật toán toán học và phân tích để hiện thực đầy đủ.

| KU | Định nghĩa / phạm vi (tiếng Việt) | Cơ sở |
|---|---|---|
| **Cryptography** | Nghiên cứu nguyên lý, thuật toán và kỹ thuật mật mã: mã hóa/giải mã, mật mã khóa đối xứng và bất đối xứng, hàm băm, chữ ký số, giao thức mật mã và nền tảng toán học liên quan. | Topic |
| **Digital Forensics** | Thu thập, bảo toàn, phân tích và trình bày bằng chứng số từ các hiện vật như đĩa, bộ nhớ, mạng và thiết bị di động; gồm công cụ, quy trình điều tra, xác thực bằng chứng, báo cáo và các vấn đề pháp lý. | Topic |
| **Data Integrity and Authentication** | Các cơ chế bảo đảm dữ liệu không bị thay đổi trái phép và xác thực nguồn gốc/người dùng: hàm băm, mã xác thực và chữ ký số, mật khẩu, token và xác thực đa yếu tố. | Topic |
| **Access Control** | Kiểm soát ai/cái gì được truy cập tài nguyên: các mô hình phân quyền (DAC, MAC, RBAC, ABAC…), chính sách, quản lý và thực thi quyền truy cập. | Topic |
| **Secure Communication Protocols** | Các giao thức bảo vệ truyền thông qua mạng: xác thực đầu cuối, mã hóa kênh, trao đổi khóa, chứng thư số/PKI, TLS/IPsec và các giao thức ứng dụng an toàn. | Topic |
| **Cryptanalysis** | Phân tích, suy yếu hoặc phá vỡ cơ chế mật mã (tấn công vét cạn, known/chosen plaintext, phân tích tần suất, điểm yếu nonce, tấn công lattice…) nhằm khôi phục khóa hoặc bản rõ. | Topic |
| **Data Privacy** | Bảo vệ quyền riêng tư của dữ liệu: nguyên lý riêng tư, ẩn danh/xóa định danh, kiểm soát thu thập–sử dụng–chia sẻ dữ liệu cá nhân/nhạy cảm và rủi ro tái nhận dạng. | Topic |
| **Information Storage Security** | Bảo vệ dữ liệu khi lưu trữ: mã hóa tệp/cơ sở dữ liệu/ổ đĩa, quản lý khóa, kiểm soát sao lưu–lưu trữ và xóa dữ liệu an toàn. | Topic |

## 2. Software Security — An toàn phần mềm (7 KU)

> **Nguyên văn CSEC2017 §4.2:** “The Software Security knowledge area focuses on the development and use of software that reliably preserves the security properties of the information and systems it protects. … The security of software depends on how well the requirements match the needs that the software is to address, how well the software is designed, implemented, tested, and deployed and maintained. The documentation is critical … and ethical considerations arise throughout the creation, deployment, use, and retirement of software.”

**Tóm tắt:** Phát triển và sử dụng phần mềm đáng tin cậy trong việc bảo toàn các thuộc tính an ninh của thông tin và hệ thống mà nó bảo vệ; bao trùm yêu cầu, thiết kế, triển khai, kiểm thử, triển khai–bảo trì, tài liệu và đạo đức trong toàn vòng đời phần mềm.

| KU | Định nghĩa / phạm vi (tiếng Việt) | Cơ sở |
|---|---|---|
| **Fundamental Principles** | Các nguyên tắc nền tảng chi phối cả thiết kế và triển khai phần mềm an toàn: nhóm nguyên tắc hạn chế quyền, nhóm nguyên tắc đơn giản và nhóm nguyên tắc phương pháp luận. | Mô tả KU |
| **Design** | Kỹ thuật lồng ghép các cân nhắc bảo mật vào toàn bộ quá trình thiết kế phần mềm: dẫn xuất và đặc tả yêu cầu bảo mật, lựa chọn ngôn ngữ, thiết kế kiến trúc và tính đến vòng đời phát triển an toàn. | Mô tả KU |
| **Implementation** | Kỹ thuật lồng ghép bảo mật vào triển khai phần mềm: kiểm tra biên và đầu vào, sử dụng API và tính năng bảo mật đúng cách, quản lý bộ nhớ–trạng thái–lỗi và ảnh hưởng của môi trường. | Mô tả KU |
| **Analysis and Testing** | Kiểm thử và phân tích nhằm xác nhận phần mềm đáp ứng các yêu cầu bảo mật đã nêu và chưa nêu (gồm độ bền vững): phân tích tĩnh/động, kiểm thử đơn vị, tích hợp và kiểm thử toàn hệ thống. | Mô tả KU |
| **Deployment and Maintenance** | Các cân nhắc bảo mật trong sử dụng, triển khai, bảo trì và gỡ bỏ phần mềm: cấu hình, vá lỗi và quản lý vòng đời lỗ hổng, kiểm tra môi trường, DevOps. | Mô tả KU |
| **Documentation** | Đưa thông tin về các cân nhắc bảo mật vào tài liệu cấu hình, sử dụng và bảo trì phần mềm: tài liệu cài đặt, hướng dẫn người dùng, tài liệu bảo đảm và tài liệu an ninh. | Mô tả KU |
| **Ethics** | Các vấn đề đạo đức trong toàn bộ vòng đời phần mềm: trách nhiệm nghề nghiệp, tác động xã hội, khía cạnh pháp lý và trách nhiệm/cách thức công bố lỗ hổng. | Mô tả KU |

## 3. Component Security — An toàn thành phần (4 KU)

> **Nguyên văn CSEC2017 §4.3:** “The Component Security knowledge area focuses on the design, procurement, testing, analysis and maintenance of components integrated into larger systems. … This knowledge area is primarily concerned with the security aspects of the design, fabrication, procurement, testing and analysis of components.”

**Tóm tắt:** An ninh của các thành phần được tích hợp vào hệ thống lớn hơn, tập trung vào thiết kế, chế tạo, thu mua, kiểm thử và phân tích thành phần; liên hệ chặt chẽ với Connection Security và System Security.

| KU | Định nghĩa / phạm vi (tiếng Việt) | Cơ sở |
|---|---|---|
| **Component Design** | Nguyên tắc và kỹ thuật thiết kế nhằm tăng bảo mật của thành phần, gồm bảo vệ hiện vật thiết kế khỏi hardware Trojan, ăn cắp sở hữu trí tuệ, dịch ngược, can thiệp và tấn công kênh phụ. | Mô tả KU |
| **Component Procurement** | Kỹ thuật bảo đảm an ninh của thành phần hệ thống được duy trì trong suốt quá trình thu mua: quản lý rủi ro chuỗi cung ứng, an ninh chuỗi cung ứng và thẩm định nhà cung cấp. | Mô tả KU |
| **Component Testing** | Kiểm thử đơn vị và các công cụ/kỹ thuật nhằm kiểm tra các thuộc tính bảo mật của một thành phần (vượt ra ngoài tính đúng đắn chức năng). | Mô tả KU |
| **Component Reverse Engineering** | Kỹ thuật khám phá thiết kế và chức năng của một thành phần khi chỉ có thông tin không đầy đủ, gồm dịch ngược thiết kế, phần cứng và phần mềm. | Mô tả KU |

## 4. Connection Security — An toàn kết nối (8 KU)

> **Nguyên văn CSEC2017 §4.4:** “The Connection Security knowledge area focuses on the security of the connections between components including both physical and logical connections. … Connections are how components interact.”

**Tóm tắt:** An ninh của các kết nối giữa các thành phần, cả kết nối vật lý lẫn logic; cùng với Component Security và System Security giải quyết an ninh khi kết nối và sử dụng thành phần trong hệ thống lớn hơn.

| KU | Định nghĩa / phạm vi (tiếng Việt) | Cơ sở |
|---|---|---|
| **Physical Media** | Tín hiệu và truyền dẫn vật lý: đặc tính của môi trường truyền (cáp đồng trục, cáp xoắn, cáp quang, không dây), mô hình chia sẻ, phát hiện xung đột và các công nghệ như Ethernet, Wi-Fi. | Mô tả KU |
| **Physical Interfaces and Connectors** | Đặc tính của đầu nối và giao diện vật lý: vật liệu, khả năng truyền dẫn tín hiệu, tiêu chuẩn và các loại đầu nối thông dụng. | Mô tả KU |
| **Hardware Architecture** | Ưu điểm và lỗ hổng tiềm ẩn của các kiến trúc phần cứng tiêu chuẩn: kiến trúc chuẩn, chuẩn giao diện phần cứng và các kiến trúc phổ biến (CPU, bo mạch chủ, Ethernet…). | Mô tả KU |
| **Distributed Systems Architecture** | Khái niệm tổng quát về hệ phân tán và cách các thành phần kết nối: kiến trúc, giao thức và phân lớp, đặc tính và lỗ hổng bảo mật của từng kiến trúc. | Mô tả KU |
| **Network Architecture** | Khái niệm nền tảng của mạng máy tính: nút/cạnh, topology, kiến trúc mạng phổ biến và mô hình phân lớp, làm cơ sở cho các KU chuyên sâu hơn. | Mô tả KU |
| **Network Implementations** | Các công nghệ cụ thể hiện thực hóa khái niệm mạng tổng quát; nhấn mạnh rằng lỗ hổng bị khai thác nằm ở hiện thực giao thức/sản phẩm. | Mô tả KU |
| **Network Services** | Các mô hình cung cấp kết nối/dịch vụ giữa nhà cung cấp dịch vụ và người dùng dịch vụ; gồm kiến trúc, giao thức, công nghệ và rủi ro của dịch vụ mạng. | Mô tả KU |
| **Network Defense** | Các khái niệm hiện hành về bảo vệ mạng: phát hiện, ngăn chặn và giảm thiểu tấn công mạng, giám sát lưu lượng và vận hành các cơ chế phòng thủ mạng. | Mô tả KU |

## 5. System Security — An toàn hệ thống (7 KU)

> **Nguyên văn CSEC2017 §4.5:** “The System Security knowledge area focuses on the security aspects of systems that are composed of components and connections, and use software. Understanding the security of a system requires viewing it not only as a set of components and connections, but also as a complete unit in and of itself. This requires a holistic view of the system.”

**Tóm tắt:** An ninh của hệ thống gồm các thành phần, kết nối và phần mềm; đòi hỏi nhìn hệ thống như một chỉnh thể hoàn chỉnh chứ không chỉ là tập hợp các thành phần và kết nối.

| KU | Định nghĩa / phạm vi (tiếng Việt) | Cơ sở |
|---|---|---|
| **System Thinking** | Xem hệ thống như một tổng thể thay vì chỉ các thành phần kết nối: khái niệm hệ thống, kỹ thuật hệ thống, yêu cầu, mô hình đe dọa và quản lý rủi ro toàn hệ thống. | Mô tả KU |
| **System Management** | Kỹ thuật lồng ghép các cân nhắc bảo mật vào suốt quá trình quản lý hệ thống: mô hình chính sách, tự động hóa, quản lý cấu hình và thay đổi. | Mô tả KU |
| **System Access** | Các cân nhắc bảo mật về kiểm soát truy cập hệ thống: nhận dạng thực thể, xác thực tới mức chi tiết mong muốn và các phương thức xác thực; trọng tâm là các yếu tố hệ thống. | Mô tả KU |
| **System Control** | Các cân nhắc bảo mật trong kiểm soát chính hệ thống: phát hiện, bù đắp, phòng thủ và ngăn chặn tấn công; bảo vệ tính toàn vẹn của các cơ chế kiểm soát. | Mô tả KU |
| **System Retirement** | Ảnh hưởng bảo mật khi cho hệ thống ngừng hoạt động hoặc thanh lý trước/hết vòng đời: ngừng vận hành, xử lý tài sản và dữ liệu còn lại. | Mô tả KU |
| **System Testing** | Kiểm thử hệ thống nhằm bảo đảm hệ thống đáp ứng yêu cầu bảo mật: xác thực yêu cầu, kiểm thử thành phần/tích hợp và phân biệt với kiểm thử đơn vị. | Mô tả KU |
| **Common Systems Architecture** | Áp dụng các chủ đề của KA cho những kiến trúc hệ thống phổ biến hoặc đang trở nên phổ biến: máy ảo/hypervisor, hệ điều khiển công nghiệp, IoT, hệ nhúng, hệ di động, hệ tự trị… | Mô tả KU |

## 6. Human Security — An toàn con người (7 KU)

> **Nguyên văn CSEC2017 §4.6:** “The Human Security knowledge area focuses on protecting individuals’ data and privacy in the context of organizations (i.e., as employees) and personal life, in addition to the study of human behavior as it relates to cybersecurity.”

**Tóm tắt:** Bảo vệ dữ liệu và quyền riêng tư của cá nhân trong bối cảnh tổ chức (với tư cách nhân viên) và đời sống cá nhân, đồng thời nghiên cứu hành vi con người liên quan tới an ninh mạng.

| KU | Định nghĩa / phạm vi (tiếng Việt) | Cơ sở |
|---|---|---|
| **Identity Management** | Quản lý danh tính và xác thực con người/thiết bị trong tổ chức: IAM, NAC, vai trò, xác thực đa phương thức, sinh trắc học, danh tính như dịch vụ (IDaaS), dịch vụ danh tính bên thứ ba, tấn công kiểm soát truy cập và biện pháp giảm thiểu. | Topic |
| **Social Engineering** | Các kiểu tấn công thao túng con người (phishing, spear phishing, vishing, giả danh, baiting…), tâm lý–hành vi khiến nạn nhân mắc lừa, giao diện đánh lừa người dùng, cách phát hiện và giảm thiểu. | Topic |
| **Personal Compliance with Cybersecurity Rules/Policy/Ethical Norms** | Hành vi cá nhân tuân thủ hoặc vi phạm quy tắc/chính sách/chuẩn mực đạo đức an ninh mạng: lạm dụng hệ thống, trách nhiệm giải trình, thực thi quy tắc và ứng xử khi chưa rõ quy trình. | Topic |
| **Awareness and Understanding** | Nhận thức và hiểu biết về an ninh mạng của người dùng: cảm nhận và truyền thông rủi ro, vệ sinh an ninh mạng cá nhân, giáo dục người dùng và nhận biết mối đe dọa. | Topic |
| **Social and Behavioral Privacy** | Quyền riêng tư gắn với tương tác xã hội và hành vi: lý thuyết riêng tư xã hội, hành vi chia sẻ trên mạng xã hội, kiểm soát đối tượng tiếp cận và ranh giới cá nhân–công việc. | Topic |
| **Personal Data Privacy and Security** | Bảo vệ dữ liệu cá nhân, đặc biệt dữ liệu nhạy cảm/PII: thu thập, sử dụng, chia sẻ, suy luận dữ liệu nhạy cảm, theo dõi cá nhân, dấu chân số và biện pháp bảo vệ. | Topic |
| **Usable Security and Privacy** | Tính khả dụng của bảo mật và quyền riêng tư: trải nghiệm người dùng, đánh đổi giữa khả dụng và an toàn, yếu tố con người, nhận thức chính sách và hướng dẫn thiết kế dễ dùng an toàn. | Topic |

## 7. Organizational Security — An toàn tổ chức (9 KU)

> **Nguyên văn CSEC2017 §4.7:** “The Organizational Security knowledge area focuses on protecting organizations from cybersecurity threats and managing risk to support the successful accomplishment of the organization’s mission. Organizations have responsibility to meet the needs of many constituencies and those needs must inform each of these knowledge units.”

**Tóm tắt:** Bảo vệ tổ chức khỏi các mối đe dọa an ninh mạng và quản lý rủi ro để hỗ trợ hoàn thành sứ mệnh của tổ chức; đáp ứng nhu cầu của nhiều bên liên quan.

| KU | Định nghĩa / phạm vi (tiếng Việt) | Cơ sở |
|---|---|---|
| **Risk Management** | Nhận diện, đánh giá, đo lường và kiểm soát rủi ro đối với tài sản thông tin của tổ chức: nhận diện tài sản và mối đe dọa, phân tích rủi ro, mô hình đánh giá, chiến lược ứng phó (tránh, giảm, chuyển giao, chấp nhận) và rủi ro nội bộ. | Mô tả KU |
| **Security Governance and Policy** | Quản trị và chính sách an ninh tổ chức: trách nhiệm của lãnh đạo cấp cao, chu trình xây dựng–triển khai–duy trì chính sách bảo mật, tuân thủ pháp luật/chuẩn mực và bối cảnh tổ chức. | Mô tả KU |
| **Analytical Tools** | Bộ công cụ và kỹ thuật phân tích dữ liệu an ninh nhằm nhận diện, ngăn chặn, chuyển hướng và ứng phó tấn công mạng: đo lường hiệu quả, phân tích dữ liệu, tình báo an ninh và giám sát thời gian thực. | Mô tả KU |
| **Systems Administration** | Quản trị hạ tầng kỹ thuật của tổ chức: cấu hình, vận hành, bảo trì và xử lý sự cố hệ điều hành/máy chủ, cloud, hệ thống vật lý–mạng, tăng cường bảo mật (hardening) và bảo đảm tính sẵn sàng. | Mô tả KU |
| **Cybersecurity Planning** | Lập kế hoạch an ninh mạng cho tổ chức: hoạch định chiến lược (phân tích SWOT, mục tiêu dài hạn, KPI, ngân sách) và quản lý ở cấp chiến lược–vận hành–chiến thuật. | Topic |
| **Business Continuity, Disaster Recovery, and Incident Management** | Bảo đảm tổ chức duy trì hoạt động và phục hồi sau sự cố: lập kế hoạch liên tục kinh doanh (BC), khắc phục thảm họa (DR), ứng phó sự cố (IR), ứng phó khẩn cấp và sao lưu–phục hồi. | Mô tả KU |
| **Security Program Management** | Quản lý chương trình an ninh của tổ chức: quản lý dự án, quản lý nguồn lực, số đo an ninh (security metrics), bảo đảm/kiểm soát chất lượng và cải tiến liên tục. | Topic |
| **Personnel Security** | Quản lý rủi ro con người trong tổ chức: nhận thức–đào tạo–giáo dục an ninh, tuyển dụng và kiểm tra lý lịch, chấm dứt hợp đồng, bảo mật bên thứ ba, rà soát định kỳ và bảo vệ thông tin cá nhân của nhân viên. | Topic |
| **Security Operations** | Vận hành an ninh hằng ngày của tổ chức: hội tụ an ninh vật lý–mạng, trung tâm vận hành an ninh toàn cầu (GSOC), giám sát–phối hợp–ứng phó và quy trình vận hành. | Topic |

## 8. Societal Security — An toàn xã hội (5 KU)

> **Nguyên văn CSEC2017 §4.8:** “The Societal Security knowledge area focuses on aspects of cybersecurity that broadly impact society as a whole for better or for worse. Cybercrime, law, ethics, policy, privacy and their relation to each other are the key concepts of this knowledge area.”

**Tóm tắt:** Các khía cạnh an ninh mạng tác động rộng đến xã hội theo cả hai chiều tốt và xấu; các khái niệm trọng tâm là tội phạm mạng, pháp luật, đạo đức, chính sách và quyền riêng tư cùng mối quan hệ giữa chúng.

| KU | Định nghĩa / phạm vi (tiếng Việt) | Cơ sở |
|---|---|---|
| **Cybercrime** | Hiểu phạm vi, chi phí và môi trường pháp lý của tội phạm mạng: hành vi phạm tội, khủng bố mạng, điều tra tội phạm mạng, kinh tế học tội phạm mạng và quyền sở hữu trí tuệ trực tuyến. | Mô tả KU |
| **Cyber Law** | Môi trường pháp lý hiện hành đối với không gian mạng: luật quốc gia/quốc tế, thẩm quyền tài phán, quyền sở hữu trí tuệ, luật bảo mật dữ liệu, bằng chứng số, hợp đồng số và các công ước đa quốc gia. | Mô tả KU |
| **Cyber Ethics** | Lập luận và áp dụng các mô hình đạo đức vào tình huống an ninh mạng: đạo đức cá nhân/tổ chức, trách nhiệm nghề nghiệp và bộ quy tắc hành xử, công bằng/đa dạng, khung đạo đức và lý thuyết chuẩn mực. | Mô tả KU |
| **Cyber Policy** | Chính sách an ninh mạng ở cấp quốc gia/quốc tế: lợi ích quốc gia, chính sách và chiến lược mạng, an ninh quốc gia, chính sách liên bang, ngoại giao mạng, tác động toàn cầu và kinh tế. | Mô tả KU |
| **Privacy** | Quyền riêng tư ở cấp xã hội: định nghĩa và mục tiêu riêng tư, quyền riêng tư/quyền con người, đánh đổi giữa riêng tư và an ninh, pháp luật bảo vệ quyền riêng tư, công nghệ tăng cường quyền riêng tư và trách nhiệm khi xử lý dữ liệu cá nhân. | Mô tả KU |

## Ghi chú sử dụng

- **Không dùng định nghĩa ở đây để tự động gán nhãn:** đây là tài liệu tham chiếu của con người; quy trình G2 100 case mới (assisted review) nằm ở [`audit/kiem_dinh/g2_assisted_100_summary.md`](audit/kiem_dinh/g2_assisted_100_summary.md).
- **Phân biệt với tài liệu của nhóm:** [`KA_KU_REVIEW_GUIDE.md`](KA_KU_REVIEW_GUIDE.md) chứa ví dụ và dấu hiệu thao tác theo quy ước CTF của nhóm, đã ghi rõ các trường hợp mở rộng (encoding → Cryptography, web content discovery → Implementation) không phải định nghĩa gốc CSEC2017.
- **Tên và số lượng KU** khớp danh mục 8 KA/55 KU trong [`keywords_team_pilot_v0.json`](keywords_team_pilot_v0.json).

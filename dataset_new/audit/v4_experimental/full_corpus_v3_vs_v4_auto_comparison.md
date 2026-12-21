# V4 thử nghiệm — so sánh phân bố nhãn tự động v3 ↔ v4 trên toàn corpus

**CẢNH BÁO:** Bảng dưới đây chỉ mô tả **nhãn tự động** của hai bộ quy tắc trên hai corpus hiện có; toàn bộ 7.744 bài mới và 14.383 bài tái hiện **chưa có nhãn người rà cho riêng phép so sánh này**. Đây không phải độ đúng, không phải precision/recall/F1, không phải kết quả chính thức, không dùng để suy rộng hay kết luận xu hướng 2012–2020 so với 2021–2026. **V3 vẫn là phiên bản hiện hành**; v4 chỉ là thử nghiệm tách riêng.

## 1. Độ phủ tự động (có ≥1 KU gợi ý)

| Corpus | Phiên bản | Số bài | Có ≥1 KU | Tỷ lệ | Không KU | Tín hiệu OSINT |
|---|---|---:|---:|---:|---:|---:|
| Tập mới 2021–2026 | v3 hiện hành | 7.744 | 4.594 | 59,32% | 3.150 | 166 |
| Tập mới 2021–2026 | v4 thử nghiệm | 7.744 | 5.248 | 67,77% | 2.496 | 417 |
| Tập tái hiện 2012–2020 | v3 hiện hành | 14.383 | 7.492 | 52,09% | 6.891 | 159 |
| Tập tái hiện 2012–2020 | v4 thử nghiệm | 14.383 | 8.455 | 58,78% | 5.928 | 570 |

Các tỷ lệ trên là **độ phủ gợi ý nhãn**, không phải độ chính xác. Phần tăng chủ yếu đến từ các luật Implementation/Digital Forensics/System Access/System Control/Social Engineering mới và việc nới một số luật có ngữ cảnh; phần giảm đến từ việc siết các từ khóa thô quá nhiễu.

## 2. Thay đổi số bài theo KU trên tập mới 7.744 bài (đa nhãn, tự động)

Chỉ liệt kê các KU thay đổi nhiều nhất; số liệu đầy đủ có thể tái tạo bằng script v4.

| KU | v3 | v4 | Chênh lệch |
|---|---:|---:|---:|
| Implementation | 926 | 2.101 | +1.175 |
| Cryptography | 2.052 | 1.648 | −404 |
| Network Services | 280 | 13 | −267 |
| Digital Forensics | 678 | 935 | +257 |
| Data Integrity and Authentication | 348 | 103 | −245 |
| Social Engineering | 188 | 430 | +242 |
| System Access | 56 | 264 | +208 |
| System Control | 247 | 422 | +175 |
| Component Reverse Engineering | 1.039 | 1.212 | +173 |
| Cryptanalysis | 382 | 553 | +171 |
| Network Defense | 171 | 38 | −133 |
| Systems Administration | 170 | 39 | −131 |
| Analysis and Testing | 123 | 4 | −119 |
| Deployment and Maintenance | 71 | 2 | −69 |
| Access Control | 4 | 51 | +47 |
| Personal Data Privacy and Security | 18 | 0 | −18 |
| Information Storage Security | 1 | 8 | +7 |
| Network Implementations | 51 | 62 | +11 |
| Identity Management | 40 | 31 | −9 |
| Distributed Systems Architecture | 30 | 23 | −7 |

## 3. Thay đổi theo KA trên tập mới 7.744 bài (đa nhãn, tự động)

| KA | v3 | v4 | Chênh lệch |
|---|---:|---:|---:|
| Software Security | 1.106 | 2.104 | +998 |
| System Security | 349 | 716 | +367 |
| Human Security | 243 | 463 | +220 |
| Component Security | 1.043 | 1.215 | +172 |
| Data Security | 2.776 | 2.551 | −225 |
| Organizational Security | 180 | 49 | −131 |
| Connection Security | 479 | 142 | −337 |
| Societal Security | 1 | 1 | 0 |

## 4. Tập tái hiện 2012–2020 (14.383 bài) — tóm tắt thay đổi lớn

- Độ phủ tự động: 7.492 → 8.455 bài có ≥1 KU; OSINT 159 → 570.
- Các KU tăng mạnh: Implementation 1.812 → 3.804; System Control 568 → 1.007; Digital Forensics 1.577 → 2.009; Component Reverse Engineering 2.130 → 2.535; Social Engineering 172 → 576; System Access 84 → 480; Cryptanalysis 904 → 1.242; Access Control 3 → 112.
- Các KU giảm mạnh: Cryptography 3.855 → 3.212; Network Services 645 → 35; Data Integrity and Authentication 574 → 153; Systems Administration 386 → 98; Network Defense 339 → 85; Analysis and Testing 230 → 5; Deployment and Maintenance 229 → 13; Personal Data Privacy and Security 12 → 0.

Hướng thay đổi tương tự ở hai corpus là hệ quả cơ học của cùng bộ quy tắc v4, **không phải bằng chứng về xu hướng hay độ chính xác**. Muốn đánh giá v4 cần một mẫu người rà riêng chưa dùng để phát triển quy tắc.

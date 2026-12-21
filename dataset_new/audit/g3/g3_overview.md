# G3 — Attack–Defense: rà toàn bộ 34 bài (AI full review, 21/12/2026)

**Trạng thái:** đã rà **34/34** write-up Attack–Defense (14 sự kiện) theo rubric 8 KA/55 KU bằng **AI full review**; `review_status=ai_full_review_not_human_verified`, chưa qua người rà chốt. Không chép toàn văn vào repo. Chi tiết, bảng so sánh với Jeopardy và giới hạn: [`g3_full_review_summary.md`](g3_full_review_summary.md).

- Tổng: **34 bài / 14 sự kiện**; năm 2021–2026: 10/5/8/7/3/1; độ dài sạch min 216, trung vị 6.444, max 14.820 ký tự.
- Ngôn ngữ: 30 tiếng Anh, 3 tiếng Nga, 1 tiếng Trung.
- Chất lượng: **26 `full_enough`**, **7 `summary_or_link`**, **1 `script_only`**.
- Full review: **30/34 (88,2%)** có ≥1 KU; 4 bài không có KU vì chỉ có link/tóm tắt (`28950`, `29129`, `29130`, `38256`); trung bình **3,0 KU/bài có nhãn**.
- Attack/defense: `has_attack` có 29 / một phần 4 / không 1; `has_defense_or_patch` có 12 / một phần 3 / không 19 → **15/34 (44,1%)** có nội dung vá/fix/mitigation → `Deployment and Maintenance`.
- OSINT: 3/34 (`39633`, `40450`, `41122` — tra cứu `teams.json` công khai, gộp vào `Human Security / Social Engineering`).
- V4 tự động trên cùng 34 bài: 25/34 (73,53%) có ≥1 KU; chỉ khớp đúng tập KU với full review ở 7/34 bài, khớp KA ở 11/34; TP/FP/FN 35/16/55. Đây là chẩn đoán lỗi quy tắc, không phải kiểm định chính thức.

## KA/KU theo full review

**KA:** Software Security 23 (67,6%); Data Security 17 (50,0%); Component Security 10 (29,4%); System Security 9 (26,5%); Human Security 3 (8,8%); Connection/Organizational/Societal 0.

**KU nổi bật:** Implementation 22 (64,7%); Deployment and Maintenance 15 (44,1%); Cryptanalysis 11 (32,4%); Component Reverse Engineering 10 (29,4%); Access Control 7 (20,6%); Cryptography 6 (17,6%); System Access 6 (17,6%); Data Integrity and Authentication 5 (14,7%); System Control 3 (8,8%); Social Engineering 3 (8,8%).

## Khác biệt mô tả so với Jeopardy (tóm tắt)

So với **G2 100 case Jeopardy assisted review** (khác nguồn/nhãn, chỉ mô tả, không kiểm định thống kê):

- AD có mật độ KU cao hơn trong đợt rà này: 30/34 bài có ≥1 KU, trung bình 3,0 KU/bài có nhãn; Jeopardy G2: 88/100 có KU, trung bình 1,56 KU/bài có nhãn.
- **Deployment and Maintenance** xuất hiện ở 15/34 bài AD (44,1%) do có bản vá/fix/cấu hình/mitigation; G2 Jeopardy: 0/100 bài (v4 tự động trên 7.710 Jeopardy: 2 bài = 0,03%). Đây là khác biệt nổi bật: write-up AD thường mô tả cả tấn công và phòng thủ/vá.
- AD full review cao hơn ở Software Security (67,6% vs 47,0%), System Security (26,5% vs 16,0%), Component Security (29,4% vs 10,0%), Data Security (50,0% vs 37,0%); thấp hơn rõ ở Digital Forensics (2,9% vs 15,0%).
- Chất lượng: AD có 23,5% bài không `full_enough` (7 summary/link + 1 script_only) so với 17% ở G2 Jeopardy; AD có 3 bài tiếng Nga, 1 tiếng Trung.
- **Không kiểm định thống kê**, không suy rộng cho toàn bộ CTF; n=34 nhỏ, 4 bài không có KU, nhãn do AI rà chưa qua người rà chốt.

## Tệp

- [`g3_full_review_34.csv`](g3_full_review_34.csv): dữ liệu đầy đủ 34 bài (nhãn full review, tóm tắt, bằng chứng ngắn, attack/defense, nhãn v4 cũ).
- [`g3_qualitative_notes.csv`](g3_qualitative_notes.csv): 34/34 dòng tóm tắt/nhóm chủ đề/chất lượng/ghi chú.
- [`g3_full_review_summary.md`](g3_full_review_summary.md): báo cáo chi tiết và bảng so sánh với Jeopardy.
- [`g3_attack_defense_table.csv`](g3_attack_defense_table.csv): bảng v4 tự động gốc (giữ để đối chiếu).

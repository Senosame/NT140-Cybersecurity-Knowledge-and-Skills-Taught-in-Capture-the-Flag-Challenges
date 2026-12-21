# G1 — Kết quả thăm dò và slide

- [`g1_exploratory_v4.md`](g1_exploratory_v4.md) và [`g1_exploratory_v4.svg`](g1_exploratory_v4.svg): bảng, biểu đồ **theo năm sự kiện trong tập nhóm chọn**. Mẫu số/chất lượng đầu vào xem [`g1_yearly_overview_v4.csv`](g1_yearly_overview_v4.csv); đủ 8 KA/55 KU × 6 năm xem [`g1_yearly_labels_v4.csv`](g1_yearly_labels_v4.csv).
- [`g1_doi_chieu_mo_ta_bai_bao.md`](g1_doi_chieu_mo_ta_bai_bao.md) và [`g1_doi_chieu_mo_ta_bai_bao.svg`](g1_doi_chieu_mo_ta_bai_bao.svg): **hai khung đối chiếu mô tả** giữa bài báo và tập nhóm; không phải cùng phép đo, không dùng để suy tăng/giảm.

Đầu vào: [`manifest.csv`](../du_lieu/manifest.csv), [`priority_ids.csv`](../du_lieu/priority_ids.csv), [`v4_percentages.csv`](../phan_loai/v4_percentages.csv). Chạy lại từ gốc repo: `python -B dataset_new/build_g1_exploratory.py` và `python -B dataset_new/build_g1_paper_reference.py`. Nhãn v4 chưa được kiểm định chính thức; 2026 chưa trọn kỳ.

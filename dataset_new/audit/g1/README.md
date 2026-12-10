# G1 — Kết quả thăm dò và slide

- [`g1_exploratory_v1.md`](g1_exploratory_v1.md) và [`g1_exploratory_v1.svg`](g1_exploratory_v1.svg): bảng, biểu đồ **theo năm sự kiện trong tập nhóm chọn**. Mẫu số/chất lượng đầu vào xem [`g1_yearly_overview_v1.csv`](g1_yearly_overview_v1.csv); đủ 8 KA/55 KU × 6 năm xem [`g1_yearly_labels_v1.csv`](g1_yearly_labels_v1.csv).
- [`g1_doi_chieu_mo_ta_bai_bao.md`](g1_doi_chieu_mo_ta_bai_bao.md) và [`g1_doi_chieu_mo_ta_bai_bao.svg`](g1_doi_chieu_mo_ta_bai_bao.svg): **hai khung đối chiếu mô tả** giữa bài báo và tập nhóm; không phải cùng phép đo, không dùng để suy tăng/giảm.

Đầu vào: [`manifest.csv`](../du_lieu/manifest.csv), [`priority_ids.csv`](../du_lieu/priority_ids.csv), [`v1_percentages.csv`](../phan_loai/v1_percentages.csv). Chạy lại từ gốc repo: `python -B dataset_new/build_g1_exploratory.py` và `python -B dataset_new/build_g1_paper_reference.py`. Nhãn v1 chưa được kiểm định độc lập; 2026 chưa trọn kỳ.

[`ban_luu/g1_exploratory_v1_ban_cu.md`](ban_luu/g1_exploratory_v1_ban_cu.md) là bản sao cũ tìm thấy ở gốc `audit/` khi sắp xếp; giữ để tránh mất dữ liệu, **không dùng thay** file G1 được tạo lại ở thư mục này.

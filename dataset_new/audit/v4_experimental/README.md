# V4 thử nghiệm — tách riêng khỏi v3 chính thức

**Trạng thái (20/12/2026):** đây là **bản thử nghiệm tách riêng**, chưa được kiểm định chính thức và **không thay thế v3**. V3 vẫn là phiên bản hiện hành cho báo cáo/slide/demo; các tệp trong thư mục này chỉ phục vụ chẩn đoán và cải tiến quy tắc.

- Mã v4: [`dataset_new/classify_all_v4_experimental.py`](../../classify_all_v4_experimental.py)
- Đối chiếu in-sample trên 100 case G2 (tập phát triển): [`g2_v4_insample_summary.md`](g2_v4_insample_summary.md), [`g2_v4_insample_comparison.csv`](g2_v4_insample_comparison.csv)
- Tập mù mới 100 case (đã khóa quy tắc v4 trước khi rút mẫu; đã có nhãn AI tham chiếu, chưa có người rà kiểm tra): [`blind_100/`](blind_100/) — [`v4_blind_100_summary.md`](blind_100/v4_blind_100_summary.md), [`v4_blind_100_ai_vs_v4_summary.md`](blind_100/v4_blind_100_ai_vs_v4_summary.md), [`v4_blind_100_lock.txt`](blind_100/v4_blind_100_lock.txt), [`v4_blind_100_form.csv`](blind_100/v4_blind_100_form.csv), [`v4_blind_100_predictions.csv`](blind_100/v4_blind_100_predictions.csv), [`v4_blind_100_ai_labels.csv`](blind_100/v4_blind_100_ai_labels.csv)
- So sánh phân bố nhãn tự động v3 ↔ v4 trên toàn bộ hai corpus (chưa có nhãn người rà): [`full_corpus_v3_vs_v4_auto_comparison.md`](full_corpus_v3_vs_v4_auto_comparison.md)

## Nguyên tắc

1. **Không ghi đè v3.** Script v4 mặc định ghi vào thư mục riêng `/audit/phan_loai_v4_experimental*`, từ chối ghi vào `audit/phan_loai` và `audit/phan_loai_old`; khi chạy thử nên truyền `--outdir` tách biệt (ví dụ `/tmp/opencode/v4_new_out`).
2. **Không có toàn văn trong repo.** Đầu ra chỉ chứa ID, nhãn, tín hiệu tự động và thống kê tổng hợp; không chép văn bản write-up.
3. **Tập 100 case G2 đã khóa** được dùng làm **tập phát triển** để chẩn đoán lỗi và điều chỉnh quy tắc. Mọi con số trên 100 case là **in-sample**, không phải kết quả chính thức; không dùng để thay thế bảng G2 của v3 hay đưa vào báo cáo/slide như số liệu chính thức.
4. Không dùng các thay đổi phân bố trên toàn corpus để kết luận độ đúng hay xu hướng 2012–2020 so với 2021–2026; muốn đánh giá v4 cần một mẫu người rà riêng chưa dùng để phát triển quy tắc.

## Chạy lại

```bash
# Tập mới 2021–2026 (7.744 bài); ghi ra thư mục tách biệt
python3 -B dataset_new/classify_all_v4_experimental.py \
  --mode new --outdir /tmp/opencode/v4_new_out

# Tập tái hiện 2012–2020 (14.383 bài)
python3 -B dataset_new/classify_all_v4_experimental.py \
  --mode old --input /home/seno/Downloads/old_corpus_2012_2020/writeups \
  --outdir /tmp/opencode/v4_old_out
```

Tệp khóa G2 dùng để đối chiếu: `dataset_new/audit/kiem_dinh/g2_assisted_100_locked.csv` (SHA-256 `bca873e874063819c71dbfe175b2e656ef6be8ed26302f96fb0c551a7ae14f0d`).

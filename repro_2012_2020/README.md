# Tái hiện bài báo 2012–2020 (`repro_2012_2020`)

Thư mục này chứa artifact tái hiện độc lập bài báo:

> Švábenský, Čeleda, Vykopal và Brišáková (2020), *Cybersecurity Knowledge and Skills Taught in Capture the Flag Challenges*, Elsevier Computers & Security, DOI `10.1016/j.cose.2020.102154`.

Báo cáo tổng hợp: [`../BAO_CAO_DU_AN.md`](../BAO_CAO_DU_AN.md) · Báo cáo chi tiết phần tái hiện: [`../BAO_CAO_TAI_HIEN_2012_2020.md`](../BAO_CAO_TAI_HIEN_2012_2020.md) · Log cơ sở: [`analysis_output_64bit.txt`](analysis_output_64bit.txt).

## 1. Thành phần trong thư mục

| Tệp/thư mục | Vai trò |
|---|---|
| `src/writeup_downloader1.py` | Tải toàn văn write-up từ danh sách URL-only của CTFtime |
| `src/writeup_analyzer.py` | Analyzer gốc của tác giả (giữ nguyên logic; giấy phép MIT trong `LICENSE`) |
| `src/classify_short_writeups.py` | Phân loại write-up kích thước nhỏ/vô nghĩa (N1–N4) và kiểm tra bổ sung tệp > 1 KB |
| `data/keywords.json` | Từ điển tái dựng 1.162 từ khóa (8 KA/55 KU) |
| `data/keywords_no_payload.json` | Từ điển thử nghiệm 1.161 từ khóa (bỏ `payload`) |
| `data/schema.json` | Schema JSON của từ điển |
| `keywords2.2.json` | Bản sao cùng nội dung với `data/keywords.json` |
| `keywords2.2_audit.json` | Hồ sơ rà soát từ điển (991 từ nền tảng + 171 từ bổ sung) |
| `input_snapshot_2026-12-03.json` | Bản chốt metadata/SHA-256 của 14.383 write-up và các tệp liên quan (không chứa toàn văn) |
| `analysis_output_64bit.txt` | Log kết quả phân tích cơ sở (14.383 write-up, 143.504 lượt khớp) |
| `analysis_output_no_payload.txt` | Log phân tích độ nhạy khi bỏ `payload` |
| `quality_sample.md` | Biên bản kiểm tra chất lượng mẫu |
| `installation.md` | Hướng dẫn cài đặt môi trường và chạy chi tiết |
| `requirements.txt` | Phụ thuộc Python cho analyzer gốc (Python 3.7.9 64-bit) |
| `LICENSE` | Giấy phép MIT của mã nguồn tác giả (`src/writeup_analyzer.py`) |

**Không có trong thư mục này:**

- Không chứa 14.383 toàn văn write-up vì lý do bản quyền. Người đọc cần tự tải lại từ danh sách URL.
- Danh sách 15.963 URL-only hiện nằm trong gói tài liệu tác giả tại [`../dataset/data_urls_only/writeups/`](../dataset/data_urls_only/writeups/) (mỗi tệp chứa một URL `https://ctftime.org/writeup/<id>`).
- Log cơ sở `analysis_output_64bit.txt` nằm ngay trong thư mục này; bản sao cùng SHA-256 cũng có tại [`../dataset_new/audit/tai_hien/analysis_output_64bit.txt`](../dataset_new/audit/tai_hien/analysis_output_64bit.txt).

> Nếu sau này xóa thư mục `dataset/` của tác giả khỏi repo, cần chép `data_urls_only/writeups/` vào `repro_2012_2020/data_urls_only/writeups/` hoặc clone repo/Zenodo gốc của tác giả và truyền đường dẫn tương ứng vào `--source`.

## 2. Yêu cầu môi trường

- Python **3.7.9 64-bit** và các thư viện trong [`requirements.txt`](requirements.txt): `numpy==1.17.5`, `pandas==0.25.1`, `scipy==1.3.1`, `termgraph==0.2.1`.
- Xem hướng dẫn cài đặt chi tiết trong [`installation.md`](installation.md).

## 3. Chạy nhanh từ gốc repo

Các lệnh dưới đây chạy từ thư mục gốc repo (PowerShell). Có thể dùng `python` sau khi kích hoạt venv, hoặc gọi trực tiếp `.\.venv37_64\Scripts\python.exe`.

### 3.1. Kiểm tra nguồn URL (không tải, không ghi tệp)

```powershell
python -B -X utf8 repro_2012_2020/src/writeup_downloader1.py --source dataset/data_urls_only/writeups --output repro_2012_2020/data/writeups --keywords repro_2012_2020/data/keywords.json --dry-run --limit 5
```

### 3.2. Tải toàn văn write-up

Tải thử 5 bài:

```powershell
python -B -X utf8 repro_2012_2020/src/writeup_downloader1.py --source dataset/data_urls_only/writeups --output repro_2012_2020/data/writeups --keywords repro_2012_2020/data/keywords.json --limit 5
```

Tải toàn bộ 15.963 URL (mặc định delay 1,5 giây/bài, có thể mất nhiều giờ; nên chạy thử `--limit`/`--years` trước):

```powershell
python -B -X utf8 repro_2012_2020/src/writeup_downloader1.py --source dataset/data_urls_only/writeups --output repro_2012_2020/data/writeups --keywords repro_2012_2020/data/keywords.json
```

- Văn bản tải về nằm trong `repro_2012_2020/data/writeups/<năm>/<Jeopardy|Attack-Defense>/<id>.txt`; thư mục này đã được `.gitignore` bỏ qua, **không commit**.
- Log tải nằm trong `repro_2012_2020/data/download_logs/`; URL lỗi ghi vào `repro_2012_2020/src/failed_urls.txt` (đều đã được `.gitignore` bỏ qua).
- Mặc định `--external-policy all`; có thể dùng `--external-policy github` hoặc `none` nếu muốn giới hạn phạm vi liên kết ngoài. Không dùng `--overwrite` trừ khi muốn tải đè các tệp đã có.

### 3.3. Chạy analyzer gốc

Sau khi đã tải đủ dữ liệu cho các nhóm cần phân tích:

```powershell
python -B -X utf8 repro_2012_2020/src/writeup_analyzer.py repro_2012_2020/data
```

Lệnh trên chạy toàn bộ `start_analysis(2012, 2020)` và cần `data/keywords.json` cùng `data/writeups/` có đủ dữ liệu cho các năm/thể thức. Với tập tải thử chưa đủ, xem cách gọi `get_results()` cho một nhóm trong [`installation.md`](installation.md).

### 3.4. Kiểm tra chất lượng write-up (tùy chọn)

Sau khi đã tải corpus:

```powershell
python -B -X utf8 repro_2012_2020/src/classify_short_writeups.py
```

Script đọc `repro_2012_2020/data/writeups/`; có thể thêm `--list` hoặc `--sample 25`. Thống kê host nguồn chỉ được in nếu có thư mục `repro_2012_2020/data_urls_only/writeups/`.

## 4. Lưu ý về tính tái lập

- `analysis_output_64bit.txt` và `analysis_output_no_payload.txt` là log lịch sử tại thời điểm chốt (bản chốt đầu vào ngày 03/12/2026). Tải lại từ URL hiện tại có thể cho số bài, số lượt khớp khác do CTFtime thay đổi/xóa bài hoặc chặn tải.
- Muốn tái hiện đúng số liệu cũ cần đúng toàn văn và đúng bộ từ khóa tại thời điểm chốt; `input_snapshot_2026-12-03.json` chỉ lưu metadata/SHA-256 để đối chiếu, không thay thế toàn văn.
- Để chạy lại thí nghiệm độ nhạy bỏ `payload`, dùng `data/keywords_no_payload.json` làm `keywords.json` trong một thư mục dữ liệu tạm (ví dụ `repro_2012_2020/data_no_payload/`, đã nằm trong `.gitignore`) cùng `writeups/` đã tải, rồi chạy analyzer trên thư mục đó. Log tham chiếu có sẵn tại [`analysis_output_no_payload.txt`](analysis_output_no_payload.txt).
- Không commit toàn văn write-up, log tải, `failed_urls.txt` hoặc thư mục dữ liệu tạm lên Git.

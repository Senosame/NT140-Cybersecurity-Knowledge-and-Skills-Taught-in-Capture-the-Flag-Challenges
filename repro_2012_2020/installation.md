# Cài đặt và chạy tái hiện 2012–2020 trên Windows

Hướng dẫn dùng Python 3.7.9 **64-bit** và các phiên bản thư viện tương ứng mà mã phân tích của tác giả yêu cầu. Môi trường này phục vụ tái lập phần mềm cũ; Python 3.7 đã hết hỗ trợ bảo mật.

## 1. Cài Python 3.7.9 64-bit

1. Mở [trang tải Python 3.7.9](https://www.python.org/downloads/release/python-379/).
2. Dùng Windows 64-bit và chọn **Windows x86-64 executable installer**. Trình cài trực tiếp tại [python-3.7.9-amd64.exe](https://www.python.org/ftp/python/3.7.9/python-3.7.9-amd64.exe).
3. Chạy trình cài. Chọn **Add Python 3.7 to PATH** và cài **Python Launcher** (tùy chọn thường có nhãn Install launcher for all users). Có thể cài Python 3.7.9 song song với Python khác.
4. Mở cửa sổ CMD hoặc PowerShell mới sau khi cài. Kiểm tra:

```powershell
py -3.7-64 --version
py -3.7-64 -c "import struct; print(struct.calcsize('P') * 8)"
```

Kết quả cần lần lượt là `Python 3.7.9` và `64`. Có thể xem các interpreter được launcher phát hiện bằng `py -0p`.

Nếu `py` chưa dùng được, kiểm tra Python Launcher đã được cài hoặc dùng đường dẫn tới Python 3.7.9 64-bit trên máy đang sử dụng. Trong PowerShell, đặt đường dẫn interpreter trong dấu ngoặc kép và thêm `&` phía trước; trong CMD, chỉ cần đặt đường dẫn trong dấu ngoặc kép.

## 2. Tạo venv tại gốc repo

Mở thư mục repo bằng File Explorer rồi mở CMD hoặc PowerShell tại đó. Thư mục gốc phải chứa thư mục `repro_2012_2020` (và `dataset` nếu đang dùng danh sách URL của tác giả trong repo). Tạo venv:

```powershell
py -3.7-64 -m venv .venv37_64
```

Chỉ tạo khi `.venv37_64` chưa tồn tại. Nếu đã có, kiểm tra interpreter của venv và dùng lại khi đúng phiên bản 64-bit:

```powershell
.\.venv37_64\Scripts\python.exe --version
.\.venv37_64\Scripts\python.exe -c "import struct; print(struct.calcsize('P') * 8)"
```

Cấu trúc dự kiến:

```text
<repo>/
├── .venv37_64/
├── dataset/
│   └── data_urls_only/writeups/        # 15.963 tệp URL-only của tác giả
└── repro_2012_2020/
    ├── installation.md
    ├── requirements.txt
    ├── README.md
    ├── data/
    │   ├── keywords.json
    │   ├── keywords_no_payload.json
    │   ├── schema.json
    │   └── writeups/                   # tải về, KHÔNG commit
    └── src/
        ├── writeup_downloader1.py
        ├── writeup_analyzer.py
        └── classify_short_writeups.py
```

Nếu launcher chưa hoạt động, thay `py -3.7-64` trong lệnh tạo venv bằng đường dẫn interpreter Python 3.7.9 64-bit đã kiểm tra ở bước 1. Nếu đang kích hoạt một venv khác, chạy `deactivate` trước khi chuyển môi trường. Venv cần được tạo từ interpreter 64-bit để có kiến trúc 64-bit.

## 3. Kích hoạt venv

Dùng tại thư mục gốc repo, chọn lệnh theo terminal đang sử dụng.

PowerShell:

```powershell
.\.venv37_64\Scripts\Activate.ps1
```

CMD:

```cmd
.venv37_64\Scripts\activate.bat
```

Dấu nhắc thường có tiền tố `(.venv37_64)`. Kiểm tra interpreter:

```powershell
python --version
python -c "import sys, struct; print(sys.executable); print('bits:', struct.calcsize('P') * 8)"
```

Kết quả phải là Python 3.7.9, `bits: 64` và đường dẫn tới `.venv37_64\Scripts\python.exe` bên trong thư mục gốc repo.

Nếu PowerShell chặn chạy `Activate.ps1`, có thể dùng CMD với `activate.bat` hoặc gọi thẳng interpreter của venv:

```powershell
.\.venv37_64\Scripts\python.exe --version
.\.venv37_64\Scripts\python.exe -c "import struct; print(struct.calcsize('P') * 8)"
```

## 4. Cài thư viện vào venv

Sau khi kích hoạt, tại thư mục gốc repo chạy:

```powershell
python -m pip install --upgrade "pip==24.0"
python -m pip install "numpy==1.17.5" -r .\repro_2012_2020\requirements.txt
python -m pip check
```

`pip==24.0` dùng được với Python 3.7. Tệp `repro_2012_2020/requirements.txt` ghim pandas 0.25.1, SciPy 1.3.1 và termgraph 0.2.1 theo tác giả; lệnh trên ghim thêm NumPy 1.17.5 để tránh phiên bản phụ thuộc quá mới.

Nếu không kích hoạt venv, từ gốc repo có thể cài trực tiếp bằng:

```powershell
.\.venv37_64\Scripts\python.exe -m pip install --upgrade "pip==24.0"
.\.venv37_64\Scripts\python.exe -m pip install "numpy==1.17.5" -r .\repro_2012_2020\requirements.txt
.\.venv37_64\Scripts\python.exe -m pip check
```

Kiểm tra phiên bản và hàm vẽ mà mã gốc sử dụng:

```powershell
python -c "import numpy, pandas, scipy; import pkg_resources; from termgraph import termgraph as tg; print('numpy:', numpy.__version__); print('pandas:', pandas.__version__); print('scipy:', scipy.__version__); print('termgraph:', pkg_resources.get_distribution('termgraph').version); print('stacked_graph:', hasattr(tg, 'stacked_graph'))"
```

Kết quả mong đợi là các phiên bản trong requirements và `stacked_graph: True`.

## 5. Tải toàn văn write-up từ danh sách URL

Nguồn URL hiện nằm ở `dataset/data_urls_only/writeups/` trong repo (15.963 tệp, mỗi tệp chứa URL CTFtime). Từ thư mục gốc repo, chạy lệnh với các đường dẫn tường minh; **không dùng mặc định của script** vì mặc định `--keywords` trỏ tới từ điển ví dụ của tác giả, không phải từ điển tái hiện 1.162 từ.

Kiểm tra danh sách nguồn và đường dẫn đích (không ghi tệp, không tải mạng):

```powershell
python -B -X utf8 .\repro_2012_2020\src\writeup_downloader1.py --source .\dataset\data_urls_only\writeups --output .\repro_2012_2020\data\writeups --keywords .\repro_2012_2020\data\keywords.json --dry-run --limit 5
```

Tải thử một ít bài (ví dụ 5 tệp nguồn đầu tiên):

```powershell
python -B -X utf8 .\repro_2012_2020\src\writeup_downloader1.py --source .\dataset\data_urls_only\writeups --output .\repro_2012_2020\data\writeups --keywords .\repro_2012_2020\data\keywords.json --limit 5
```

Tải toàn bộ (mặc định delay 1,5 giây giữa các request, có thể mất nhiều giờ; nên chạy thử theo năm hoặc `--limit` trước):

```powershell
python -B -X utf8 .\repro_2012_2020\src\writeup_downloader1.py --source .\dataset\data_urls_only\writeups --output .\repro_2012_2020\data\writeups --keywords .\repro_2012_2020\data\keywords.json
```

Một số tùy chọn hữu ích:

- `--years 2020` hoặc `--years 2019 2020`: chỉ tải các năm được chọn.
- `--formats Jeopardy` hoặc `--formats Attack-Defense`: chỉ tải một thể thức.
- `--external-policy all|github|none`: mặc định `all` (theo cả link blog); `github` giới hạn ở GitHub; `none` không theo liên kết ngoài.
- `--delay`, `--timeout`, `--retries`: điều chỉnh tốc độ và retry.
- `--overwrite`: chỉ dùng khi thực sự muốn tải đè tệp đã có.
- `--dry-run`: chỉ in đường dẫn nguồn/đích, không tải.

Kết quả tải nằm ở `repro_2012_2020/data/writeups/<năm>/<Jeopardy|Attack-Defense>/<id>.txt`. Thư mục này đã được `.gitignore` bỏ qua. Log tải ở `repro_2012_2020/data/download_logs/`; URL lỗi ghi ở `repro_2012_2020/src/failed_urls.txt` (cũng đã được `.gitignore` bỏ qua). Script có thể chạy lại để tiếp tục các tệp còn thiếu; tệp đã có sẽ được bỏ qua nếu không có `--overwrite`.

## 6. Chạy analyzer gốc

Analyzer gốc đọc `keywords.json` và thư mục `writeups/` bên trong thư mục dữ liệu được truyền vào. Sau khi đã tải đủ dữ liệu cho các năm/thể thức:

```powershell
python -B -X utf8 .\repro_2012_2020\src\writeup_analyzer.py .\repro_2012_2020\data
```

Script gọi `start_analysis(2012, 2020)`, chạy thống kê chung, theo từng thể thức và từng năm. Cần dữ liệu cho cả hai thể thức và các năm 2012–2020; nếu một nhóm/năm rỗng, mã gốc có thể lỗi `min() arg is an empty sequence` hoặc `list index out of range`.

Để chạy thử nhanh sau khi chỉ tải một phần dữ liệu (ví dụ chỉ có một số bài Jeopardy năm 2020), dùng `get_results()` cho đúng nhóm đang có thay vì gọi toàn bộ `start_analysis()`:

```powershell
python -B -X utf8 -c "import sys, os; sys.path.insert(0, 'repro_2012_2020/src'); import writeup_analyzer as a; os.chdir('repro_2012_2020/data'); a.get_results((['Jeopardy'], [2020]))"
```

Nếu đang ở thư mục `repro_2012_2020`, có thể đổi đường dẫn tương ứng (ví dụ `sys.path.insert(0, 'src')` và `os.chdir('data')`). Kết quả in ra màn hình; đối chiếu với log cơ sở `analysis_output_64bit.txt` trong thư mục `repro_2012_2020/` (bản sao cùng SHA-256 ở `dataset_new/audit/tai_hien/`).

## 7. Chạy kiểm tra chất lượng write-up (tùy chọn)

Sau khi đã tải corpus vào `repro_2012_2020/data/writeups/`:

```powershell
python -B -X utf8 .\repro_2012_2020\src\classify_short_writeups.py
```

Có thể dùng thêm `--list` (in đường dẫn các bài vô nghĩa) hoặc `--sample 25` (in mẫu kiểm tra tay). Script đọc trực tiếp `repro_2012_2020/data/writeups/`; thống kê host nguồn chỉ xuất hiện nếu có thêm `repro_2012_2020/data_urls_only/writeups/`.

## 8. Chạy lại thí nghiệm độ nhạy bỏ `payload` (tùy chọn)

Log tham chiếu có sẵn tại `repro_2012_2020/analysis_output_no_payload.txt`; từ điển thử nghiệm là `repro_2012_2020/data/keywords_no_payload.json`. Nếu muốn chạy lại trên cùng corpus đã tải, tạo thư mục dữ liệu tạm và dùng `keywords_no_payload.json` làm `keywords.json`:

```powershell
New-Item -ItemType Directory -Force -Path .\repro_2012_2020\data_no_payload | Out-Null
Copy-Item .\repro_2012_2020\data\keywords_no_payload.json .\repro_2012_2020\data_no_payload\keywords.json
cmd /c mklink /J .\repro_2012_2020\data_no_payload\writeups .\repro_2012_2020\data\writeups
python -B -X utf8 .\repro_2012_2020\src\writeup_analyzer.py .\repro_2012_2020\data_no_payload
```

Thư mục `repro_2012_2020/data_no_payload/` đã nằm trong `.gitignore`; nếu đã tạo junction trước đó, bỏ qua lệnh `mklink` hoặc xóa junction/thư mục tạm trước khi tạo lại.

## 9. Các lỗi thường gặp

| Thông báo | Nguyên nhân và cách kiểm tra |
|---|---|
| `No suitable Python runtime found` | Python 3.7 chưa được launcher nhận diện. Kiểm tra cài đặt hoặc gọi interpreter bằng đường dẫn đầy đủ. |
| `MemoryError` khi chạy Anderson–Darling | Kiểm tra `struct.calcsize('P') * 8` trả về 64. Dùng Python 3.7.9 64-bit để tạo venv mới; máy còn cần đủ RAM/bộ nhớ ảo cho các mảng trung gian. |
| `ModuleNotFoundError` | Kiểm tra `sys.executable` và cài requirements bằng đúng Python của venv. |
| `termgraph` không có `stacked_graph` | Kiểm tra phiên bản termgraph trong đúng venv; mã gốc dùng phiên bản 0.2.1. |
| `Source directory not found` | Chạy lệnh từ gốc repo hoặc truyền `--source` bằng đường dẫn đúng tới `dataset/data_urls_only/writeups`. |
| `Cannot load keywords` | Truyền `--keywords .\repro_2012_2020\data\keywords.json` (không dùng `dataset/data/keywords.json` là từ điển ví dụ 1 KA/1 KU). |
| `min() arg is an empty sequence` | Một nhóm dữ liệu rỗng (ví dụ chưa tải đủ Jeopardy/Attack-Defense hoặc năm). Dùng `get_results()` cho nhóm đang có dữ liệu hoặc tải đủ corpus. |
| `list index out of range` sau khi đếm | Kiểm tra nhóm có ít nhất một bài khớp và từ điển có đủ 55 KU theo đúng thứ tự. |
| `pip` cài pandas/SciPy thất bại | Kiểm tra đang dùng Python 3.7.9 64-bit; các lệnh trên nhắm tới môi trường Windows x86-64. |

## 10. Thoát và sử dụng ở lần sau

Thoát venv:

```powershell
deactivate
```

Lần sau, mở terminal tại thư mục gốc repo, kích hoạt lại venv bằng lệnh của terminal tương ứng rồi chạy lại các lệnh tải/analyzer ở mục 5–7. Các bước cài Python, tạo venv và cài thư viện chỉ cần thực hiện khi chuẩn bị môi trường mới.

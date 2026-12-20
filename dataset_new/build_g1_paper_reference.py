#!/usr/bin/env python3
"""Two separate descriptive cards: published paper figures vs exploratory v3.

Paper numbers are TRANSCRIBED references, not recomputed on the old corpus.
No subtraction, statistical comparison or inference of a temporal change.
"""

import csv
from html import escape
from pathlib import Path


ROOT = Path(__file__).resolve().parent
AUDIT = ROOT / "audit"
SOURCE = AUDIT / "phan_loai" / "v3_percentages.csv"
G1 = AUDIT / "g1"
MARKDOWN = G1 / "g1_doi_chieu_mo_ta_bai_bao.md"
SVG = G1 / "g1_doi_chieu_mo_ta_bai_bao.svg"

# Source: Švábenský et al., 2020, PDF §5.1, Figure 7 and Table 3.
# These are normalized KEYWORD-frequency shares, not document prevalence.
PAPER_KA = (
    ("Data Security", 27.56),
    ("Connection Security", 19.72),
    ("System Security", 12.71),
)
PAPER_KU = ("Cryptography", 14.9)
TEAM_KA_ORDER = ("Data Security", "Software Security", "Component Security")


def save_new_or_identical(path, content):
    data = content.encode("utf-8")
    if path.exists() and path.read_bytes() != data:
        raise ValueError("refusing to overwrite edited output: " + str(path))
    path.write_bytes(data)


def build_card(x, title, period, sample, measure, lines, ku, footer):
    out = [
        f'<rect x="{x}" y="93" width="440" height="331" rx="12" '
        'fill="#f6f8fa" stroke="#bdc1c6"/>',
        f'<text x="{x + 18}" y="121" class="card-title">{escape(title)}</text>',
        f'<text x="{x + 18}" y="144" class="caption">{escape(period)}</text>',
        f'<text x="{x + 18}" y="164" class="caption">{escape(sample)}</text>',
        f'<text x="{x + 18}" y="187" class="measure">{escape(measure)}</text>',
        f'<text x="{x + 18}" y="217" class="label">Ba KA đứng đầu theo phép đo riêng:</text>',
    ]
    for index, (name, number, suffix) in enumerate(lines):
        y = 245 + index * 31
        out.append(
            f'<text x="{x + 25}" y="{y}" class="value">'
            f'{index + 1}. {escape(name)} — {number:.2f}%{escape(suffix)}'
            "</text>"
        )
    out.extend((
        f'<text x="{x + 18}" y="354" class="label">KU dẫn đầu:</text>',
        f'<text x="{x + 25}" y="379" class="value">'
        f'{escape(ku[0])} — {ku[1]:.2f}%{escape(ku[2])}</text>',
        f'<text x="{x + 18}" y="405" class="caption">{escape(footer)}</text>',
    ))
    return out


def main():
    with SOURCE.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    if len(rows) != 7 * (8 + 55):
        raise ValueError("unexpected v3 table; review paper comparison inputs")
    overall = {(r["level"], r["name"]): r for r in rows if r["group"] == "overall"}
    team_ka = []
    for name in TEAM_KA_ORDER:
        row = overall["KA", name]
        count = int(row["articles_with_label"])
        if int(row["all_articles"]) != 7744:
            raise ValueError("unexpected team denominator")
        team_ka.append((name, 100 * count / 7744, f" ({count} bài)"))
    crypto = overall["KU", "Cryptography"]
    if (int(crypto["all_articles"]) != 7744
            or int(crypto["articles_with_label"]) != 2052):
        raise ValueError("unexpected team Cryptography source")
    team_ku = ("Cryptography", 100 * 2052 / 7744, " (2.052 bài)")

    md = [
        "# G1 — Đối chiếu MÔ TẢ hai giai đoạn (KHÔNG phải cùng phép đo)",
        "",
        "**Sử dụng trên slide:** đặt hai bảng **cạnh nhau, tách biệt**; "
        "dùng [hình SVG](g1_doi_chieu_mo_ta_bai_bao.svg) nếu cần bố cục "
        "một trang. **Không nối hai giai đoạn thành một đường**, không tính "
        "chênh lệch hai %, không nói “đã tăng/giảm”.",
        "",
        "| Nội dung | Bài báo gốc | Nhóm 9 (v3 thăm dò) |",
        "|---|---|---|",
        "| Thời gian | Sự kiện **2012–09/10/2020** | Sự kiện **2021–2026*** |",
        "| Đầu vào | **15.963 write-up** tác giả phân tích | "
        "**7.744 tệp ứng viên ưu tiên**; chưa xác nhận thủ công toàn văn |",
        "| Phép đo | **Tỷ trọng lượt khớp từ khóa chuẩn hóa trong từng bài**, "
        "bằng **1.623 từ khóa** của tác giả | **Tỷ lệ bài ưu tiên mang "
        "nhãn v3**, từ điển **254 từ/cụm từ** của nhóm + quy tắc; đa nhãn; OSINT→Human Security/Social Engineering |",
        "| Bài có tín hiệu chủ đề | **8.688** bài có ≥1 từ khóa | "
        "**4.594** bài có ≥1 KU v3 (gợi ý tự động hoàn toàn) |",
        "",
        "### KA nổi bật theo *phép đo riêng* của mỗi bên",
        "",
        "| Bài báo: tỷ trọng từ khóa chuẩn hóa (Hình 7) | "
        "Nhóm: % bài mang KA / 7.744 (v3) |",
        "|---|---|",
    ]
    for (paper_name, paper_pct), (team_name, team_pct, suffix) in zip(
            PAPER_KA, team_ka):
        md.append(
            f"| {escape(paper_name)} — **{paper_pct:.2f}%** | "
            f"{escape(team_name)} — **{team_pct:.2f}%**{suffix} |"
        )
    md.extend((
        "",
        f"**KU Cryptography:** bài báo **{PAPER_KU[1]:.1f}%** (tỷ trọng "
        "lượt khớp từ khóa, Bảng 3); nhóm **"
        f"{team_ku[1]:.2f}%** (**2.052/7.744 bài có nhãn v3**). "
        "**Không lấy hiệu hai tỷ lệ này làm mức tăng** vì mẫu số/đơn vị "
        "đo và bộ từ khóa khác nhau.",
        "",
        "### Câu có thể nói khi báo cáo",
        "",
        "> “Nhóm phân tích trên **7.744 ứng viên** thu thập được giai đoạn "
        "**2021–2026** và đặt kết quả gợi ý v3 bên cạnh số liệu bài báo "
        "2012–2020 **để tham khảo về cách biểu hiện chủ đề**. Mỗi bên "
        "dùng dữ liệu và phép đo riêng; hiện chưa có nhãn tập mới được "
        "kiểm định chính thức, cũng không có toàn văn/từ điển cũ để chạy "
        "cùng pipeline. Vì thế nhóm **chưa kết luận** chủ đề nào tăng "
        "hay giảm giữa hai giai đoạn.”",
        "",
        "**Ghi chú bắt buộc:** `*` năm 2026 chưa trọn kỳ; nhóm chỉ có "
        "**34 Attack-Defense** trong tập ưu tiên. Nhãn v3 cho phép nhiều "
        "KU/KA, có các quy ước CTF mở rộng (ví dụ encoding→Cryptography), "
        "chưa biết precision/recall. Thứ hạng trong từng bảng chỉ mô tả "
        "**đầu ra của phép đo đó**; không suy diễn chênh lệch thứ hạng "
        "là bằng chứng xu hướng thực. Các tỷ lệ năm 2021–2026 và "
        "độ phủ đầu vào ở [`g1_exploratory_v3.md`](g1_exploratory_v3.md).",
        "",
        "**Nguồn:** Švábenský và cộng sự (2020), `2101.01421.pdf`, "
        "§4.1–4.3, §5.1, Hình 7, Bảng 3 và §5.4; "
        "[`v3_percentages.csv`](../phan_loai/v3_percentages.csv), "
        "[`priority_ids.csv`](../du_lieu/priority_ids.csv), "
        "[`classified_all_v3_exploratory.md`](../phan_loai/classified_all_v3_exploratory.md), "
        "[`comparability_audit.md`](../../comparability_audit.md). "
        "**Số của bài báo được chép từ bản công bố; mã này không tính "
        "lại được kết quả giai đoạn cũ.**",
        "",
    ))
    save_new_or_identical(MARKDOWN, "\n".join(md))
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 560" '
        'role="img" aria-labelledby="title desc">',
        '<title id="title">G1: hai phép đo khác nhau, chỉ đối chiếu mô tả</title>',
        '<desc id="desc">Bài báo 2012-2020: tỷ trọng lượt từ khóa chuẩn hóa; '
        'nhóm 2021-2026: tỷ lệ bài ưu tiên được v3 gán nhãn. '
        'Không được tính chênh lệch phần trăm để suy xu hướng.</desc>',
        '<style>text{font-family:Arial,Helvetica,sans-serif;fill:#202124}'
        '.title{font-size:19px;font-weight:bold}.card-title{font-size:17px;'
        'font-weight:bold}.caption{font-size:12px}.measure{font-size:12px;'
        'font-weight:bold}.label{font-size:12px;font-weight:bold}'
        '.value{font-size:14px}.warning{font-size:13px;font-weight:bold;'
        'fill:#aa321f}</style>',
        '<rect width="960" height="560" fill="white"/>',
        '<text x="24" y="38" class="title">G1 · Đối chiếu mô tả, '
        'KHÔNG phải cùng phép đo</text>',
        '<text x="24" y="63" class="caption">'
        'Hai giai đoạn được trình bày riêng; không nối đường / trừ tỷ lệ.'
        '</text>',
    ]
    svg.extend(build_card(
        24, "BÀI BÁO (mốc công bố)", "2012–09/10/2020",
        "15.963 write-up; 8.688 có từ khóa",
        "Đơn vị: tỷ trọng từ khóa chuẩn hóa",
        [(name, pct, "") for name, pct in PAPER_KA],
        (PAPER_KU[0], PAPER_KU[1], ""),
        "Nguồn: bài báo §5.1, Hình 7, Bảng 3.",
    ))
    svg.extend(build_card(
        496, "NHÓM (v3 thăm dò)", "2021–2026*; 2026 chưa trọn kỳ",
        "7.744 ứng viên; 4.594 bài có KU",
        "Đơn vị: % bài mang nhãn / 7.744",
        team_ka, team_ku,
        "Phần lớn nhãn tự động; chưa kiểm định độ đúng.",
    ))
    svg.extend((
        '<text x="24" y="462" class="warning">KHÔNG suy “tăng/giảm” '
        'từ chênh lệch hai %: dữ liệu, từ điển và đơn vị đo khác nhau.</text>',
        '<text x="24" y="490" class="caption">Nhóm chỉ phân tích phần '
        'write-up thu thập/chọn được; không tuyên bố toàn bộ CTF 2021–2026.'
        '</text>',
        '<text x="24" y="512" class="caption">2012–2020: số bài báo công bố; '
        '2021–2026: bảng v3_percentages.csv của nhóm (chưa có nhãn chuẩn).'
        '</text>',
        "</svg>\n",
    ))
    save_new_or_identical(SVG, "\n".join(svg))
    print("wrote", MARKDOWN, SVG)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Build a descriptive G1 table and SVG from frozen inputs; NOT a trend test."""

import csv
import io
from collections import Counter, defaultdict
from html import escape
from pathlib import Path


ROOT = Path(__file__).resolve().parent
AUDIT = ROOT / "audit"
YEARS = tuple(str(year) for year in range(2021, 2027))
G1 = AUDIT / "g1"
OVERVIEW = G1 / "g1_yearly_overview_v3.csv"
LABELS = G1 / "g1_yearly_labels_v3.csv"
FIGURE = G1 / "g1_exploratory_v3.svg"
REPORT = G1 / "g1_exploratory_v3.md"

KA_CHART = ("Data Security", "Software Security", "Component Security")
KU_CHART = (
    "Cryptography", "Component Reverse Engineering",
    "Implementation", "Digital Forensics",
)
COLORS = ("#185abc", "#dc3912", "#0f8c71", "#9334e6")


def read_csv(path):
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def save_if_new_or_identical(path, contents):
    content = contents.encode("utf-8")
    if path.exists() and path.read_bytes() != content:
        raise ValueError("refusing to overwrite edited output: " + str(path))
    path.write_bytes(content)


def make_csv(rows):
    output = io.StringIO(newline="")
    writer = csv.DictWriter(output, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
    return output.getvalue().replace("\r\n", "\n")


def chart_panel(rows, level, names, y_start):
    left, top, width, height = 74, y_start + 46, 544, 138
    elements = [
        f'<text x="{left}" y="{y_start + 18}" class="heading">'
        f'{"8 KA (chọn 3)" if level == "KA" else "55 KU (chọn 4)"}'
        "</text>",
    ]
    # The last year is an incomplete observation period, not a finding.
    last_x = left + width
    elements.append(
        f'<rect x="{last_x - 46}" y="{top}" width="92" height="{height}" '
        'fill="#f1f3f4"/>'
    )
    for tick in range(0, 51, 10):
        y = top + height * (1 - tick / 50)
        elements.extend((
            f'<line x1="{left}" y1="{y:.1f}" x2="{left + width}" '
            f'y2="{y:.1f}" stroke="#dfe3e7"/>',
            f'<text x="{left - 12}" y="{y + 4:.1f}" text-anchor="end" '
            f'class="tick">{tick}%</text>',
        ))
    for index, year in enumerate(YEARS):
        x = left + index * width / 5
        elements.append(
            f'<text x="{x:.1f}" y="{top + height + 20}" '
            f'text-anchor="middle" class="tick">{year}'
            f'{"*" if year == "2026" else ""}</text>'
        )
    lookup = {(row["year"], row["level"], row["name"]): row for row in rows}
    for index, name in enumerate(names):
        points = []
        for year_index, year in enumerate(YEARS):
            pct = float(lookup[year, level, name]["prevalence_selected_pct"])
            if not 0 <= pct <= 50:
                raise ValueError(f"chart range must be reviewed: {year} {name} {pct}")
            x = left + year_index * width / 5
            y = top + height * (1 - pct / 50)
            points.append((x, y))
        # Solid through 2025, dashed segment to the incomplete year.
        solid = " ".join(f"{x:.1f},{y:.1f}" for x, y in points[:5])
        color = COLORS[index]
        elements.append(
            f'<polyline points="{solid}" fill="none" stroke="{color}" '
            'stroke-width="2.5"/>'
        )
        x1, y1 = points[4]
        x2, y2 = points[5]
        elements.append(
            f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" '
            f'y2="{y2:.1f}" stroke="{color}" stroke-width="2.5" '
            'stroke-dasharray="5 4"/>'
        )
        elements.extend(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" fill="{color}"/>'
            for x, y in points
        )
        legend_x = left + (index % 2) * 286
        legend_y = top + height + 43 + (index // 2) * 20
        elements.append(
            f'<rect x="{legend_x}" y="{legend_y - 9}" width="11" height="11" '
            f'fill="{color}"/><text x="{legend_x + 17}" y="{legend_y}" '
            f'class="legend">{escape(name)}</text>'
        )
    return elements


def make_svg(label_rows):
    pieces = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 680" '
        'role="img" aria-labelledby="title desc">',
        '<title id="title">G1 thăm dò: tỷ lệ bài được v3 gợi ý nhãn KA/KU theo năm</title>',
        '<desc id="desc">Mỗi điểm là tỷ lệ bài ưu tiên của một năm mang nhãn; '
        'đường tới 2026 nét đứt vì chưa trọn kỳ. Các đường không phải '
        'xu hướng đã kiểm định.</desc>',
        '<style>text{font-family:Arial,Helvetica,sans-serif;fill:#202124}'
        '.title{font-size:17px;font-weight:bold}.heading{font-size:15px;'
        'font-weight:bold}.tick{font-size:11px}.legend{font-size:11px}'
        '.note{font-size:11px}</style>',
        '<rect width="700" height="680" fill="white"/>',
        '<text x="36" y="32" class="title">G1 · gợi ý v3 theo năm sự kiện, CHƯA KIỂM ĐỊNH</text>',
        '<text x="36" y="51" class="note">Mẫu số: số ID ưu tiên từng năm; '
        'một bài có thể mang nhiều nhãn.</text>',
    ]
    pieces.extend(chart_panel(label_rows, "KA", KA_CHART, 65))
    pieces.extend(chart_panel(label_rows, "KU", KU_CHART, 365))
    pieces.extend((
        '<text x="36" y="650" class="note">* 2026 chưa trọn kỳ; vùng xám / '
        'đường nét đứt chỉ nhắc giới hạn quan sát, không phải dự báo.</text>',
        '<text x="36" y="665" class="note">Nguồn: manifest.csv, '
        'priority_ids.csv, v3_percentages.csv (20/12/2026).</text>',
        "</svg>\n",
    ))
    return "\n".join(pieces)


def main():
    manifest = read_csv(AUDIT / "du_lieu" / "manifest.csv")
    priority = read_csv(AUDIT / "du_lieu" / "priority_ids.csv")
    percentages = read_csv(AUDIT / "phan_loai" / "v3_percentages.csv")
    if (len(manifest), len(priority), len(percentages)) != (14713, 7744, 441):
        raise ValueError("source files changed; inspect their version first")
    by_id = {row["id"]: row for row in manifest}
    if len(by_id) != len(manifest) or len({row["id"] for row in priority}) != 7744:
        raise ValueError("duplicate IDs in source")
    annual = defaultdict(Counter)
    for row in manifest:
        if row["year"] not in YEARS:
            continue  # Includes 832 outside-year and 18 unknown-year errors.
        annual[row["year"]]["known_url"] += 1
        annual[row["year"]][row["download_status"]] += 1
        if row["download_status"] == "ok":
            annual[row["year"]][row["audit_class"]] += 1
    for row in priority:
        ident, year = row["id"], row["year"]
        if year not in YEARS or by_id[ident]["year"] != year or (
            by_id[ident]["audit_class"] != "candidate"
            or by_id[ident]["download_status"] != "ok"
        ):
            raise ValueError("priority is not a subset of candidates: " + ident)
        annual[year]["selected"] += 1

    per_year = defaultdict(list)
    seen = set()
    labels = []
    for row in percentages:
        year = row["group"]
        if year not in YEARS:
            continue
        key = year, row["level"], row["name"]
        if key in seen or row["level"] not in {"KA", "KU"}:
            raise ValueError("duplicated or invalid label: " + str(key))
        seen.add(key)
        count = annual[year]["selected"]
        with_label = int(row["articles_with_label"])
        with_ku = int(row["articles_with_any_KU"])
        if (int(row["all_articles"]) != count or not 0 <= with_label <= count
                or not 0 <= with_ku <= count):
            raise ValueError("denominator mismatch: " + str(key))
        pct = 100 * with_label / count
        if abs(float(row["prevalence_all_pct"]) - pct) > 0.001:
            raise ValueError("percentage mismatch: " + str(key))
        labels.append({
            "year": year, "level": row["level"], "name": row["name"],
            "selected_articles": count, "articles_with_any_KU": with_ku,
            "articles_with_label": with_label,
            "prevalence_selected_pct": f"{pct:.3f}",
        })
        per_year[year].append((row, with_ku))
    if len(labels) != 6 * (8 + 55):
        raise ValueError("missing one or more KA/KU by year")
    if len({(year, with_ku) for year in YEARS
            for _, with_ku in per_year[year]}) != 6:
        raise ValueError("inconsistent with_KU count by year")

    overview = []
    for year in YEARS:
        counts = annual[year]
        with_ku = per_year[year][0][1]
        selected = counts["selected"]
        if (counts["known_url"] != counts["ok"] + counts["no_full_text"] + counts["error"]
                or counts["ok"] != sum(counts[key] for key in (
                    "candidate", "review_short", "reject_short", "reject_link_stub"))
                or not 0 <= selected <= counts["candidate"]):
            raise ValueError("inconsistent year accounting: " + year)
        overview.append({
            "year": year, "known_year_urls": counts["known_url"],
            "saved_text_ok": counts["ok"],
            "no_full_text": counts["no_full_text"],
            "http_error": counts["error"],
            "candidate_before_manual": counts["candidate"],
            "short_review": counts["review_short"],
            "link_stub": counts["reject_link_stub"],
            "under_40_after_clean": counts["reject_short"],
            "selected_articles": selected,
            "candidate_excluded_manually": counts["candidate"] - selected,
            "selected_per_known_year_urls_pct": f"{100 * selected / counts['known_url']:.2f}",
            "selected_with_any_KU": with_ku,
            "selected_without_KU": selected - with_ku,
            "selected_with_any_KU_pct": f"{100 * with_ku / selected:.2f}",
        })
    if (sum(row["known_year_urls"] for row in overview) != 13863
            or sum(row["selected_articles"] for row in overview) != 7744
            or sum(row["selected_with_any_KU"] for row in overview) != 4594):
        raise ValueError("totals have changed; inspect source versions")

    save_if_new_or_identical(OVERVIEW, make_csv(overview))
    save_if_new_or_identical(LABELS, make_csv(labels))
    save_if_new_or_identical(FIGURE, make_svg(labels))
    lookup = {(row["year"], row["level"], row["name"]): row for row in labels}
    report = [
        "# G1 — Bảng và biểu đồ theo năm (v3 THĂM DÒ, chưa kiểm định)",
        "",
        "Phạm vi: **7.744 ID ứng viên 2021–2026** đã chốt làm đầu vào v3 (v3 thay thế v1; v1 lưu trữ ngoài repo). "
        "Tính lại bằng `python -B dataset_new/build_g1_exploratory.py` "
        "từ ba tệp `manifest.csv`, `priority_ids.csv`, `v3_percentages.csv`. "
        "Tệp chi tiết tất cả **8 KA/55 KU × 6 năm**: "
        "[`g1_yearly_labels_v3.csv`](g1_yearly_labels_v3.csv); "
        "bảng độ phủ: [`g1_yearly_overview_v3.csv`](g1_yearly_overview_v3.csv).",
        "",
        "## 1. Dữ liệu/độ phủ trước khi xem nhãn",
        "",
        "| Năm sự kiện | URL xác định năm | Có văn bản (`ok`) | `no_full_text` | "
        "Ứng viên thô | Ưu tiên v3 | % ưu tiên / URL có năm | "
        "Có ≥1 KU v3 | % có KU / ưu tiên |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in overview:
        report.append(
            f"| {row['year']}{'*' if row['year'] == '2026' else ''} | "
            f"{row['known_year_urls']} | {row['saved_text_ok']} | "
            f"{row['no_full_text']} | {row['candidate_before_manual']} | "
            f"{row['selected_articles']} | "
            f"{row['selected_per_known_year_urls_pct']}% | "
            f"{row['selected_with_any_KU']} | "
            f"{row['selected_with_any_KU_pct']}% |"
        )
    report.extend((
        "",
        "**Không được đọc “% ưu tiên / URL có năm” là tỷ lệ toàn văn xác nhận.** "
        "`ok` chỉ là có chữ lưu được; ứng viên ưu tiên vẫn có thể là script, "
        "tóm tắt hoặc liên kết. `g1_yearly_overview_v3.csv` còn ghi bài "
        "ngắn, link-stub, HTTP lỗi và 2 ứng viên đã loại bằng tay "
        "(ở năm 2022). **18 lỗi chưa xác định năm** không vào bảng năm; "
        "**832 URL ngoài 2021–2026** không vào mẫu số ở đây. "
        "Tỷ lệ thiếu nội dung/lựa chọn corpus thay đổi theo năm.",
        "",
        "## 2. % bài ưu tiên mang từng nhãn (đa nhãn, CHƯA KIỂM ĐỊNH)",
        "",
        "Mỗi ô là `số bài ưu tiên trong năm mang nhãn / số bài ưu tiên năm đó × 100%`; "
        "**không** chia cho 11.836 tệp `ok` hay số bài được máy gán KU. "
        "Mỗi bài có thể mang nhiều nhãn nên các tỷ lệ **không cộng thành 100%**. "
        "Bảng chỉ trích một số nhãn để dễ đọc; xem CSV chi tiết cho đủ 8 KA/55 KU.",
        "",
        "| Nhãn v3 | 2021 (n=3.450) | 2022 (n=1.450) | 2023 (n=1.413) "
        "| 2024 (n=794) | 2025 (n=419) | 2026* (n=218) |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ))
    for level, names in (("KA", KA_CHART), ("KU", KU_CHART)):
        for name in names:
            values = [f"{float(lookup[year, level, name]['prevalence_selected_pct']):.2f}%"
                      for year in YEARS]
            report.append(f"| {level} · {name} | " + " | ".join(values) + " |")
    report.extend((
        "",
        "### Biểu đồ có thể chèn vào slide (SVG)",
        "",
        "![Biểu đồ thăm dò KA/KU theo năm; 2026 chưa trọn kỳ]"
        "(g1_exploratory_v3.svg)",
        "",
        "**Chú giải:** mỗi đường là **tỷ lệ bài mang nhãn trong bảng v3**, "
        "không phải tần suất thực đã kiểm định. Vùng xám và nét đứt ở "
        "**2026*** chỉ **kỳ quan sát chưa trọn**, không phải dự báo. "
        "Điểm năm có mẫu số khác nhau; thay đổi độ phủ văn bản và lỗi nhãn "
        "có thể làm đường dao động mà chủ đề thật không đổi. "
        "Bảng v3 là **gợi ý tự động hoàn toàn** (không ghi đè 17 nhãn nhóm; "
        "OSINT đã gộp vào Human Security/Social Engineering), không phải tập chuẩn độc lập.",
        "",
        "## 3. Diễn giải được phép dùng trong báo cáo",
        "",
        "> Nhóm đã lập bảng mô tả tỷ lệ bài **được v3 gợi ý nhãn** theo "
        "năm sự kiện 2021–2026 và kiểm kê độ phủ đầu vào mỗi năm. "
        "Các tỷ lệ chỉ mô tả **bảng sàng lọc v3 trên corpus ưu tiên** "
        "(nhãn tự động hoàn toàn); "
        "chưa có kiểm định nhãn độc lập và không chứng minh KA/KU tăng/giảm "
        "theo thời gian. Năm 2026 chưa đủ kỳ quan sát. Trước khi kết luận G1, "
        "cần rà chất lượng bài, đo bỏ sót/gán nhầm trên mẫu độc lập và xét "
        "mất dữ liệu khác nhau theo năm.",
        "",
        "**Không so trực tiếp với bài báo 2012–2020:** bài báo đo tỷ trọng "
        "**lượt từ khóa chuẩn hóa**, nhóm tính **tỷ lệ bài được gợi ý nhãn** "
        "bằng từ điển/quy tắc khác; không có corpus toàn văn cũ hay bộ "
        "1.623 từ khóa để áp dụng cùng pipeline. Bài báo chỉ là "
        "**mốc tham khảo mô tả**, không thể lấy chênh lệch hai % để tuyên bố "
        "xu hướng. **34 Attack-Defense** trong tập ưu tiên; biểu đồ gộp "
        "chủ yếu phản ánh Jeopardy.",
        "",
        "## 4. Bước tiếp để G1 thành kết quả có căn cứ",
        "",
        "1. Đóng băng manifest SHA-256 từng tệp sạch và rà một mẫu chất lượng "
        "theo năm/nhóm nguồn; ghi bài chỉ link, chỉ script và bài không đọc được.",
        "2. Thay **9 bài đã thảo luận** trong phiếu mẫu 120 bằng bài mới cùng "
        "tầng; cho hai người gán nhãn độc lập cả bài v3 có và không có KU. "
        "Mẫu 120 phân tầng cân bằng **không đại diện tỷ lệ toàn tập**; "
        "không báo “đúng x/120” như độ chính xác của 7.744 bài.",
        "3. Báo lỗi bỏ sót/gán nhầm theo năm và nhãn có đủ ca; chỉ sau đó "
        "quyết định xu hướng nào có thể trình bày với độ bất định. "
        "Nếu không có corpus cũ/cùng pipeline, G1 chỉ so hai giai đoạn "
        "**ở mức mô tả kèm giới hạn**.",
        "",
        "Nguồn: [`manifest.csv`](../du_lieu/manifest.csv), "
        "[`priority_ids.csv`](../du_lieu/priority_ids.csv), "
        "[`v3_percentages.csv`](../phan_loai/v3_percentages.csv); "
        "[`quality_report.md`](../du_lieu/quality_report.md), "
        "[`classified_all_v3_exploratory.md`](../phan_loai/classified_all_v3_exploratory.md) "
        "và [`comparability_audit.md`](../../comparability_audit.md) giải thích giới hạn.",
        "",
    ))
    save_if_new_or_identical(REPORT, "\n".join(report))
    print("G1 rows:", len(overview), "yearly labels:", len(labels),
          "files:", OVERVIEW.name, LABELS.name, FIGURE.name, REPORT.name)


if __name__ == "__main__":
    main()

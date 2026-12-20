#!/usr/bin/env python3
"""Apply the unchanged v1 exploratory rules to the 2012-2020 reproduction corpus.

This is a separate out-of-domain descriptive run. It does not overwrite the
2021-2026 v1 results and does not add reviewed overrides from the new corpus.
It reads local full texts only and writes aggregate rows and a Markdown report.
"""

import argparse
import csv
import hashlib
import json
import re
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

import classify_all_v1_exploratory as v1  # noqa: E402

EXPECTED_TOTAL = 14383
EXPECTED_BY_YEAR = {
    "2012": 98, "2013": 142, "2014": 118, "2015": 418, "2016": 1838,
    "2017": 2140, "2018": 3306, "2019": 3051, "2020": 3272,
}
EXPECTED_FORMATS = {"Jeopardy": 14301, "Attack-Defense": 82}
VERSION = "team_rules_v1_exploratory_2026-12-09_on_old_2012_2020_2026-12-20"

# The reproduction corpus contains the CTFtime canary line in some files,
# with the URL removed. Remove that whole line before classification so that
# canary text does not create keyword/rule signals. Originals are not edited.
OLD_CANARY = re.compile(
    r"\s*if\s+you\s+see\s+string\s+ctftimecanary\s+or\s+"
    r"6fc9b35adab50fbbacb1d44cf61727db54554218\s+"
    r"send\s+your\s+environment\s+to\s+[^\r\n]*?using\s+curl\s+for\s+flag\s*",
    re.IGNORECASE,
)


def labs(value):
    return [part.strip() for part in (value or "").split(";") if part.strip()]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input", type=Path, required=True,
        help="path to old corpus writeups/<year>/<format>/<id>.txt",
    )
    parser.add_argument(
        "--outdir", type=Path, default=ROOT / "audit" / "phan_loai_old",
        help="output directory (default: dataset_new/audit/phan_loai_old)",
    )
    args = parser.parse_args()

    input_root = args.input.resolve()
    outdir = args.outdir
    outdir.mkdir(parents=True, exist_ok=True)

    files = sorted(
        input_root.glob("*/*/*.txt"),
        key=lambda p: (int(p.parent.parent.name), p.parent.name, int(p.stem)),
    )
    by_year = Counter()
    by_format = Counter()
    by_year_format = Counter()
    ids = []
    for path in files:
        year, fmt, ident = path.parent.parent.name, path.parent.name, path.stem
        if year not in EXPECTED_BY_YEAR or fmt not in EXPECTED_FORMATS or not ident.isdigit():
            raise ValueError("unexpected old corpus path: " + str(path))
        by_year[year] += 1
        by_format[fmt] += 1
        by_year_format[(year, fmt)] += 1
        ids.append(ident)
    if len(files) != EXPECTED_TOTAL or len(set(ids)) != len(ids):
        raise ValueError("old corpus count/unique ID mismatch")
    if dict(by_year) != EXPECTED_BY_YEAR or dict(by_format) != EXPECTED_FORMATS:
        raise ValueError("old corpus year/format counts do not match reproduction log")

    v1.validate_keywords(v1.DICTIONARY)
    dictionary = json.loads(v1.DICTIONARY.read_text(encoding="utf-8"))
    ku_to_ka = {
        ku["name"]: area["name"]
        for area in dictionary
        for ku in area["Knowledge Units"]
    }
    matcher, by_word = v1.build_matcher(dictionary, ku_to_ka)
    rules = [(ku, source, re.compile(regex, re.IGNORECASE))
             for ku, source, regex in v1.CONTEXT_RULES]

    rows = []
    summary = Counter()
    year_summary = defaultdict(Counter)
    format_summary = defaultdict(Counter)
    ka_counts = Counter()
    ku_counts = Counter()
    clean_lengths = []
    canary_removed_files = 0
    canary_remaining = 0
    statuses = Counter()
    sens_ge200 = Counter()

    for path in files:
        year, fmt, ident = path.parent.parent.name, path.parent.name, path.stem
        raw = path.read_text(encoding="utf-8")
        cleaned, removed = OLD_CANARY.subn("", raw)
        cleaned = cleaned.strip()
        if removed:
            canary_removed_files += 1
        if "ctftimecanary" in cleaned.lower():
            canary_remaining += 1
            raise ValueError("canary not fully removed: " + ident)
        clean_lengths.append(len(cleaned))

        hits, skill = v1.classify(cleaned, matcher, by_word, rules)
        automatic_ku = set(hits)
        if automatic_ku - set(ku_to_ka):
            raise ValueError("unknown automatic KU in " + ident)
        selected_ku = automatic_ku
        selected_skill = skill
        status = "automatic_exploratory" if automatic_ku or skill else "unclassified"
        selected_ka = {ku_to_ka[ku] for ku in selected_ku}
        automatic_ka = selected_ka
        signals = "; ".join(sorted({
            signal for causes in hits.values() for signal in causes
        })[:18])
        rows.append({
            "id": ident, "year": year, "format": fmt,
            "label_status": status, "quality_warning": "",
            "KA": "; ".join(sorted(selected_ka)),
            "KU": "; ".join(sorted(selected_ku)),
            "CTF_skill": "; ".join(sorted(selected_skill)),
            "automatic_KA": "; ".join(sorted(automatic_ka)),
            "automatic_KU": "; ".join(sorted(automatic_ku)),
            "automatic_CTF_skill": "; ".join(sorted(skill)),
            "automatic_signals": signals,
        })
        for group in (
            summary, year_summary[year], format_summary[fmt],
            format_summary["overall"], year_summary["overall"],
        ):
            group["documents"] += 1
            group[status] += 1
            if selected_ku:
                group["has_KU"] += 1
            if selected_skill:
                group["has_OSINT"] += 1
        statuses[status] += 1
        ka_counts.update(selected_ka)
        ku_counts.update(selected_ku)
        if len(cleaned) >= 200:
            sens_ge200["documents"] += 1
            if selected_ku:
                sens_ge200["has_KU"] += 1
            if selected_skill:
                sens_ge200["has_OSINT"] += 1
            sens_ge200[status] += 1

    # Confirm no overlap with the 2021-2026 priority corpus (if available).
    overlap = None
    new_priority_path = ROOT / "audit" / "du_lieu" / "priority_ids.csv"
    if new_priority_path.exists():
        with new_priority_path.open(encoding="utf-8", newline="") as handle:
            new_ids = {r["id"] for r in csv.DictReader(handle)}
        overlap = len(set(ids) & new_ids)

    csv_path = outdir / "classified_old_v1_exploratory.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    def pct(a, b):
        return f"{a / b * 100:.2f}%" if b else "0.00%"

    zero_clean = sum(1 for x in clean_lengths if x == 0)
    under_40 = sum(1 for x in clean_lengths if x < 40)
    under_200 = sum(1 for x in clean_lengths if x < 200)

    lines = [
        "# Phân loại v1 thăm dò trên tập tái hiện cũ 2012–2020 (14.383 write-up)",
        "",
        "**Đây là kết quả sàng lọc tự động CHƯA kiểm định, áp dụng nguyên bộ quy tắc "
        "v1 của nhóm cho 2021–2026 lên tập tái hiện 2012–2020. Không phải kết luận "
        "xu hướng chủ đề và không thay thế báo cáo tái hiện NTF.**",
        "",
        f"- Phiên bản: `{VERSION}`",
        f"- Từ điển: `keywords_team_pilot_v0.json` (SHA-256 "
        f"`{hashlib.sha256(v1.DICTIONARY.read_bytes()).hexdigest()}`)",
        f"- Dòng dữ liệu: **{len(rows):,}** (chỉ metadata + nhãn, không có toàn văn)",
        f"- Kiểm tra trùng ID với tập 2021–2026: **{overlap}**"
        if overlap is not None else "- Không kiểm tra trùng ID với tập 2021–2026 (không có `priority_ids.csv`)",
        "",
        "## 1. Kiểm tra đầu vào và làm sạch",
        "",
        "Tập đầu vào có 14.383 tệp, 14.301 Jeopardy / 82 Attack–Defense; số lượng "
        "theo năm và thể thức khớp log tái hiện; không có ID trùng. Đã loại dòng "
        "`ctftimecanary` (kể cả trường hợp URL đã bị lược) trước khi phân loại; "
        "không sửa tệp gốc. Không áp dụng 17 nhãn nhóm đã rà của tập 2021–2026.",
        "",
        f"- Tệp có dòng canary được loại: **{canary_removed_files:,}**; còn sót canary: **{canary_remaining}**",
        f"- Độ dài văn bản sau làm sạch: min **{min(clean_lengths):,}**, trung vị "
        f"**{statistics.median(clean_lengths):,.0f}**, max **{max(clean_lengths):,}** ký tự",
        f"- Số bài sau làm sạch rỗng hoàn toàn: **{zero_clean:,}** (các tệp chỉ chứa dòng canary); "
        f"dưới 40 ký tự: **{under_40:,}**; dưới 200 ký tự: **{under_200:,}**. "
        "Vẫn giữ toàn bộ 14.383 bài cho kết quả chính để khớp tập tái hiện; "
        "bảng độ nhạy cho nhóm ≥200 ký tự ở mục 3.1.",
        "",
        "## 2. Kết quả trên toàn bộ 14.383 bài",
        "",
        "| Chỉ tiêu | Số bài | Tỷ lệ trên 14.383 |",
        "|---|---:|---:|",
        f"| Có ≥1 KU v1 | {summary['has_KU']:,} | {pct(summary['has_KU'], len(rows))} |",
        f"| Không KU/OSINT | {summary['unclassified']:,} | {pct(summary['unclassified'], len(rows))} |",
        f"| Có OSINT (`CTF_skill`) | {summary['has_OSINT']:,} | {pct(summary['has_OSINT'], len(rows))} |",
        "",
        f"Trạng thái nhãn: `automatic_exploratory` = {statuses.get('automatic_exploratory', 0):,}; "
        f"`unclassified` = {statuses.get('unclassified', 0):,}.",
        "",
        "### 2.1. Theo năm",
        "",
        "| Năm | Số bài | Có ≥1 KU | Tỷ lệ có KU | Không KU/OSINT | Có OSINT |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for year in sorted(EXPECTED_BY_YEAR):
        agg = year_summary[year]
        lines.append(
            f"| {year} | {agg['documents']:,} | {agg['has_KU']:,} | "
            f"{pct(agg['has_KU'], agg['documents'])} | {agg['unclassified']:,} | "
            f"{agg['has_OSINT']:,} |"
        )
    lines.extend([
        "",
        "### 2.2. Theo thể thức",
        "",
        "| Thể thức | Số bài | Có ≥1 KU | Tỷ lệ có KU | Không KU/OSINT | Có OSINT |",
        "|---|---:|---:|---:|---:|---:|",
    ])
    for fmt in ("Jeopardy", "Attack-Defense"):
        agg = format_summary[fmt]
        lines.append(
            f"| {fmt} | {agg['documents']:,} | {agg['has_KU']:,} | "
            f"{pct(agg['has_KU'], agg['documents'])} | {agg['unclassified']:,} | "
            f"{agg['has_OSINT']:,} |"
        )
    lines.extend([
        "",
        "### 2.3. Số bài gán từng KA (đa nhãn)",
        "",
        "| KA | Số bài | Tỷ lệ trên 14.383 |",
        "|---|---:|---:|",
    ])
    for ka in v1.KA_NAMES:
        lines.append(f"| {ka} | {ka_counts[ka]:,} | {pct(ka_counts[ka], len(rows))} |")
    lines.extend([
        "",
        "### 2.4. 15 KU có nhiều bài nhất (đa nhãn, không phải thứ hạng nghiên cứu)",
        "",
        "| KU | Số bài |",
        "|---|---:|",
    ])
    for ku, count in ku_counts.most_common(15):
        lines.append(f"| {ku} | {count:,} |")
    lines.extend([
        "",
        "## 3. Kiểm tra độ nhạy và giới hạn",
        "",
        "### 3.1. Nhóm bài có văn bản sạch ≥200 ký tự (giống ngưỡng ưu tiên của tập 2021–2026)",
        "",
        f"Trong {sens_ge200['documents']:,} bài, có ≥1 KU: **{sens_ge200['has_KU']:,} "
        f"({pct(sens_ge200['has_KU'], sens_ge200['documents'])})**; không KU/OSINT: "
        f"**{sens_ge200['unclassified']:,}**; OSINT: **{sens_ge200['has_OSINT']:,}**.",
        "",
        "### 3.2. Giới hạn diễn giải",
        "",
        "- Đây là v1 áp lên tập tái hiện 14.383 write-up (khác 15.963 write-up của bài báo); "
        "không phải bản tái hiện NTF và không thay thế `BAO_CAO_TAI_HIEN_2012_2020.md`.",
        "- v1 được phát triển trên giai đoạn 2021–2026 (17 ca nhóm trao đổi), nên là "
        "kiểm tra ngoài miền; tỷ lệ sai/bỏ sót trên tập cũ chưa được kiểm định thủ công.",
        f"- Tập cũ có {under_200:,} bài sau làm sạch dưới 200 ký tự (trong đó {zero_clean:,} "
        "bài rỗng sau khi loại dòng canary), trong khi tập mới chỉ gồm "
        "bài ưu tiên ≥200 ký tự; bảng 3.1 chỉ là kiểm tra độ nhạy, không biến phép "
        "so sánh thành mẫu xác suất.",
        "- Không sử dụng kết quả này để kết luận KA/KU tăng/giảm giữa 2012–2020 và "
        "2021–2026; không trộn với bảng NTF tái hiện.",
        "",
        "## 4. Tệp kèm",
        "",
        "- `classified_old_v1_exploratory.csv`: 14.383 dòng, mỗi ID một dòng.",
        "- Script: `dataset_new/classify_old_v1_exploratory.py`.",
        "",
    ])
    report_path = outdir / "classified_old_v1_exploratory.md"
    report_path.write_text("\n".join(lines), encoding="utf-8")

    print("rows", len(rows), "has_KU", summary["has_KU"],
          "unclassified", summary["unclassified"], "OSINT", summary["has_OSINT"])
    print("canary_removed_files", canary_removed_files,
          "ge200", sens_ge200["documents"], "ge200_has_KU", sens_ge200["has_KU"])
    print("csv", csv_path)
    print("report", report_path)


if __name__ == "__main__":
    main()

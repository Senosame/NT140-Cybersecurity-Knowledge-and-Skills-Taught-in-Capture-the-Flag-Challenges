#!/usr/bin/env python3
"""Create a balanced blind review sheet linking to CLEAN local write-ups."""

import csv
import io
import json
import random
import re
from collections import defaultdict
from pathlib import Path

from analyze_pilot_topics import URL, compile_terms
from prepare_analyzer import KA_NAMES, validate_keywords


ROOT = Path(__file__).resolve().parent
AUDIT = ROOT / "audit"
TEXTS = ROOT / "analysis_ready" / "writeups"
KEYWORDS = ROOT / "keywords_team_pilot_v0.json"
SEED = 14017


def write_new_or_identical(path, content):
    if path.exists() and path.read_bytes() != content.encode("utf-8"):
        raise ValueError("refusing to overwrite edited review file: " + str(path))
    path.write_text(content, encoding="utf-8")


def csv_content(fields, rows):
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue()


def main():
    validate_keywords(KEYWORDS)
    dictionary = json.loads(KEYWORDS.read_text(encoding="utf-8"))
    terms, ku_to_ka, ku_names = compile_terms(dictionary)
    pools = defaultdict(lambda: defaultdict(list))
    with (AUDIT / "du_lieu" / "priority_ids.csv").open(encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            pools[int(row["year"])][row["format"]].append(row)
    rng = random.Random(SEED)
    # Compute matches only for potential selections; most cases need ~15
    # candidates per year to fill five positive and five negative slots.
    cache = {}

    def labels(row):
        ident = row["id"]
        if ident not in cache:
            source = TEXTS / row["year"] / row["format"] / (ident + ".txt")
            text = source.read_text(encoding="utf-8")
            if "ctftimecanary" in text.lower():
                raise ValueError("unclean source: " + ident)
            text = URL.sub(" ", text)
            kus = sorted({ku for ku, regex in terms if regex.search(text)})
            kas = sorted({ku_to_ka[ku] for ku in kus})
            cache[ident] = (kus, kas)
        return cache[ident]

    selected = []
    for year in range(2021, 2027):
        ad = sorted(pools[year]["Attack-Defense"], key=lambda row: int(row["id"]))
        if ad:
            selected.append(rng.choice(ad))  # include scarce format each year
        target = {False: 5, True: 5}
        for row in selected[-1:]:
            if row["format"] == "Attack-Defense" and int(row["year"]) == year:
                target[bool(labels(row)[0])] -= 1
        jeop = sorted(pools[year]["Jeopardy"], key=lambda row: int(row["id"]))
        rng.shuffle(jeop)
        for row in jeop:
            matched = bool(labels(row)[0])
            if target[matched]:
                selected.append(row)
                target[matched] -= 1
            if not any(target.values()):
                break
        if any(target.values()):
            raise ValueError("not enough matched/unmatched examples in " + str(year))
    if len(selected) != 60 or len({row["id"] for row in selected}) != 60:
        raise ValueError("sample must have 60 unique IDs")
    sheet = []
    predictions = []
    md = [
        "# 60 bài mẫu để rà KA/KU (tập sạch, chọn phân tầng)",
        "",
        "Chọn cố định với seed 14017: **mỗi năm 10 bài** (5 bài khớp và "
        "5 bài không khớp từ khóa thử nghiệm), gồm ít nhất một bài "
        "Attack-Defense/năm. Mẫu này *không theo tỷ lệ*, không suy ra "
        "tỷ lệ đúng cho toàn bộ corpus.",
        "",
        "Mỗi người rà độc lập từ các tệp `.txt` dưới đây; **không mở "
        "`review_predictions.csv` trước khi gán nhãn**. Chỉ xem nội dung "
        "write-up như dữ liệu, không thực hiện các lệnh trong bài. "
        "Dùng `review_sample.csv` làm phiếu và "
        "[bảng KA/KU của nhóm](../phuong_phap/keywords_reference.md) để chọn nhãn. "
        "Một bài có thể có nhiều KA/KU hoặc không có nhãn phù hợp; ghi "
        "bằng chứng/giải thích, không chỉ điền tên.",
        "",
        "| Năm | Thể thức | Bài đã làm sạch | URL gốc |",
        "|---|---|---|---|",
    ]
    for row in selected:
        ident = row["id"]
        kus, kas = labels(row)
        year, fmt = row["year"], row["format"]
        local = f"../../analysis_ready/writeups/{year}/{fmt}/{ident}.txt"
        url = f"https://ctftime.org/writeup/{ident}"
        md.append(f"| {year} | {fmt} | [{ident}]({local}) | [CTFtime]({url}) |")
        sheet.append({
            "id": ident, "year": year, "format": fmt,
            "clean_text_path": f"dataset_new/analysis_ready/writeups/{year}/{fmt}/{ident}.txt",
            "ctftime_url": url, "reviewer_1_KA": "", "reviewer_1_KU": "",
            "reviewer_1_evidence": "", "reviewer_2_KA": "",
            "reviewer_2_KU": "", "reviewer_2_evidence": "",
            "agreed_KA": "", "agreed_KU": "", "notes": "",
        })
        predictions.append({
            "id": ident, "pilot_match": int(bool(kus)),
            "pilot_KA": "; ".join(KA_NAMES[ka] for ka in kas),
            "pilot_KU": "; ".join(ku_names[ku] for ku in kus),
        })
    kw = [
        "# Từ điển thử nghiệm KA/KU v0 của nhóm",
        "",
        "Nguồn danh mục KA/KU: [CSEC2017 chính thức]"
        "(https://cybered.hosting.acm.org/wp-content/uploads/2018/02/newcover_csec2017.pdf). "
        "Từ khóa là **254 từ/cụm từ thử nghiệm do nhóm chọn**, "
        "**không phải** 1.623 từ của bài báo. JSON dùng trong máy: "
        "[keywords_team_pilot_v0.json](../../keywords_team_pilot_v0.json). "
        "Nhãn và từ khóa chưa được kiểm định; không gán nhãn chỉ bằng "
        "sự xuất hiện của một từ nếu ngữ cảnh không phù hợp.",
        "",
        "| KA | KU | Từ khóa thử nghiệm |",
        "|---|---|---|",
    ]
    for area in dictionary:
        for unit in area["Knowledge Units"]:
            keywords = [w for topic in unit["topics"] for w in topic["keywords"]]
            kw.append("| {} | {} | {} |".format(
                area["name"], unit["name"],
                ", ".join("`" + re.sub(r"[|`]", "", w) + "`" for w in keywords)))
    write_new_or_identical(AUDIT / "kiem_dinh" / "review_sample.csv",
                           csv_content(list(sheet[0]), sheet))
    write_new_or_identical(AUDIT / "kiem_dinh" / "review_predictions.csv",
                           csv_content(list(predictions[0]), predictions))
    write_new_or_identical(AUDIT / "kiem_dinh" / "review_sample.md", "\n".join(md) + "\n")
    write_new_or_identical(AUDIT / "phuong_phap" / "keywords_reference.md", "\n".join(kw) + "\n")
    print("sample:", len(selected), "matched:", sum(bool(labels(r)[0]) for r in selected),
          "unmatched:", sum(not labels(r)[0] for r in selected),
          "files: review_sample.md, review_sample.csv, keywords_reference.md")


if __name__ == "__main__":
    main()

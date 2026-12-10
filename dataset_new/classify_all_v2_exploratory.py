#!/usr/bin/env python3
"""Versioned follow-up on the fixed v1 CSV: targeted coverage and quality rules.

v2 changes are limited and interpretable; neither v1 nor v0 files are edited.
Do not interpret a higher coverage number as higher classification accuracy.
"""

import csv
import io
import re
from collections import Counter
from pathlib import Path

from analyze_pilot_topics import URL
from classify_all_v1_exploratory import LOW_QUALITY_REVIEW, save_new_or_identical


ROOT = Path(__file__).resolve().parent
AUDIT = ROOT / "audit"
TEXTS = ROOT / "analysis_ready" / "writeups"
SOURCE = AUDIT / "phan_loai" / "classified_all_v1_exploratory.csv"
REVIEWED = AUDIT / "kiem_dinh" / "group_reviewed_cases.csv"
TARGET = AUDIT / "phan_loai" / "classified_all_v2_exploratory.csv"
REPORT = AUDIT / "phan_loai" / "classified_all_v2_exploratory.md"
VERSION = "team_rules_v2_exploratory_2026-12-09"

# Review a held-out, independently annotated sample before claiming
# either these additions OR the v1 rules improve classification.
RULES = (
    ("Implementation", "sqli_abbreviation",
     r"(?<!\w)sqli(?!\w)"),
    ("Implementation", "open_redirect_exploit",
     r"\bopen redirect\b[\s\S]{0,250}\b(?:exploit|bypass|vulnerab|"
     r"redirect|payload)\b"),
    ("Implementation", "sql_string_concatenation_exploit",
     r"\b(?:sql|sqlite)\b[\s\S]{0,150}\b(?:string concatenation|"
     r"concatenat\w*)\b[\s\S]{0,350}\b(?:defect|exploit|attack|"
     r"flag.read|injection|vulnerab)\b"),
    ("Implementation", "admin_filter_bypass",
     r"\b(?:isAdmin|password\[\])\b[\s\S]{0,240}"
     r"\b(?:bypass|comparison|nodejs|node\.js)\b"),
    ("System Access", "admin_filter_access_bypass",
     r"\b(?:isAdmin|password\[\])\b[\s\S]{0,240}\bbypass\b"),
    ("Implementation", "zh_injection_with_action",
     r"(?:盲注|注入)[\s\S]{0,140}(?:利用|构造|漏洞|执行|提取|时间|"
     r"payload|二分)|(?:利用|构造|漏洞|payload)[\s\S]{0,140}"
     r"(?:盲注|注入)"),
)
OSINT_SOURCE = re.compile(
    r"\b(?:google maps|google lens|google street view|shodan|whois|"
    r"reverse image search)\b", re.IGNORECASE,
)
OSINT_ACTION = re.compile(
    r"\b(?:search\w*|look\w* up|investigat\w*|locat\w*|identif\w*|"
    r"find|found|discover\w*|trace\w*|profile|compare\w*)\b",
    re.IGNORECASE,
)


def unpack(value):
    return {part.strip() for part in value.split(";") if part.strip()}


def main():
    with SOURCE.open(encoding="utf-8", newline="") as handle:
        previous = list(csv.DictReader(handle))
    with REVIEWED.open(encoding="utf-8", newline="") as handle:
        reviewed = {r["id"]: r for r in csv.DictReader(handle)}
    if len(previous) != 7744 or len({r["id"] for r in previous}) != 7744:
        raise ValueError("v1 corpus size or IDs changed")
    compiled = [(ku, name, re.compile(pattern, re.IGNORECASE))
                for ku, name, pattern in RULES]
    import json
    dictionary = json.loads((ROOT / "keywords_team_pilot_v0.json").read_text(encoding="utf-8"))
    ku_ka = {ku["name"]: area["name"] for area in dictionary
             for ku in area["Knowledge Units"]}
    output = []
    diff = Counter()
    for old in previous:
        ident = old["id"]
        text = (TEXTS / old["year"] / old["format"] /
                (ident + ".txt")).read_text(encoding="utf-8")
        if "ctftimecanary" in text.lower():
            raise ValueError("unsanitized input: " + ident)
        text = URL.sub(" ", text)
        ku = unpack(old["automatic_KU"])
        skill = unpack(old["automatic_CTF_skill"])
        signals = unpack(old["automatic_signals"])
        changes = []
        for label, rule, regex in compiled:
            if regex.search(text) and label not in ku:
                ku.add(label)
                signals.add("rule:v2_" + rule)
                changes.append("v2_" + rule)
        if OSINT_SOURCE.search(text) and OSINT_ACTION.search(text) and "OSINT" not in skill:
            skill.add("OSINT")
            signals.add("rule:v2_public_source_search")
            changes.append("v2_public_source_search")
        quality = old["quality_warning"]
        if ident in LOW_QUALITY_REVIEW:
            # Known summaries/link stubs should not masquerade as confirmed
            # full write-ups even if they happen to mention a strong keyword.
            ku.clear()
            skill.clear()
            signals.clear()
            changes.append("exclude_known_summary_or_link")
            quality = "needs_full_text_review"
        selected_ku, selected_skill = ku, skill
        status = "automatic_exploratory" if ku or skill else "unclassified"
        if quality == "needs_full_text_review":
            status = "needs_full_text_review"
        if ident in reviewed:
            selected_ku = unpack(reviewed[ident]["KU"])
            selected_skill = unpack(reviewed[ident]["CTF_skill"])
            status = "group_reviewed_not_independent"
        selected_ka = {ku_ka[name] for name in selected_ku}
        automatic_ka = {ku_ka[name] for name in ku}
        if old["KU"] != "; ".join(sorted(selected_ku)) or old["CTF_skill"] != "; ".join(sorted(selected_skill)):
            diff["changed_final_labels"] += 1
        if old["label_status"] == "unclassified" and (selected_ku or selected_skill):
            diff["previously_unclassified_now_flagged"] += 1
        if changes:
            diff["triggered_v2_rule_or_filter"] += 1
        output.append({
            "id": ident, "year": old["year"], "format": old["format"],
            "label_status": status, "quality_warning": quality,
            "KA": "; ".join(sorted(selected_ka)),
            "KU": "; ".join(sorted(selected_ku)),
            "CTF_skill": "; ".join(sorted(selected_skill)),
            "automatic_KA": "; ".join(sorted(automatic_ka)),
            "automatic_KU": "; ".join(sorted(ku)),
            "automatic_CTF_skill": "; ".join(sorted(skill)),
            "automatic_signals": "; ".join(sorted(signals)[:18]),
            "v2_changes": "; ".join(changes),
        })
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=list(output[0]))
    writer.writeheader()
    writer.writerows(output)
    save_new_or_identical(TARGET, stream.getvalue())
    counts = Counter(row["label_status"] for row in output)
    labelled = sum(bool(row["KU"]) for row in output)
    osint = sum(row["CTF_skill"] == "OSINT" for row in output)
    report = [
        "# Phân loại thăm dò v2 — bảng từng bài, CHƯA kiểm định",
        "",
        f"Phiên bản `{VERSION}`. Bắt đầu từ bảng v1 đóng băng; "
        "chỉ thêm quy tắc có ngữ cảnh cho `SQLi`, vượt kiểm tra admin, "
        "SQL nối chuỗi, open redirect và một số cách mô tả injection bằng "
        "tiếng Trung; nhận diện thêm tra cứu nguồn công khai. Bốn ID đã biết "
        "chỉ là tóm tắt/liên kết được chuyển sang `needs_full_text_review` "
        "thay vì tự động gán KU. Giữ nguyên 17 nhãn nhóm đã trao đổi. "
        "Đầu ra `classified_all_v2_exploratory.csv` gồm **7.744 dòng**, "
        "không phải 7.744 nhãn đúng. V0/v1 không bị sửa.",
        "",
        "## Độ phủ (không phải độ chính xác)",
        "",
        f"- Có ≥1 KU: **{labelled}/7.744** ({labelled / 7744 * 100:.2f}%).",
        f"- Có OSINT riêng: **{osint}/7.744** ({osint / 7744 * 100:.2f}%).",
        f"- Không nhãn KU/OSINT theo quy tắc: **{counts['unclassified']}**; "
        f"cần xem toàn văn trước khi gán: **{counts['needs_full_text_review']}**.",
        f"- Nhãn nhóm đã trao đổi: **{counts['group_reviewed_not_independent']}**; "
        f"nhãn chỉ do máy gợi ý: **{counts['automatic_exploratory']}**.",
        f"- So với v1, **{diff['changed_final_labels']}** bài đổi nhãn; "
        f"**{diff['previously_unclassified_now_flagged']}** bài trước đó "
        "không nhãn nay có gợi ý. Đây KHÔNG phải số bài được sửa đúng.",
        "",
        "Tính bảng KA/KU theo năm và toàn tập bằng "
        "`python -B dataset_new/summarize_classifications.py v2` "
        "→ `audit/phan_loai/v2_percentages.csv`. V1: lệnh tương tự với `v1`.",
        "",
        "## Giới hạn bắt buộc khi trình bày",
        "",
        "- Phần lớn nhãn là từ khóa/quy tắc tự động và có thể bỏ sót hoặc gán nhầm; "
        "các ca dùng để viết v2 **không phải** tập kiểm tra độc lập.",
        "- `prevalence_all_pct` của bảng tỷ lệ là **tỷ lệ bài có nhãn trên "
        "7.744 bài**, cho phép đa nhãn nên các tỷ lệ KA không cộng thành 100%.",
        "- `mean_equal_label_share_among_KU_articles_pct` chia đều một "
        "điểm cho các KU của một bài **trong các bài có KU**; tổng các KA "
        "xấp xỉ 100%, nhưng **không phải tỷ trọng từ khóa** như bài báo. "
        "Không so tỷ lệ v1/v2 với tỷ lệ bài báo như cùng phép đo.",
        "- OSINT là nhãn kỹ năng ngoài 55 KU; câu chỉ nhắc từ khóa trong đề "
        "hay ngữ cảnh phủ định có thể còn gây sai; cần kiểm tra bằng mẫu "
        "ngẫu nhiên, người đọc độc lập và đánh giá lỗi trước khi kết luận.",
        "",
    ]
    save_new_or_identical(REPORT, "\n".join(report))
    print("v2 rows", len(output), "with_KU", labelled, "OSINT", osint,
          "unclassified", counts["unclassified"],
          "needs_full_text_review", counts["needs_full_text_review"],
          "changed", diff["changed_final_labels"])
    print("outputs", TARGET, REPORT)


if __name__ == "__main__":
    main()

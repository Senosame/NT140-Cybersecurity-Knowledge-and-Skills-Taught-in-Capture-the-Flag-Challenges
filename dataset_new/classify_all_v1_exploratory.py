#!/usr/bin/env python3
"""Versioned exploratory classification of EVERY clean priority write-up.

Keep pilot v0 intact. This is a rule-based, unvalidated screening result,
not a CSEC2017 gold standard and not the 2020 paper's method.
"""

import csv
import hashlib
import io
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

from analyze_pilot_topics import URL
from prepare_analyzer import KA_NAMES, validate_keywords


ROOT = Path(__file__).resolve().parent
AUDIT = ROOT / "audit"
CORPUS = ROOT / "analysis_ready" / "writeups"
DICTIONARY = ROOT / "keywords_team_pilot_v0.json"
REVIEWED = AUDIT / "kiem_dinh" / "group_reviewed_cases.csv"
OUTPUT = AUDIT / "phan_loai" / "classified_all_v1_exploratory.csv"
REPORT = AUDIT / "phan_loai" / "classified_all_v1_exploratory.md"
VERSION = "team_rules_v1_exploratory_2026-12-09"

# Explicit additions from the reviewed cases. These are not CSEC2017's
# unpublished keywords; terms are interpreted by the context rules below.
EXTRA_TERMS = {
    "Digital Forensics": (
        "PCAP", "Wireshark", "EXIF", "exiftool", "mkvextract",
        "steganography", "steganalysis", "zsteg", "memory forensics",
        "forensic investigation",
    ),
    "Component Reverse Engineering": (
        "disassemble", "disassembly", "decompiled", "decompiler",
        "Cutter", "angr", "netlist", "reverse engineer",
    ),
    "Implementation": (
        "SSRF", "server-side request forgery", "MongoDB injection",
        "NoSQL injection", "XSS", "SSTI", "template injection",
        "directory traversal", "path traversal", "file inclusion",
        "buffer overflow", "bufferoverflow", "use-after-free",
    ),
    "System Access": (
        "privilege escalation", "authentication bypass",
        "broken access control", "access control bypass",
    ),
    "Data Integrity and Authentication": (
        "JWT secret", "forged JWT", "forge a JWT", "JWT forgery",
    ),
    "Cryptanalysis": ("discrete logarithm", "discrete log", "known plaintext"),
    "Network Implementations": ("port knocking", "TCP SYN sequence"),
}

# A topic word alone is not enough for these reviewed CTF-specific cases.
CONTEXT_RULES = (
    ("Digital Forensics", "artifact_forensics",
     r"\b(?:pcap|wireshark|exiftool|exif|mkvextract|zsteg|steganograph\w*|memory dump|"
     r"forensic\w*|\.dmp\b|file carving)\b"),
    ("Digital Forensics", "tablet_artifacts",
     r"\b(?:sms\.db|notestore\.sqlite|dwm\.exe\.dmp)\b"),
    ("Digital Forensics", "dns_history_extended",
     r"\b(?:dns history|historical dns|securitytrails)\b"),
    ("Component Reverse Engineering", "static_binary_inspection",
     r"\b(?:strings|grep|ghidra|ida pro|cutter|disassembl\w*|decompil\w*|opcode|netlist)\b"
     r"[\s\S]{0,120}\b(?:elf|binary|assembly|opcode|netlist|verilog|flag)\b|"
     r"\b(?:elf|binary|assembly|opcode|netlist|verilog)\b[\s\S]{0,120}"
     r"\b(?:strings|ghidra|ida pro|cutter|disassembl\w*|decompil\w*|opcode|netlist)\b"),
    ("Implementation", "web_content_discovery_extended",
     r"\brobots\.txt\b[\s\S]{0,350}\b(?:tobors\.txt|webcrawler|crawl\w*)\b"),
    ("Implementation", "web_exploit",
     r"\b(?:ssrf|server.side request forgery|sql injection|nosql injection|"
     r"mongodb injection|xss|cross.site scripting|ssti|template injection|"
     r"path traversal|directory traversal|local file inclusion|lfi)\b"),
    ("System Access", "auth_bypass",
     r"\b(?:privilege escalation|authentication bypass|login bypass|"
     r"broken access control|access control bypass|forg(?:e|ed|ing) (?:a |an )?jwt)\b"),
    ("Data Integrity and Authentication", "jwt_weak_secret",
     r"\b(?:jwt secret|forg(?:e|ed|ing) (?:a |an )?jwt|hardcoded jwt)\b"),
    ("Network Implementations", "syn_replay",
     r"\b(?:pcap|port knock\w*)\b[\s\S]{0,250}\b(?:tcp|syn)\b[\s\S]{0,100}"
     r"\b(?:replay|repeat|reproduce|sequence|s[eé]quence)\b"),
    ("Cryptography", "ctf_basic_encoding_extended",
     r"\b(?:base64|base26|base727|hex(?:adecimal)?|space.?tab|binary encoding)\b"
     r"[\s\S]{0,100}\b(?:decod\w*|convert\w*|flag|cipher|encode\w*)\b|"
     r"\b(?:decod\w*|convert\w*)\b[\s\S]{0,100}"
     r"\b(?:base64|base26|base727|hexadecimal|binary encoding)\b"),
    ("Cryptanalysis", "recover_xor_key",
     r"\b(?:xor|cipher)\b[\s\S]{0,170}\b(?:recover|revert|derive|break|"
     r"keybuffer|key)\b[\s\S]{0,110}\b(?:key|xor|flag|cipher)\b"),
)
OSINT = re.compile(
    r"\b(?:reverse image search|wayback machine|securitytrails|dns history|"
    r"historical dns|geolocat\w*|osint|open.source intelligence)\b",
    re.IGNORECASE,
)
OSINT_ACTION = re.compile(
    r"\b(?:search\w*|look\w* up|investigat\w*|locat\w*|identif\w*|"
    r"discover\w*|find|found|archiv\w*|histor\w*|profile|"
    r"reverse image|tra cứu|tìm kiếm)\b",
    re.IGNORECASE,
)
NEGATED_FUZZING = re.compile(
    r"\b(?:no|without|not|never)\b[^.!?\n]{0,55}\bfuzzing\b",
    re.IGNORECASE,
)
LOW_QUALITY_REVIEW = {"28981", "32341", "34143", "39074"}


def labels(value):
    return {part.strip() for part in value.split(";") if part.strip()}


def save_new_or_identical(path, content):
    if path.exists() and path.read_bytes() != content.encode("utf-8"):
        raise ValueError("refusing to overwrite edited result: " + str(path))
    path.write_text(content, encoding="utf-8")


def build_matcher(dictionary, ku_to_ka):
    by_word = {}
    for area in dictionary:
        for unit in area["Knowledge Units"]:
            for topic in unit["topics"]:
                for term in topic["keywords"]:
                    by_word.setdefault(term.casefold(), set()).add(unit["name"])
    for ku, terms in EXTRA_TERMS.items():
        if ku not in ku_to_ka:
            raise ValueError("invalid extra KU: " + ku)
        for term in terms:
            by_word.setdefault(term.casefold(), set()).add(ku)
    choices = sorted(by_word, key=lambda term: (-len(term), term))
    pattern = re.compile(
        r"(?<!\w)(?:" +
        "|".join(r"\s+".join(re.escape(part) for part in word.split())
                 for word in choices) +
        r")(?!\w)",
        re.IGNORECASE,
    )
    return pattern, by_word


def classify(text, matcher, by_word, rules):
    clean = URL.sub(" ", text)
    hits = defaultdict(set)
    for match in matcher.finditer(clean):
        word = " ".join(match.group().casefold().split())
        for ku in by_word[word]:
            # Negation in ordinary prose should not be evidence of testing.
            if word == "fuzzing" and NEGATED_FUZZING.search(
                    clean[max(0, match.start() - 60):match.end()]):
                continue
            hits[ku].add("term:" + word)
    for ku, source, regex in rules:
        if regex.search(clean):
            hits[ku].add("rule:" + source)

    lower = clean.casefold()
    # These are false positives on known reviewed contexts; they do NOT
    # claim to solve general semantic disambiguation for other documents.
    if ("forensics/tablet" in lower or "memory dump" in lower) and (
            hits.get("Cryptography", set()) <= {"term:decrypt", "term:rsa"}):
        hits.pop("Cryptography", None)
    if "ssrf" in lower and "rot13" in lower and (
            hits.get("Cryptography", set()) <= {"term:cipher"}):
        hits.pop("Cryptography", None)
    skill = {"OSINT"} if OSINT.search(clean) and OSINT_ACTION.search(clean) else set()
    return hits, skill


def main():
    validate_keywords(DICTIONARY)
    dictionary = json.loads(DICTIONARY.read_text(encoding="utf-8"))
    ku_to_ka = {
        ku["name"]: area["name"]
        for area in dictionary
        for ku in area["Knowledge Units"]
    }
    matcher, by_word = build_matcher(dictionary, ku_to_ka)
    rules = [(ku, source, re.compile(regex, re.IGNORECASE))
             for ku, source, regex in CONTEXT_RULES]
    with (AUDIT / "du_lieu" / "priority_ids.csv").open(encoding="utf-8", newline="") as handle:
        priority = list(csv.DictReader(handle))
    with REVIEWED.open(encoding="utf-8", newline="") as handle:
        reviewed = {row["id"]: row for row in csv.DictReader(handle)}
    if len(priority) != 7744 or len({r["id"] for r in priority}) != len(priority):
        raise ValueError("priority corpus changed; inspect before running")
    if not set(reviewed) <= {r["id"] for r in priority}:
        raise ValueError("reviewed IDs are not in the priority corpus")

    rows = []
    summary = defaultdict(lambda: Counter())
    ka_counts = Counter()
    ku_counts = Counter()
    for row in priority:
        ident, year, fmt = row["id"], row["year"], row["format"]
        source = CORPUS / year / fmt / (ident + ".txt")
        text = source.read_text(encoding="utf-8")
        if "ctftimecanary" in text.lower():
            raise ValueError("unsanitized input: " + ident)
        hits, skill = classify(text, matcher, by_word, rules)
        automatic_ku = set(hits)
        if automatic_ku - set(ku_to_ka):
            raise ValueError("unknown automatic KU in " + ident)
        selected_ku = automatic_ku
        selected_skill = skill
        status = "automatic_exploratory" if automatic_ku or skill else "unclassified"
        if ident in reviewed:
            chosen = reviewed[ident]
            selected_ku = labels(chosen["KU"])
            selected_skill = labels(chosen["CTF_skill"])
            if selected_ku - set(ku_to_ka) or selected_skill - {"OSINT"}:
                raise ValueError("bad reviewed label: " + ident)
            if {ku_to_ka[ku] for ku in selected_ku} != labels(chosen["KA"]):
                raise ValueError("reviewed KA/KU inconsistent: " + ident)
            status = "group_reviewed_not_independent"
        selected_ka = {ku_to_ka[ku] for ku in selected_ku}
        automatic_ka = {ku_to_ka[ku] for ku in automatic_ku}
        warning = "short_or_link_review_required" if ident in LOW_QUALITY_REVIEW else ""
        if ident == "36363":
            warning = "truncated_short_text_review_required"
        rows.append({
            "id": ident, "year": year, "format": fmt,
            "label_status": status, "quality_warning": warning,
            "KA": "; ".join(sorted(selected_ka)),
            "KU": "; ".join(sorted(selected_ku)),
            "CTF_skill": "; ".join(sorted(selected_skill)),
            "automatic_KA": "; ".join(sorted(automatic_ka)),
            "automatic_KU": "; ".join(sorted(automatic_ku)),
            "automatic_CTF_skill": "; ".join(sorted(skill)),
            "automatic_signals": "; ".join(
                sorted({signal for causes in hits.values() for signal in causes})[:18]),
        })
        for group in ("overall", year, f"{year}/{fmt}"):
            summary[group]["documents"] += 1
            summary[group][status] += 1
            if selected_ku:
                summary[group]["has_KU"] += 1
            if selected_skill:
                summary[group]["has_OSINT"] += 1
        for ka in selected_ka:
            ka_counts[ka] += 1
        for ku in selected_ku:
            ku_counts[ku] += 1
    out = io.StringIO(newline="")
    writer = csv.DictWriter(out, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
    save_new_or_identical(OUTPUT, out.getvalue())

    report = [
        "# Phân loại thử nghiệm v1 — toàn bộ 7.744 bài ứng viên sạch",
        "",
        f"Phiên bản: `{VERSION}`; từ điển đầu vào: "
        f"`keywords_team_pilot_v0.json` (SHA-256 "
        f"`{hashlib.sha256(DICTIONARY.read_bytes()).hexdigest()}`); "
        "quy tắc bổ sung: `classify_all_v1_exploratory.py`. Chạy lại bằng "
        "`python -B dataset_new/classify_all_v1_exploratory.py`.",
        "",
        "**Đây là sàng lọc tự động CHƯA kiểm định**, không phải tái hiện từ "
        "điển/thuật toán của bài báo. Tất cả 7.744 ID đều có một dòng trong "
        "`classified_all_v1_exploratory.csv`, kể cả bài không gán được nhãn. "
        "Các nhãn nhóm chọn thủ công chỉ ghi đè trên 17 ID ở "
        "`../kiem_dinh/group_reviewed_cases.csv` và được đánh dấu "
        "`group_reviewed_not_independent`; không phải nhãn chuẩn độc lập. "
        "OSINT nằm ở cột kỹ năng riêng, **không phải KU thứ 56**.",
        "",
        "## Độ phủ theo năm (đây KHÔNG phải precision/recall)",
        "",
        "| Năm | Ứng viên | Có ≥1 KU | Không KU/OSINT | Có OSINT | Nhóm đã rà |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for group in ("overall", *(str(year) for year in range(2021, 2027))):
        agg = summary[group]
        report.append(
            f"| {group} | {agg['documents']} | {agg['has_KU']} | "
            f"{agg['unclassified']} | {agg['has_OSINT']} | "
            f"{agg['group_reviewed_not_independent']} |"
        )
    report.extend([
        "",
        "**Lưu ý mẫu số:** `Không KU/OSINT` chỉ đếm dòng không có cả hai "
        "lớp nhãn; có thể có OSINT nhưng không KU. Mỗi bài có thể có nhiều KU. "
        "Một từ khớp không chứng minh kỹ thuật đó được sử dụng; ví dụ câu "
        "phủ định và phần đề bài vẫn có thể gây dương tính giả.",
        "",
        "## Số bài gán từng KA (đa nhãn, chỉ để rà độ hợp lý)",
        "",
        "| KA | Số bài |",
        "|---|---:|",
    ])
    for ka in KA_NAMES:
        report.append(f"| {ka} | {ka_counts[ka]} |")
    report.extend([
        "",
        "## 15 KU có nhiều bài nhất (KHÔNG phải thứ hạng nghiên cứu)",
        "",
        "| KU | Số bài |",
        "|---|---:|",
    ])
    for ku, count in ku_counts.most_common(15):
        report.append(f"| {ku} | {count} |")
    report.extend([
        "",
        "## Ranh giới phương pháp",
        "",
        "- Bản v0 (`pilot_ka.csv`, `pilot_ku.csv`) được giữ nguyên; không "
        "so trực tiếp số v0/v1 như thước đo chất lượng. 17 bài đã xem có "
        "tham gia hình thành quy tắc v1, **không được dùng làm tập kiểm tra độc lập**.",
        "- Quy tắc mở rộng cho encoding→Cryptography, DNS history→Digital "
        "Forensics và web content discovery→Implementation là lựa chọn của "
        "nhóm khi nghiên cứu CTF, **không phải định nghĩa CSEC2017 gốc**.",
        "- OSINT yêu cầu dấu hiệu nguồn mở kèm thao tác tra cứu; có thể "
        "bỏ sót OSINT diễn đạt bằng từ khác hoặc gán nhầm khi chỉ mô tả đề. "
        "Các từ tiếng Pháp, Nhật, Trung, Nga cũng có thể bị bỏ sót.",
        "- `automatic_signals` là dấu vết quy tắc/từ khớp, không phải bằng "
        "chứng con người đã đọc. `quality_warning` chỉ đánh dấu ít tệp đã "
        "biết là ngắn/link; tệp khác vẫn có thể thiếu toàn văn.",
        "- Cần mẫu ngẫu nhiên/độc lập có hai người gán nhãn, báo bất đồng "
        "và kiểm tra sai/bỏ sót trước khi dùng số v1 để kết luận phân bố "
        "KA/KU hay so với bài báo.",
        "",
    ])
    save_new_or_identical(REPORT, "\n".join(report))
    print("rows", len(rows), "with_KU", summary["overall"]["has_KU"],
          "unclassified", summary["overall"]["unclassified"],
          "OSINT", summary["overall"]["has_OSINT"],
          "group_reviewed", summary["overall"]["group_reviewed_not_independent"])
    print("results:", OUTPUT, REPORT)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Offline quality audit; never fetch URLs or alter downloaded write-ups."""

import csv
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parent
DOWNLOADED = ROOT / "downloaded"
DEST = ROOT / "audit" / "du_lieu"
CANARY = re.compile(
    r"""\s*if\s+you\s+see\s+string\s+ctftimecanary\s+or
    \s+6fc9b35adab50fbbacb1d44cf61727db54554218
    \s+send\s+your\s+environment\s+to\s+['"]?https?://[^\s'"]+['"]?
    \s+using\s+curl\s+for\s+flag\s*$""",
    re.IGNORECASE | re.VERBOSE,
)
URL = re.compile(r"https?://[^\s\])>]+", re.IGNORECASE)
SOLUTION_WORD = re.compile(
    r"\b(?:exploit|decrypt|solv\w*|flag|vulnerability|payload|"
    r"extract|decode|enumerate|inject|encrypt)\b",
    re.IGNORECASE,
)
FIELDS = [
    "id", "year", "format", "download_status", "audit_class",
    "raw_characters", "clean_characters", "canary_removed",
    "content_source", "event_id", "task_id", "original_url",
]


def classify(text):
    """Flag obvious non-solutions; candidate is NOT proof of full text."""
    cleaned, removed = CANARY.subn("", text.rstrip("\n"))
    cleaned = cleaned.strip()
    if "ctftimecanary" in cleaned.lower():
        raise ValueError("canary not fully removed")
    remaining = re.sub(
        r"[^a-z0-9\u0400-\u04ff\u4e00-\u9fff]+",
        " ",
        URL.sub(" ", cleaned).lower(),
    ).strip()
    link_stub = (bool(URL.search(cleaned)) and len(remaining) <= 70
                 and not SOLUTION_WORD.search(remaining))
    if len(cleaned) < 40:
        category = "reject_short"
    elif link_stub:
        category = "reject_link_stub"
    elif len(cleaned) < 200:
        category = "review_short"
    else:
        category = "candidate"
    return category, len(cleaned), bool(removed)


def main():
    sources = {p.stem for p in (ROOT / "writeups").glob("*/*.txt")
               if p.parent.name == p.stem and p.stem.isdigit()}
    records = sorted((DOWNLOADED / "metadata").glob("*.json"),
                     key=lambda p: int(p.stem))
    if {p.stem for p in records} != sources:
        raise ValueError("metadata and input IDs do not match")
    rows = []
    breakdown = defaultdict(Counter)
    for path in records:
        record = json.loads(path.read_text(encoding="utf-8"))
        if record["id"] != path.stem:
            raise ValueError("metadata ID mismatch: " + path.name)
        year = record.get("year", "unknown")
        fmt = record.get("format", "unknown")
        status = record["status"]
        category = "not_downloaded"
        clean_len = ""
        removed = False
        if status in ("ok", "already_exists"):
            text_file = DOWNLOADED / "writeups" / str(year) / fmt / (
                path.stem + ".txt")
            text = text_file.read_text(encoding="utf-8")
            category, clean_len, removed = classify(text)
            original = text[:-1]
            if (len(original) != record["characters"]
                    or hashlib.sha256(original.encode("utf-8")).hexdigest()
                    != record["sha256"]):
                raise ValueError("text integrity mismatch: " + path.stem)
        breakdown[(year, fmt)][status] += 1
        if status in ("ok", "already_exists"):
            breakdown[(year, fmt)][category] += 1
            if removed:
                breakdown[(year, fmt)]["canary_removed"] += 1
        rows.append({
            "id": path.stem, "year": year, "format": fmt,
            "download_status": status, "audit_class": category,
            "raw_characters": record.get("characters", ""),
            "clean_characters": clean_len, "canary_removed": int(removed),
            "content_source": record.get("content_source", ""),
            "event_id": record.get("event_id", ""),
            "task_id": record.get("task_id", ""),
            "original_url": record.get("original_url", ""),
        })
    DEST.mkdir(exist_ok=True)
    with (DEST / "manifest.csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print("rows", len(rows))
    print("year,format,ok,no_full_text,error,candidate,review_short,"
          "reject_short,reject_link_stub,canary_removed")
    for (year, fmt), count in sorted(
            breakdown.items(), key=lambda pair: (str(pair[0][0]), pair[0][1])):
        if isinstance(year, int) and year < 2021:
            continue
        print(year, fmt, *(count[field] for field in (
            "ok", "no_full_text", "error", "candidate", "review_short",
            "reject_short", "reject_link_stub", "canary_removed")), sep=",")
    total = sum((Counter(count) for count in breakdown.values()), Counter())
    print("totals", dict(total))


if __name__ == "__main__":
    main()

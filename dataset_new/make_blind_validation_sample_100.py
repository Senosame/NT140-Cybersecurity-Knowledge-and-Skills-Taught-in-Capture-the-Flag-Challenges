#!/usr/bin/env python3
"""Create the current 100-case blind review form (16/12/2026).

Design: deterministic random sample without replacement, allocated by event
year proportionally to the 7,744-ID frozen corpus (largest-remainder method).
All IDs ever used in prior review/reproduction samples or private discussion
notes are excluded before sampling. Selection does not use v1/v2 predictions.

Run from anywhere: python -B dataset_new/make_blind_validation_sample_100.py
The script refuses to overwrite a form that already has annotations.
"""

import csv
import io
import random
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parent
AUDIT = ROOT / "audit"
REVIEW = AUDIT / "kiem_dinh"
OUT = REVIEW / "blind_validation_100.csv"
SEED = 14020261217
YEAR_ALLOCATION = {"2021": 45, "2022": 19, "2023": 18, "2024": 10, "2025": 5, "2026": 3}
FIELDS = (
    "id", "year", "format", "clean_text_path", "ctftime_url",
    "text_quality", "KA", "KU", "CTF_skill", "evidence", "notes",
)
ANNOTATION_FIELDS = ("text_quality", "KA", "KU", "CTF_skill", "evidence", "notes")
# IDs from earlier private review/discussion notes (no label info here), kept
# out of the new blind sample in addition to the repo-documented samples.
EXTRA_EXPOSED_IDS = (
    "26581", "27384", "29749", "31469", "32471", "32659", "33248",
    "33368", "34650", "36247", "37233",
)
REPO_EXCLUSION_FILES = (
    REVIEW / "review_sample.csv",
    REVIEW / "group_reviewed_cases.csv",
    REVIEW / "blind_validation_reviewer_1.csv",
    REVIEW / "blind_validation_reviewer_2.csv",
    REVIEW / "blind_validation_25.csv",
    REVIEW / "blind_validation_sample_v2_changes.csv",
    AUDIT / "du_lieu" / "manual_sample.csv",
)


def read_rows(path):
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def row_ids(row):
    ids = set()
    for column in ("id", "old_id", "new_id"):
        value = (row.get(column) or "").strip()
        if value.isdigit():
            ids.add(value)
    return ids


def excluded_ids():
    excluded = set(EXTRA_EXPOSED_IDS)
    for path in REPO_EXCLUSION_FILES:
        for row in read_rows(path):
            excluded.update(row_ids(row))
    return excluded


def render(rows):
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue().encode("utf-8")


def main():
    priority = read_rows(AUDIT / "du_lieu" / "priority_ids.csv")
    if len(priority) != 7744 or len({r["id"] for r in priority}) != 7744:
        raise ValueError("expected the frozen 7,744-ID priority list")
    if sum(YEAR_ALLOCATION.values()) != 100:
        raise ValueError("year allocation must sum to 100")

    excluded = excluded_ids()
    pool = [r for r in priority if r["id"] not in excluded]
    by_year = {}
    for row in pool:
        by_year.setdefault(row["year"], []).append(row)

    rng = random.Random(SEED)
    chosen = []
    for year in sorted(YEAR_ALLOCATION):
        candidates = sorted(by_year.get(year, []), key=lambda r: int(r["id"]))
        need = YEAR_ALLOCATION[year]
        if len(candidates) < need:
            raise ValueError(f"not enough eligible IDs for {year}: {len(candidates)} < {need}")
        chosen.extend(rng.sample(candidates, need))
    rng.shuffle(chosen)

    rows = []
    for meta in chosen:
        ident, year, fmt = meta["id"], meta["year"], meta["format"]
        rows.append({
            "id": ident, "year": year, "format": fmt,
            "clean_text_path": f"dataset_new/analysis_ready/writeups/{year}/{fmt}/{ident}.txt",
            "ctftime_url": f"https://ctftime.org/writeup/{ident}",
            "text_quality": "", "KA": "", "KU": "", "CTF_skill": "",
            "evidence": "", "notes": "",
        })
    ids = [r["id"] for r in rows]
    if len(ids) != 100 or len(set(ids)) != 100 or set(ids) & excluded:
        raise ValueError("sample is not unique/clean relative to excluded IDs")

    payload = render(rows)
    if OUT.exists():
        current = OUT.read_bytes()
        if current == payload:
            print("100-case form already exists and is identical")
            return
        if any(any(row.get(k, "").strip() for k in ANNOTATION_FIELDS)
               for row in read_rows(OUT)):
            raise ValueError("refusing to overwrite an annotated 100-case form")
        if current != payload and not all(
                not any(row.get(k, "").strip() for k in ANNOTATION_FIELDS)
                for row in read_rows(OUT)):
            raise ValueError("refusing to overwrite existing 100-case form")
    OUT.write_bytes(payload)

    print("pool after exclusions:", len(pool), "excluded:", len(excluded))
    print("years:", dict(sorted(Counter(r["year"] for r in rows).items())))
    print("formats:", dict(Counter(r["format"] for r in rows)))
    print("seed:", SEED, "| form:", OUT)


if __name__ == "__main__":
    main()

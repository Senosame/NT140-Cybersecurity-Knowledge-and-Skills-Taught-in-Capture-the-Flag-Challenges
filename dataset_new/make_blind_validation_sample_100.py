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
# Compact list of the 239 IDs excluded from the 100-case sample (generated from
# the historical review/sampling notes before those old forms were archived).
EXCLUSIONS_FILE = REVIEW / "blind_validation_100_excluded_ids.csv"


def read_rows(path):
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def excluded_ids():
    rows = read_rows(EXCLUSIONS_FILE)
    excluded = {row["id"].strip() for row in rows if row.get("id", "").strip().isdigit()}
    if len(excluded) != 239:
        raise ValueError(f"expected 239 excluded IDs, got {len(excluded)}")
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
    structural = ("id", "year", "format", "clean_text_path", "ctftime_url")
    if OUT.exists():
        current = OUT.read_bytes()
        if current == payload:
            print("100-case form already exists and is identical")
            return
        existing = read_rows(OUT)
        same_sample = (
            len(existing) == len(rows)
            and all(all(a.get(k, "") == b.get(k, "") for k in structural)
                    for a, b in zip(existing, rows))
        )
        if same_sample and any(
            any(row.get(k, "").strip() for k in ANNOTATION_FIELDS) for row in existing
        ):
            print("100-case sample matches existing form; annotations preserved (not overwritten)")
            return
        if same_sample:
            OUT.write_bytes(payload)
            print("100-case sample regenerated identically")
            return
        raise ValueError("existing 100-case form differs from the deterministic sample; refusing to overwrite")
    OUT.write_bytes(payload)

    print("pool after exclusions:", len(pool), "excluded:", len(excluded))
    print("years:", dict(sorted(Counter(r["year"] for r in rows).items())))
    print("formats:", dict(Counter(r["format"] for r in rows)))
    print("seed:", SEED, "| form:", OUT)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Create a fresh 50-case blind holdout form for independent v3 validation.

The sample is drawn from the frozen 7,744-ID priority corpus after excluding
every ID that appeared in any previous review/sampling artifact (the 239
historical exclusions plus all 100 IDs of the previous blind validation form,
and any IDs found in the archived review forms still present in the repo).
Selection does not read or use v1/v2/v3 predictions.

Design: deterministic random sample without replacement, allocated by event
year proportionally to the 7,744-ID corpus using the largest-remainder method.
Seed: 14020261220 (20/12/2026).
Target size: 50 cases.

Run from anywhere:
    python -B dataset_new/make_blind_validation_v3_holdout_50.py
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
OUT = REVIEW / "blind_validation_v3_holdout_50.csv"
SEED = 14020261220
TARGET_N = 50
FIELDS = (
    "id", "year", "format", "clean_text_path", "ctftime_url",
    "text_quality", "KA", "KU", "osint_signal", "notes",
)
STRUCTURAL_FIELDS = ("id", "year", "format", "clean_text_path", "ctftime_url")
ANNOTATION_FIELDS = ("text_quality", "KA", "KU", "osint_signal", "notes")
PRIOR_FILES = (
    REVIEW / "blind_validation_100_excluded_ids.csv",
    REVIEW / "blind_validation_100.csv",
    REVIEW / "review_sample.csv",
    REVIEW / "review_predictions.csv",
    REVIEW / "group_reviewed_cases.csv",
    REVIEW / "validation_50_filled_comparison.csv",
    AUDIT / "du_lieu" / "manual_sample.csv",
)


def read_rows(path):
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def prior_ids():
    ids = set()
    for path in PRIOR_FILES:
        if not path.exists():
            raise FileNotFoundError(f"prior review artifact not found: {path}")
        for row in read_rows(path):
            ident = row.get("id", "").strip()
            if ident.isdigit():
                ids.add(ident)
    return ids


def year_allocation(rows, n):
    counts = Counter(row["year"] for row in rows)
    total = len(rows)
    quotas = {year: n * count / total for year, count in counts.items()}
    allocation = {year: int(quota) for year, quota in quotas.items()}
    remaining = n - sum(allocation.values())
    order = sorted(
        counts,
        key=lambda year: (-(quotas[year] - int(quotas[year])), year),
    )
    for year in order[:remaining]:
        allocation[year] += 1
    if sum(allocation.values()) != n:
        raise ValueError("year allocation does not sum to target size")
    return allocation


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

    excluded = prior_ids()
    priority_ids = {row["id"] for row in priority}
    excluded_in_corpus = excluded & priority_ids
    pool = [row for row in priority if row["id"] not in excluded]
    allocation = year_allocation(priority, TARGET_N)

    by_year = {}
    for row in pool:
        by_year.setdefault(row["year"], []).append(row)

    rng = random.Random(SEED)
    chosen = []
    for year in sorted(allocation):
        candidates = sorted(by_year.get(year, []), key=lambda r: int(r["id"]))
        need = allocation[year]
        if len(candidates) < need:
            raise ValueError(f"not enough eligible IDs for {year}: {len(candidates)} < {need}")
        chosen.extend(rng.sample(candidates, need))
    rng.shuffle(chosen)

    rows = []
    for meta in chosen:
        ident, year, fmt = meta["id"], meta["year"], meta["format"]
        clean_path = f"dataset_new/analysis_ready/writeups/{year}/{fmt}/{ident}.txt"
        if not (ROOT.parent / clean_path).exists():
            raise FileNotFoundError(f"clean text not found for {ident}: {clean_path}")
        rows.append({
            "id": ident,
            "year": year,
            "format": fmt,
            "clean_text_path": clean_path,
            "ctftime_url": f"https://ctftime.org/writeup/{ident}",
            "text_quality": "",
            "KA": "",
            "KU": "",
            "osint_signal": "",
            "notes": "",
        })
    ids = [row["id"] for row in rows]
    if len(ids) != TARGET_N or len(set(ids)) != TARGET_N or set(ids) & excluded:
        raise ValueError("sample is not unique/clean relative to excluded IDs")

    payload = render(rows)
    if OUT.exists():
        current = OUT.read_bytes()
        if current == payload:
            print("50-case holdout form already exists and is identical")
            return
        existing = read_rows(OUT)
        same_sample = (
            len(existing) == len(rows)
            and all(all(a.get(key, "") == b.get(key, "") for key in STRUCTURAL_FIELDS)
                    for a, b in zip(existing, rows))
        )
        if same_sample and any(
            any(row.get(key, "").strip() for key in ANNOTATION_FIELDS) for row in existing
        ):
            print("holdout form matches existing sample; annotations preserved (not overwritten)")
            return
        if same_sample:
            OUT.write_bytes(payload)
            print("holdout sample regenerated identically")
            return
        raise ValueError("existing holdout form differs from the deterministic sample; refusing to overwrite")
    OUT.write_bytes(payload)

    print("prior artifact IDs:", len(excluded))
    print("excluded IDs present in 7,744 corpus:", len(excluded_in_corpus))
    print("eligible pool:", len(pool), "| target:", TARGET_N)
    print("year allocation:", allocation)
    print("years:", dict(sorted(Counter(row["year"] for row in rows).items())))
    print("formats:", dict(Counter(row["format"] for row in rows)))
    print("seed:", SEED, "| form:", OUT)


if __name__ == "__main__":
    main()

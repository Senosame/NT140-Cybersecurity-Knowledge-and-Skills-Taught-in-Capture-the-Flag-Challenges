#!/usr/bin/env python3
"""Prepare two blinded, independent review forms for a NEW 120-ID sample."""

import csv
import io
import random
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parent
AUDIT = ROOT / "audit"
SEED = 14020261209
PER_STRATUM = 10  # Each year: 10 v1-with-KU + 10 v1-without-KU.
FIELDS = (
    "id", "year", "format", "clean_text_path", "ctftime_url",
    "text_quality", "KA", "KU", "CTF_skill", "evidence", "notes",
)


def read_csv(folder, name):
    with (AUDIT / folder / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def save_new_or_identical(path, text):
    if path.exists() and path.read_bytes() != text.encode("utf-8"):
        raise ValueError("refusing to overwrite a reviewer's edits: " + str(path))
    path.write_bytes(text.encode("utf-8"))


def main():
    priority = read_csv("du_lieu", "priority_ids.csv")
    v1 = read_csv("phan_loai", "classified_all_v1_exploratory.csv")
    if (len(priority), len(v1)) != (7744, 7744):
        raise ValueError("input size changed; inspect the frozen corpus first")
    metadata = {row["id"]: row for row in priority}
    if len(metadata) != 7744 or {r["id"] for r in v1} != set(metadata):
        raise ValueError("duplicate or mismatched IDs")

    # Both the previously selected 60 and all 17 discussed cases are excluded,
    # whether or not they overlap. The previous sample may have informed rules.
    excluded = {r["id"] for r in read_csv("kiem_dinh", "review_sample.csv")}
    excluded.update(r["id"] for r in read_csv("kiem_dinh", "group_reviewed_cases.csv"))
    pools = defaultdict(list)
    for row in v1:
        if row["id"] not in excluded:
            pools[row["year"], bool(row["KU"])].append(row["id"])

    rng = random.Random(SEED)
    selected = []
    for year in map(str, range(2021, 2027)):
        for has_ku in (False, True):
            candidates = sorted(pools[year, has_ku], key=int)
            if len(candidates) < PER_STRATUM:
                raise ValueError(f"not enough unseen examples: {year}, {has_ku}")
            selected.extend(rng.sample(candidates, PER_STRATUM))
    rng.shuffle(selected)  # Do not reveal the stratum by the row order.
    if len(selected) != 120 or len(set(selected)) != 120 or set(selected) & excluded:
        raise ValueError("sample overlaps old review material or has duplicates")

    rows = []
    for ident in selected:
        row = metadata[ident]
        year, fmt = row["year"], row["format"]
        if not (ident.isdigit() and year in {str(y) for y in range(2021, 2027)}
                and fmt in {"Jeopardy", "Attack-Defense"}):
            raise ValueError("invalid corpus metadata: " + ident)
        rows.append({
            "id": ident, "year": year, "format": fmt,
            "clean_text_path": (
                f"dataset_new/analysis_ready/writeups/{year}/{fmt}/{ident}.txt"
            ),
            "ctftime_url": f"https://ctftime.org/writeup/{ident}",
            "text_quality": "", "KA": "", "KU": "", "CTF_skill": "",
            "evidence": "", "notes": "",
        })
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=FIELDS)
    writer.writeheader()
    writer.writerows(rows)
    sheet = stream.getvalue()
    for reviewer in (1, 2):
        save_new_or_identical(AUDIT / "kiem_dinh" / f"blind_validation_reviewer_{reviewer}.csv", sheet)
    print("120 IDs: 20 per year (10 v1-with-KU, 10 v1-without-KU); "
          "excluded", len(excluded), "previously selected/discussed IDs")
    print("wrote two identical, prediction-free reviewer forms")


if __name__ == "__main__":
    main()

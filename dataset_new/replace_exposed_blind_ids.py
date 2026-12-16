#!/usr/bin/env python3
"""Replace the 9 exposed IDs in the 120-ID blind validation sample (v2).

The original sample and its two forms were prepared by
`make_blind_validation_sample.py`. Nine IDs in that sample were later
discussed with an assistant or revisited in private notes, so they cannot be
used as an independent check. This script:

- keeps the 111 unseen IDs, in their original positions and order;
- replaces each of the 9 exposed IDs with a new ID from the same stratum
  (event year x whether v1 currently gives any KU);
- excludes every ID previously used or discussed (60-ID sample, 17 discussed
  cases, and the private discussion/revisit list);
- refuses to touch forms that already contain any reviewer annotation;
- only drops predictions; it does not label anything.

Only the script author should run this before reviewers start. The stratum
(`v1_has_KU`) of each replacement is written to a separate PRIVATE log outside
the repository so reviewers do not see which new IDs were expected to have a
KU. The public change log contains only position, old/new ID, year and format.
"""

import csv
import io
import random
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parent
AUDIT = ROOT / "audit"
REVIEW = AUDIT / "kiem_dinh"
SEED_REPLACEMENT = 14020261215  # 15/12/2026, fixed before selecting replacements.
FIELDS = (
    "id", "year", "format", "clean_text_path", "ctftime_url",
    "text_quality", "KA", "KU", "CTF_skill", "evidence", "notes",
)
ANNOTATION_FIELDS = ("text_quality", "KA", "KU", "CTF_skill", "evidence", "notes")

# IDs that appeared in private discussion/revisit notes (11 total).
# Some were already excluded from the original sample; all stay excluded.
PRIVATE_EXPOSED_IDS = (
    "29749", "29982", "30865", "32659", "33655", "34627",
    "35601", "36335", "36821", "38741", "40732",
)
# The subset that had been included in the original 120-ID sample.
EXPOSED_IN_SAMPLE = (
    "29982", "30865", "33655", "34627", "35601",
    "36335", "36821", "38741", "40732",
)


def read_rows(path, expected_fields=FIELDS):
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        if expected_fields is not None and tuple(reader.fieldnames) != expected_fields:
            raise ValueError("unexpected columns: " + str(path))
        return list(reader)


def render(rows):
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue().encode("utf-8")


def main():
    form_paths = [REVIEW / f"blind_validation_reviewer_{n}.csv" for n in (1, 2)]
    forms = [read_rows(p) for p in form_paths]
    if render(forms[0]) != render(forms[1]):
        raise ValueError("the two reviewer forms differ; inspect before replacing")
    current = forms[0]
    if len(current) != 120 or len({r["id"] for r in current}) != 120:
        raise ValueError("expected 120 unique IDs")
    for row in current:
        if any(row[field].strip() for field in ANNOTATION_FIELDS):
            raise ValueError("refusing to overwrite reviewer annotations for " + row["id"])

    sample_ids = {r["id"] for r in current}
    missing = set(EXPOSED_IN_SAMPLE) - sample_ids
    if missing:
        raise ValueError("exposed IDs not found in sample: " + str(sorted(missing)))

    v1 = {r["id"]: r for r in read_rows(AUDIT / "phan_loai" / "classified_all_v1_exploratory.csv", None)}
    priority = {r["id"]: r for r in read_rows(AUDIT / "du_lieu" / "priority_ids.csv", None)}
    if len(v1) != 7744 or set(v1) != set(priority):
        raise ValueError("v1 and priority IDs do not match the frozen corpus")

    excluded = set(PRIVATE_EXPOSED_IDS) | sample_ids
    for name in ("review_sample.csv", "group_reviewed_cases.csv"):
        excluded.update(r["id"] for r in read_rows(REVIEW / name, None))

    pools = defaultdict(list)
    for ident, row in v1.items():
        if ident not in excluded:
            pools[row["year"], bool(row["KU"].strip())].append(ident)
    exposed_by_pos = [
        (pos, row) for pos, row in enumerate(current) if row["id"] in EXPOSED_IN_SAMPLE
    ]
    if len(exposed_by_pos) != 9:
        raise ValueError("expected exactly 9 exposed IDs in the sample")
    needed = Counter((row["year"], bool(v1[row["id"]]["KU"].strip()))
                     for _, row in exposed_by_pos)

    rng = random.Random(SEED_REPLACEMENT)
    picks = {}
    for stratum in sorted(needed):
        candidates = sorted(pools[stratum], key=int)
        if len(candidates) < needed[stratum]:
            raise ValueError(f"not enough unseen candidates for {stratum}")
        picks[stratum] = rng.sample(candidates, needed[stratum])

    new_rows = []
    changes = []
    private_rows = []
    for pos, row in enumerate(current):
        replacement = dict(row)
        if row["id"] in EXPOSED_IN_SAMPLE:
            stratum = (row["year"], bool(v1[row["id"]]["KU"].strip()))
            new_id = picks[stratum].pop()
            meta = priority[new_id]
            if meta["year"] != row["year"] or bool(v1[new_id]["KU"].strip()) != stratum[1]:
                raise ValueError("replacement changed stratum")
            replacement.update({
                "id": new_id,
                "year": meta["year"],
                "format": meta["format"],
                "clean_text_path": (
                    f"dataset_new/analysis_ready/writeups/{meta['year']}/{meta['format']}/{new_id}.txt"
                ),
                "ctftime_url": f"https://ctftime.org/writeup/{new_id}",
            })
            for field in ANNOTATION_FIELDS:
                replacement[field] = ""
            changes.append({
                "position": pos + 1, "old_id": row["id"], "new_id": new_id,
                "year": meta["year"], "format": meta["format"],
            })
            private_rows.append({
                "position": pos + 1, "old_id": row["id"], "new_id": new_id,
                "year": meta["year"], "format": meta["format"],
                "v1_has_KU": "yes" if stratum[1] else "no",
                "reason": "exposed in discussion/revisit notes; replaced same stratum",
                "seed": SEED_REPLACEMENT,
            })
        new_rows.append(replacement)

    new_ids = [r["id"] for r in new_rows]
    if (len(new_ids) != 120 or len(set(new_ids)) != 120
            or set(new_ids) & (set(EXPOSED_IN_SAMPLE) | (excluded - sample_ids))):
        raise ValueError("replacement sample overlaps excluded material")
    if sum(1 for i, r in enumerate(new_rows) if r["id"] == current[i]["id"]) != 111:
        raise ValueError("expected exactly 111 unchanged blind IDs")

    payload = render(new_rows)
    for path in form_paths:
        path.write_bytes(payload)

    change_path = REVIEW / "blind_validation_sample_v2_changes.csv"
    with change_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=("position", "old_id", "new_id", "year", "format"), lineterminator="\n")
        writer.writeheader()
        writer.writerows(changes)

    private_path = Path("/home/seno/NT140/blind_validation_sample_v2_private.csv")
    if not private_rows:
        raise ValueError("nothing replaced")
    with private_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=(
            "position", "old_id", "new_id", "year", "format",
            "v1_has_KU", "reason", "seed",
        ), lineterminator="\n")
        writer.writeheader()
        writer.writerows(private_rows)

    print("replaced 9 exposed IDs; kept 111 unchanged blind IDs in place")
    for stratum in sorted(needed):
        print(f"  {stratum[0]} v1_KU={'yes' if stratum[1] else 'no'}: {needed[stratum]} replacement(s)")
    print("public change log:", change_path)
    print("private stratum log:", private_path)


if __name__ == "__main__":
    main()

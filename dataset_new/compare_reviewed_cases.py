#!/usr/bin/env python3
"""Compare explicitly group-reviewed cases with the frozen pilot-v0 predictions.

This descriptive check is NOT an accuracy estimate: cases were selected
interactively and partly after seeing the pilot output. Do not train/test on it.
"""

import csv
import io
import json
from pathlib import Path

from prepare_analyzer import KA_NAMES, validate_keywords


ROOT = Path(__file__).resolve().parent
AUDIT = ROOT / "audit"
REVIEWED = AUDIT / "kiem_dinh" / "group_reviewed_cases.csv"
PREDICTIONS = AUDIT / "kiem_dinh" / "review_predictions.csv"
OUTPUT = AUDIT / "kiem_dinh" / "group_reviewed_vs_pilot_v0.csv"


def labels(value):
    return {part.strip() for part in value.split(";") if part.strip()}


def main():
    validate_keywords(ROOT / "keywords_team_pilot_v0.json")
    dictionary = json.loads((ROOT / "keywords_team_pilot_v0.json").read_text(encoding="utf-8"))
    ku_area = {
        ku["name"]: area["name"]
        for area in dictionary
        for ku in area["Knowledge Units"]
    }
    with REVIEWED.open(encoding="utf-8", newline="") as handle:
        reviews = list(csv.DictReader(handle))
    with PREDICTIONS.open(encoding="utf-8", newline="") as handle:
        predictions = {row["id"]: row for row in csv.DictReader(handle)}
    if len(reviews) != len({row["id"] for row in reviews}):
        raise ValueError("duplicate reviewed ID")

    output = []
    for review in reviews:
        ident = review["id"]
        if ident not in predictions:
            raise ValueError("ID not in frozen review sample: " + ident)
        gold_ku = labels(review["KU"])
        gold_ka = labels(review["KA"])
        if gold_ku - set(ku_area):
            raise ValueError("unknown KU in " + ident + ": " + str(gold_ku - set(ku_area)))
        if gold_ka != {ku_area[name] for name in gold_ku}:
            raise ValueError("inconsistent KA/KU in " + ident)
        if gold_ka - set(KA_NAMES):
            raise ValueError("unknown KA in " + ident)
        if review["CTF_skill"] not in ("", "OSINT"):
            raise ValueError("unknown separate CTF skill in " + ident)
        pred_ku = labels(predictions[ident]["pilot_KU"])
        if pred_ku - set(ku_area):
            raise ValueError("unknown predicted KU in " + ident)
        output.append({
            "id": ident,
            "reviewed_KA": review["KA"],
            "reviewed_KU": review["KU"],
            "reviewed_CTF_skill": review["CTF_skill"],
            "pilot_v0_KU": predictions[ident]["pilot_KU"],
            "KU_seen_in_both": "; ".join(sorted(gold_ku & pred_ku)),
            "KU_missed_by_v0": "; ".join(sorted(gold_ku - pred_ku)),
            "KU_extra_in_v0": "; ".join(sorted(pred_ku - gold_ku)),
            "status": review["status"],
        })
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=list(output[0]))
    writer.writeheader()
    writer.writerows(output)
    content = stream.getvalue()
    if OUTPUT.exists() and OUTPUT.read_bytes() != content.encode("utf-8"):
        raise ValueError("refusing to overwrite edited comparison: " + str(OUTPUT))
    OUTPUT.write_text(content, encoding="utf-8")
    print("group-reviewed cases (NOT independent):", len(output))
    print("cases with missing KU in v0:", sum(bool(row["KU_missed_by_v0"]) for row in output))
    print("cases with extra KU in v0:", sum(bool(row["KU_extra_in_v0"]) for row in output))
    print("cases with separate OSINT skill:", sum(row["reviewed_CTF_skill"] == "OSINT" for row in output))
    print("comparison:", OUTPUT)


if __name__ == "__main__":
    main()

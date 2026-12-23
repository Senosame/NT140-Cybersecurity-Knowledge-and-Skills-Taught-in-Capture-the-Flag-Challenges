#!/usr/bin/env python3
"""Summarize exploratory multi-label classifications without claiming paper equivalence."""

import argparse
import csv
import io
import json
from collections import Counter, defaultdict
from pathlib import Path

from prepare_analyzer import KA_NAMES


ROOT = Path(__file__).resolve().parent
AUDIT = ROOT / "audit"
DICTIONARY = ROOT / "keywords_team_pilot_v0.json"


def labels(cell):
    return {s.strip() for s in cell.split(";") if s.strip()}


def write_if_unchanged(path, contents):
    if path.exists() and path.read_bytes() != contents.encode("utf-8"):
        raise ValueError("refusing to overwrite edited result: " + str(path))
    path.write_text(contents, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version", choices=("v4", "v5", "v6", "v7", "v9", "v11"))
    args = parser.parse_args()
    prefix = f"classified_all_{args.version}"
    source = AUDIT / "phan_loai" / (prefix + ".csv")
    output = AUDIT / "phan_loai" / (f"{args.version}_percentages.csv")
    dictionary = json.loads(DICTIONARY.read_text(encoding="utf-8"))
    ku_ka = {ku["name"]: area["name"] for area in dictionary
             for ku in area["Knowledge Units"]}
    with source.open(encoding="utf-8", newline="") as handle:
        corpus = list(csv.DictReader(handle))
    if len(corpus) != 7744 or len({r["id"] for r in corpus}) != 7744:
        raise ValueError("unexpected corpus size or duplicate ID")
    groups = defaultdict(lambda: {
        "n": 0, "labelled": 0, "osint": 0, "doc_ka": Counter(),
        "doc_ku": Counter(), "share_ka": Counter(), "share_ku": Counter(),
    })
    for record in corpus:
        kus = labels(record["KU"])
        if kus - set(ku_ka):
            raise ValueError("unknown KU in " + record["id"])
        kas = {ku_ka[ku] for ku in kus}
        if kas != labels(record["KA"]):
            raise ValueError("inconsistent KA/KU in " + record["id"])
        if "osint_signal" in record:
            if record["osint_signal"] not in {"0", "1"}:
                raise ValueError("bad osint_signal in " + record["id"])
            osint_flag = record["osint_signal"] == "1"
        else:
            skill = labels(record["CTF_skill"])
            if skill - {"OSINT"}:
                raise ValueError("unknown skill in " + record["id"])
            osint_flag = "OSINT" in skill
        for group in ("overall", record["year"]):
            total = groups[group]
            total["n"] += 1
            total["labelled"] += bool(kus)
            total["osint"] += osint_flag
            for ku in kus:
                total["doc_ku"][ku] += 1
                total["share_ku"][ku] += 1 / len(kus)
                total["share_ka"][ku_ka[ku]] += 1 / len(kus)
            for ka in kas:
                total["doc_ka"][ka] += 1
    records = []
    for group in ("overall", *(str(year) for year in range(2021, 2027))):
        stat = groups[group]
        for level, names, doc, share in (
                ("KA", KA_NAMES, stat["doc_ka"], stat["share_ka"]),
                ("KU", ku_ka, stat["doc_ku"], stat["share_ku"])):
            for name in names:
                records.append({
                    "group": group, "level": level, "name": name,
                    "all_articles": stat["n"], "articles_with_any_KU": stat["labelled"],
                    "articles_with_label": doc[name],
                    "prevalence_all_pct": round(100 * doc[name] / stat["n"], 3),
                    # Each KU within a document gets equal 1/number-of-KUs
                    # weight, not TF. The paper uses a different denominator.
                    "mean_equal_label_share_among_KU_articles_pct": round(
                        100 * share[name] / max(1, stat["labelled"]), 3),
                })
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=list(records[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(records)
    write_if_unchanged(output, stream.getvalue())
    overall = groups["overall"]
    print(args.version, "articles", overall["n"], "has_KU",
          overall["labelled"], "OSINT", overall["osint"])
    print("KA: name,articles_with_label,prevalence_all_pct,"
          "mean_equal_label_share_among_KU_articles_pct")
    for row in records:
        if row["group"] == "overall" and row["level"] == "KA":
            print(row["name"], row["articles_with_label"],
                  row["prevalence_all_pct"],
                  row["mean_equal_label_share_among_KU_articles_pct"], sep=",")
    print("percentage table", output)


if __name__ == "__main__":
    main()

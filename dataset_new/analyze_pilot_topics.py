#!/usr/bin/env python3
"""Exploratory 8-KA/55-KU term counts on the CLEAN priority corpus.

Not the 2020 paper's dictionary or matching algorithm. No statistical claims.
Output aggregates only; never publish third-party write-up texts.
"""

import csv
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

from prepare_analyzer import KA_NAMES, validate_keywords


ROOT = Path(__file__).resolve().parent
AUDIT = ROOT / "audit"
TEXTS = ROOT / "analysis_ready" / "writeups"
KEYWORDS = ROOT / "keywords_team_pilot_v0.json"
URL = re.compile(r"https?://[^\s\])>]+", re.IGNORECASE)


def compile_terms(dictionary):
    compiled = []
    ku_names = []
    ka_names = []
    for ka_index, area in enumerate(dictionary):
        for unit in area["Knowledge Units"]:
            ku_index = len(ku_names)
            ku_names.append(unit["name"])
            ka_names.append(ka_index)
            for topic in unit["topics"]:
                for word in topic["keywords"]:
                    body = r"\s+".join(re.escape(part) for part in word.split())
                    compiled.append((
                        ku_index,
                        re.compile(r"(?<!\w)" + body + r"(?!\w)", re.IGNORECASE),
                    ))
    return compiled, ka_names, ku_names


def main():
    validate_keywords(KEYWORDS)
    dictionary = json.loads(KEYWORDS.read_text(encoding="utf-8"))
    terms, ku_to_ka, ku_names = compile_terms(dictionary)
    with (AUDIT / "du_lieu" / "priority_ids.csv").open(encoding="utf-8", newline="") as file:
        records = list(csv.DictReader(file))
    if len(records) != 7744 or len({r["id"] for r in records}) != len(records):
        raise ValueError("priority IDs changed; inspect before running")
    groups = defaultdict(lambda: {
        "documents": 0, "matched": 0, "ka_documents": Counter(),
        "ku_documents": Counter(), "ka_share": Counter(), "ku_share": Counter(),
    })
    for row in records:
        year, fmt, ident = int(row["year"]), row["format"], row["id"]
        source = TEXTS / str(year) / fmt / (ident + ".txt")
        text = source.read_text(encoding="utf-8")
        if "ctftimecanary" in text.lower():
            raise ValueError("unsanitized corpus: " + ident)
        # Avoid counting topic words that only occur in outgoing links.
        text = URL.sub(" ", text)
        ku_hits = Counter()
        for ku, term in terms:
            count = sum(1 for _ in term.finditer(text))
            if count:
                ku_hits[ku] += count
        ka_hits = Counter()
        for ku, count in ku_hits.items():
            ka_hits[ku_to_ka[ku]] += count
        total = sum(ku_hits.values())
        for group in ("overall", str(year), f"{year}/{fmt}"):
            agg = groups[group]
            agg["documents"] += 1
            if total:
                agg["matched"] += 1
                for ku, count in ku_hits.items():
                    agg["ku_documents"][ku] += 1
                    agg["ku_share"][ku] += count / total
                for ka, count in ka_hits.items():
                    agg["ka_documents"][ka] += 1
                    agg["ka_share"][ka] += count / total
    report = []
    ku_report = []
    for group, agg in sorted(groups.items()):
        for index, name in enumerate(KA_NAMES):
            report.append({
                "group": group, "documents": agg["documents"],
                "documents_with_any_hit": agg["matched"], "KA": name,
                "documents_with_KA_hit": agg["ka_documents"][index],
                "document_prevalence_pct": round(
                    100 * agg["ka_documents"][index] / agg["documents"], 3),
                "mean_KA_share_among_matched_pct": round(
                    100 * agg["ka_share"][index] / max(1, agg["matched"]), 3),
            })
        for index, name in enumerate(ku_names):
            ku_report.append({
                "group": group, "KU": name,
                "documents_with_KU_hit": agg["ku_documents"][index],
                "document_prevalence_pct": round(
                    100 * agg["ku_documents"][index] / agg["documents"], 3),
                "mean_KU_share_among_matched_pct": round(
                    100 * agg["ku_share"][index] / max(1, agg["matched"]), 3),
            })
    for name, data in (("pilot_ka.csv", report), ("pilot_ku.csv", ku_report)):
        with (AUDIT / "phan_loai" / name).open("w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=list(data[0]))
            writer.writeheader()
            writer.writerows(data)
    print("dictionary_sha256", hashlib.sha256(KEYWORDS.read_bytes()).hexdigest())
    print("groups year,documents,matched,unmatched,match_rate")
    for group in ("overall", *(str(year) for year in range(2021, 2027))):
        agg = groups[group]
        print(group, agg["documents"], agg["matched"],
              agg["documents"] - agg["matched"],
              round(100 * agg["matched"] / agg["documents"], 2), sep=",")
    print("overall KA: name,document_prevalence_pct,mean_share_matched_pct")
    for row in report:
        if row["group"] == "overall":
            print(row["KA"], row["document_prevalence_pct"],
                  row["mean_KA_share_among_matched_pct"], sep=",")
    print("overall top KU by prevalence")
    for row in sorted((r for r in ku_report if r["group"] == "overall"),
                      key=lambda r: -r["documents_with_KU_hit"])[:10]:
        print(row["KU"], row["documents_with_KU_hit"], sep=",")


if __name__ == "__main__":
    main()

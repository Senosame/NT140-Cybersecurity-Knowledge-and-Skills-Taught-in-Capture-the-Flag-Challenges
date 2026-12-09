#!/usr/bin/env python3
"""Descriptive analysis of the prioritized candidate corpus, without KA/KU claims."""

import csv
import json
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median

from audit_corpus import CANARY, DOWNLOADED, DEST


# Manually reviewed: these two were auto-classified as candidates but
# contain only a challenge summary / description, not a solution.
MANUAL_EXCLUDE = {"33968", "32537"}
FIELDS = ["id", "year", "format", "clean_characters", "content_source",
          "event_id", "task_id"]


def main():
    with (DEST / "manifest.csv").open(encoding="utf-8", newline="") as file:
        audited = list(csv.DictReader(file))
    eligible = [row for row in audited
                if row["audit_class"] == "candidate"
                and row["id"] not in MANUAL_EXCLUDE]
    counts = Counter()
    lengths = defaultdict(list)
    sources = Counter()
    events = set()
    tasks = set()
    rows = []
    for row in sorted(eligible, key=lambda item: int(item["id"])):
        ident, year, fmt = row["id"], int(row["year"]), row["format"]
        text_path = DOWNLOADED / "writeups" / str(year) / fmt / (ident + ".txt")
        text = text_path.read_text(encoding="utf-8")
        clean = CANARY.sub("", text.rstrip("\n")).strip()
        if ("ctftimecanary" in clean.lower()
                or len(clean) != int(row["clean_characters"])):
            raise ValueError("unexpected text change: " + ident)
        record = json.loads(
            (DOWNLOADED / "metadata" / (ident + ".json")).read_text(
                encoding="utf-8"))
        if record["status"] != "ok":
            raise ValueError("unexpected status: " + ident)
        key = (year, fmt)
        counts[key] += 1
        lengths[key].append(len(clean))
        sources[record["content_source"]] += 1
        events.add(record["event_id"])
        tasks.add((record["event_id"], record["task_id"]))
        rows.append({
            "id": ident, "year": year, "format": fmt,
            "clean_characters": len(clean),
            "content_source": record["content_source"],
            "event_id": record["event_id"], "task_id": record["task_id"],
        })
    with (DEST / "priority_ids.csv").open(
            "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print("year,format,priority_count,median_clean_characters")
    for key in sorted(counts):
        print(key[0], key[1], counts[key], int(median(lengths[key])), sep=",")
    all_lengths = sorted(length for subset in lengths.values() for length in subset)
    print("total", len(rows), "jeopardy", sum(v for (y, fmt), v in counts.items()
                                     if fmt == "Jeopardy"),
          "attack_defense", sum(v for (y, fmt), v in counts.items()
                                if fmt == "Attack-Defense"))
    print("distinct_events", len(events), "distinct_event_tasks", len(tasks),
          "sources", dict(sources))
    print("clean_length_median", int(median(all_lengths)),
          "p10", all_lengths[len(all_lengths) // 10],
          "p90", all_lengths[(len(all_lengths) * 9) // 10])


if __name__ == "__main__":
    main()

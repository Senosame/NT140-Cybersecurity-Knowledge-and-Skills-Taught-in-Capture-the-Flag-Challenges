#!/usr/bin/env python3
"""Validate downloaded texts and install a full keyword file for the legacy analyzer."""

import argparse
import json
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parent
KA_NAMES = (
    "Data Security", "Software Security", "Component Security",
    "Connection Security", "System Security", "Human Security",
    "Organizational Security", "Societal Security",
)
EXPECTED_KU_COUNTS = (8, 7, 4, 8, 7, 7, 9, 5)


def validate_keywords(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list) or len(data) != 8:
        raise ValueError("keywords.json must contain 8 Knowledge Areas")
    total = 0
    for index, (area, name, ku_count) in enumerate(zip(data, KA_NAMES, EXPECTED_KU_COUNTS)):
        if area.get("name") != name:
            raise ValueError("KA {} must be {}".format(index + 1, name))
        units = area.get("Knowledge Units", [])
        if len(units) != ku_count:
            raise ValueError("{} must contain {} KUs (found {})".format(
                name, ku_count, len(units)))
        for unit in units:
            for topic in unit.get("topics", []):
                words = topic.get("keywords", [])
                if not isinstance(words, list) or not all(
                        isinstance(word, str) and word.strip() for word in words):
                    raise ValueError("invalid keywords in {}".format(name))
                total += len(words)
    if not total:
        raise ValueError("the dictionary contains no keywords")
    return total


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--keywords", type=Path, required=True,
                        help="complete CSEC2017 keywords.json created by the group")
    parser.add_argument("--data", type=Path, default=ROOT / "downloaded",
                        help="directory containing writeups/<year>/<format>/*.txt")
    parser.add_argument("--start-year", type=int, default=2021)
    parser.add_argument("--end-year", type=int, default=2026)
    parser.add_argument("--install", action="store_true",
                        help="copy valid keywords.json into --data, never overwrite another version")
    args = parser.parse_args()
    if args.start_year > args.end_year:
        parser.error("start-year must not exceed end-year")
    if not args.keywords.is_file():
        parser.error("keyword file not found: {}".format(args.keywords))
    try:
        total = validate_keywords(args.keywords)
    except (ValueError, KeyError, TypeError, json.JSONDecodeError) as exc:
        parser.error("invalid dictionary: {}".format(exc))
    print("Dictionary OK: 8 KAs, 55 KUs, {} keywords".format(total))
    data_dir = args.data.resolve()
    empty = []
    for year in range(args.start_year, args.end_year + 1):
        for fmt in ("Jeopardy", "Attack-Defense"):
            folder = data_dir / "writeups" / str(year) / fmt
            count = sum(1 for _ in folder.glob("*.txt"))
            print("{} {}: {} full-text files".format(year, fmt, count))
            if count == 0:
                empty.append("{}/{}".format(year, fmt))
    if empty:
        parser.error("legacy start_analysis cannot process empty groups: {}; "
                     "download more texts or run get_results on populated groups".format(
                         ", ".join(empty)))
    if args.install:
        target = data_dir / "keywords.json"
        if target.exists():
            if target.read_bytes() != args.keywords.read_bytes():
                parser.error("refusing to overwrite existing dictionary: {}".format(target))
            print("Dictionary already installed:", target)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(args.keywords, target)
            print("Installed:", target)
    print("Input ready:", data_dir)


if __name__ == "__main__":
    main()

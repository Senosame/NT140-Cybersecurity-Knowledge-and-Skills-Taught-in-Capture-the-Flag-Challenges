#!/usr/bin/env python3
"""Materialize a separate cleaned corpus from the audited priority IDs.

Never edit downloaded originals; never fetch URLs or execute write-up content.
"""

import csv
import hashlib
import json
from pathlib import Path

from audit_corpus import CANARY, DEST, DOWNLOADED


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "analysis_ready"


def main():
    with (DEST / "priority_ids.csv").open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    if len({row["id"] for row in rows}) != len(rows):
        raise ValueError("duplicate IDs in priority list")
    written = 0
    existing = 0
    for row in rows:
        ident, year, fmt = row["id"], row["year"], row["format"]
        if (not ident.isdecimal() or year not in {str(y) for y in range(2021, 2027)}
                or fmt not in {"Jeopardy", "Attack-Defense"}):
            raise ValueError("invalid priority row: " + ident)
        metadata = json.loads(
            (DOWNLOADED / "metadata" / (ident + ".json")).read_text(
                encoding="utf-8"))
        if (metadata["status"] != "ok" or str(metadata["year"]) != year
                or metadata["format"] != fmt):
            raise ValueError("metadata mismatch: " + ident)
        source = DOWNLOADED / "writeups" / year / fmt / (ident + ".txt")
        raw = source.read_text(encoding="utf-8")
        original = raw[:-1]
        if (len(original) != metadata["characters"]
                or hashlib.sha256(original.encode("utf-8")).hexdigest()
                != metadata["sha256"]):
            raise ValueError("source changed: " + ident)
        clean = CANARY.sub("", original).strip()
        if ("ctftimecanary" in clean.lower()
                or len(clean) != int(row["clean_characters"])
                or len(clean) < 200):
            raise ValueError("unsafe or changed cleaned text: " + ident)
        target = OUTPUT / "writeups" / year / fmt / (ident + ".txt")
        text = clean + "\n"
        if target.exists():
            if target.read_text(encoding="utf-8") != text:
                raise ValueError("refusing to overwrite edited output: " + str(target))
            existing += 1
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        temp = target.with_suffix(".txt.tmp")
        if temp.exists():
            raise ValueError("stale temporary file: " + str(temp))
        temp.write_text(text, encoding="utf-8")
        temp.replace(target)
        written += 1
    print("priority IDs:", len(rows), "new cleaned texts:", written,
          "existing matching:", existing, "output:", OUTPUT)


if __name__ == "__main__":
    main()

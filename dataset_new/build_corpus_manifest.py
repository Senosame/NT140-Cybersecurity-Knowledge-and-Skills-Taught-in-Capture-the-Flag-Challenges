#!/usr/bin/env python3
"""Lock the frozen 7,744-file derived corpus with one SHA-256 per file.

Input: dataset_new/audit/du_lieu/priority_ids.csv (ID, year, format).
Local text: dataset_new/analysis_ready/writeups/<year>/<format>/<id>.txt
Output: dataset_new/audit/du_lieu/corpus_sha256_manifest_v1.csv

The manifest lets a later check confirm that the local derived texts still
match the frozen v1 input. It does not contain or republish any write-up text.
"""

import csv
import hashlib
from pathlib import Path


ROOT = Path(__file__).resolve().parent
AUDIT = ROOT / "audit"
CORPUS = ROOT / "analysis_ready" / "writeups"
OUT = AUDIT / "du_lieu" / "corpus_sha256_manifest_v1.csv"
FIELDS = ("id", "year", "format", "bytes", "sha256", "clean_text_path")


def sha256_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def main():
    with (AUDIT / "du_lieu" / "priority_ids.csv").open(encoding="utf-8", newline="") as handle:
        priority = list(csv.DictReader(handle))
    if len(priority) != 7744 or len({r["id"] for r in priority}) != 7744:
        raise ValueError("priority_ids.csv must contain 7,744 unique IDs")

    rows = []
    total_bytes = 0
    for src in sorted(priority, key=lambda r: int(r["id"])):
        rel = f"dataset_new/analysis_ready/writeups/{src['year']}/{src['format']}/{src['id']}.txt"
        path = ROOT.parent / rel
        if not path.is_file():
            raise FileNotFoundError("missing local derived text: " + str(path))
        size = path.stat().st_size
        total_bytes += size
        rows.append({
            "id": src["id"], "year": src["year"], "format": src["format"],
            "bytes": size, "sha256": sha256_file(path), "clean_text_path": rel,
        })

    with OUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {len(rows)} file hashes ({total_bytes:,} bytes) to {OUT}")


if __name__ == "__main__":
    main()

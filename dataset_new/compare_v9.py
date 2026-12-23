"""Compare v9 with v7 on all 7,744 IDs and the G2/G3 diagnostic sets."""

import csv
from collections import Counter

from classify_all_v9 import VERSION
from compare_v5 import OUTPUT, labels, load_reviews, metrics, read_rows


def main():
    before, after = [read_rows(OUTPUT / f"classified_all_{tag}.csv", 7744) for tag in ("v7", "v9")]
    changes = []
    added = Counter()
    removed = Counter()
    for ident, old in before.items():
        new = after[ident]
        if any(old[k] != new[k] for k in ("year", "format", "clean_characters")):
            raise ValueError("Unexpected metadata change: " + ident)
        a, b = labels(old["KU"]), labels(new["KU"])
        if a != b or old["osint_signal"] != new["osint_signal"]:
            changes.append([ident, new["format"], "; ".join(sorted(b - a)), "; ".join(sorted(a - b)),
                            "; ".join(sorted(labels(new["automatic_signals"]) - labels(old["automatic_signals"]))),
                            "; ".join(sorted(labels(old["automatic_signals"]) - labels(new["automatic_signals"]))),
                            old["osint_signal"], new["osint_signal"]])
        added.update(b - a)
        removed.update(a - b)

    g2, g3 = load_reviews(after)
    full = {i: r for i, r in g3.items() if r["text_quality"] == "full_enough"}
    full2 = {i: r for i, r in g2.items() if r["final_text_quality"] == "full_enough"}
    lines = [
        "# V9 thử nghiệm Hướng A — đối chiếu v7 trên 7.744 ID",
        "",
        f"`{VERSION}` giữ từ điển v7 và bổ sung 24 luật ngữ cảnh chọn lọc; "
        f"có **{len(changes)} bài** đổi nhãn KU hoặc cờ OSINT. Xem [thay đổi](v9_changes.csv).",
        "",
        "**In-sample:** G2, G3 và bộ mù ngoài repo đã được dùng để phân tích lỗi; "
        "đây là kết quả phát triển thăm dò, không phải kết quả khái quát hóa.",
        "",
        "## Thay đổi lớn nhất trên 7.744 ID",
        "",
        "| KU | Thêm | Bỏ |",
        "|---|---:|---:|",
    ]
    for ku in sorted(set(added) | set(removed), key=lambda k: (-(added[k] + removed[k]), k))[:30]:
        lines.append(f"| {ku} | {added[ku]} | {removed[ku]} |")
    lines.extend([
        "",
        "## Đối chiếu G2/G3",
        "",
        "| Tập / phiên bản | Khớp tập KU | Cùng trống | Khớp tập KA | KU chung | KU chỉ luật | KU chỉ phiếu | Khớp OSINT |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ])
    for name, review, prefix in (("G2", g2, "final_"), ("G2 full_enough", full2, "final_"),
                                 ("G3", g3, ""), ("G3 full_enough", full, "")):
        for tag, preds in (("v7", before), ("v9", after)):
            lines.append(f"| {name} / {tag} | {metrics(review, preds, prefix)} |")
    with (OUTPUT / "v9_changes.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["id", "format", "added_KU", "removed_KU", "added_signals",
                         "removed_signals", "v7_osint", "v9_osint"])
        writer.writerows(changes)
    (OUTPUT / "v9_comparison.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"v9 changes: {len(changes)}")


if __name__ == "__main__":
    main()

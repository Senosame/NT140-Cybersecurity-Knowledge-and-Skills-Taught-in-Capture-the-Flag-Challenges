"""Compare v6 with the local v5 revision using only per-ID labels."""

import csv
from collections import Counter

from classify_all_v6 import TARGETS, VERSION
from compare_v5 import OUTPUT, ids_with, labels, load_reviews, metrics, read_rows


def change_rows(before, after):
    if before.keys() != after.keys():
        raise ValueError("Different corpus IDs")
    for ident, old in before.items():
        new = after[ident]
        if any(old[k] != new[k] for k in ("year", "format", "clean_characters", "osint_signal")):
            raise ValueError("Unexpected metadata or OSINT change: " + ident)
        a, b = labels(old["KU"]), labels(new["KU"])
        if (a ^ b) - set(TARGETS):
            raise ValueError("Unexpected change outside v6 scope: " + ident)
        if a != b:
            yield [ident, new["format"], "; ".join(sorted(b - a)), "; ".join(sorted(a - b)),
                   "; ".join(sorted(labels(new["automatic_signals"]) - labels(old["automatic_signals"]))),
                   "; ".join(sorted(labels(old["automatic_signals"]) - labels(new["automatic_signals"])))]


def disagreement(review, preds):
    return {i: len(labels(preds[i]["KU"]) ^ labels(row["KU"])) for i, row in review.items()}


def main():
    before, after = [read_rows(OUTPUT / f"classified_all_{tag}.csv", 7744) for tag in ("v5", "v6")]
    changes = list(change_rows(before, after))
    g2, g3 = load_reviews(after)
    full = {i: r for i, r in g3.items() if r["text_quality"] == "full_enough"}
    lines = [
        "# V6 — Đối chiếu với v5 trên cùng 7.744 ID",
        "",
        f"`{VERSION}` so với `team_rules_v5_2026-12-21_r2`. Có **{len(changes)} bài** đổi tập KU. "
        "Xem [ID, nhãn và tín hiệu thay đổi](v6_changes.csv). Các KU ngoài bốn mục dưới và cờ OSINT "
        "giữ nguyên theo từng ID, kể cả Network Defense và Systems Administration.",
        "",
        "| Chỉ tiêu | v5 | v6 | ID thêm | ID mất |",
        "|---|---:|---:|---:|---:|",
    ]
    for item in ("Có ≥1 KU", *TARGETS):
        a, b = [ids_with(rows, item) if item in TARGETS else {i for i, r in rows.items() if r["KU"]}
                for rows in (before, after)]
        lines.append(f"| {item} | {len(a)} | {len(b)} | {len(b-a)} | {len(a-b)} |")
    lines.extend([
        "",
        "## Đối chiếu với phiếu theo ID",
        "",
        "Cả G2 và G3 đã được dùng để phát triển luật. G2 là assisted review có người rà chốt; "
        "G3 là AI full review chưa qua người rà chốt. Đây là đối chiếu **in-sample**, "
        "không ước lượng độ chính xác trên toàn tập. Nhóm `full_enough` là tập con của G3.",
        "",
        "| Tập / luật | Khớp tập KU | Trong đó cùng trống | Khớp tập KA | KU chung | "
        "KU chỉ luật | KU chỉ phiếu | Khớp cờ OSINT |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ])
    for name, review, prefix in (("G2", g2, "final_"), ("G3", g3, ""), ("G3 full_enough", full, "")):
        for version, preds in (("v5", before), ("v6", after)):
            lines.append(f"| {name} / {version} | {metrics(review, preds, prefix)} |")

    old, new = (disagreement(g3, preds) for preds in (before, after))
    counts = Counter((new[i] > old[i]) - (new[i] < old[i]) for i in g3)
    lines.extend([
        "",
        "Khớp tập yêu cầu toàn bộ nhãn trên một bài giống nhau, không xét thứ tự. "
        "Một bất đồng là một cặp (ID, KU) chỉ xuất hiện ở một bên.",
        "",
        "## G3 — 34 bài Attack–Defense",
        "",
        f"Tổng bất đồng với phiếu AI: **{sum(old.values())} → {sum(new.values())}**. "
        f"Theo từng bài: {counts[-1]} giảm, {counts[0]} giữ nguyên, {counts[1]} tăng.",
        "",
        "| KU | v5 | v6 | AI | Chung v6 và AI | ID chỉ v6 | ID chỉ AI |",
        "|---|---:|---:|---:|---:|---|---|",
    ])
    for item in TARGETS:
        a, b, ref = [ids_with(rows, item) & g3.keys() for rows in (before, after, g3)]
        lines.append(f"| {item} | {len(a)} | {len(b)} | {len(ref)} | {len(b & ref)} | "
                     f"{', '.join(sorted(b - ref)) or '—'} | {', '.join(sorted(ref - b)) or '—'} |")
    lines.extend([
        "",
        "Các ID bất đồng là gợi ý rà lại cả luật lẫn phiếu AI. Với System Access, "
        "kiểm tra thêm các ID mất nhãn ngoài G3: có thể bài diễn đạt việc đạt quyền mới "
        "mà không dùng các cụm từ v6 nhận diện.",
    ])
    with (OUTPUT / "v6_changes.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["id", "format", "added_KU", "removed_KU", "added_signals", "removed_signals"])
        writer.writerows(changes)
    (OUTPUT / "v6_comparison.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

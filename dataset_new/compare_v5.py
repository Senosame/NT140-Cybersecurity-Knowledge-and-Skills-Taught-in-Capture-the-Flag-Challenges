"""Rebuild the v4/v5 diagnostic comparison from labels only, without write-up text."""

import csv
import hashlib
from pathlib import Path

from summarize_classifications import labels


AUDIT = Path(__file__).resolve().parent / "audit"
OUTPUT = AUDIT / "phan_loai"
TARGETS = ("Deployment and Maintenance", "Network Defense", "Systems Administration")


def read_rows(path, size):
    with path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    by_id = {row["id"]: row for row in rows}
    if len(by_id) != size or len(rows) != size or "" in by_id:
        raise ValueError(f"Unexpected row count or duplicate IDs: {path}")
    return by_id


def metrics(review, predictions, prefix):
    common = only_model = only_review = exact = empty = ka = osint = 0
    for ident, row in review.items():
        pred = predictions[ident]
        ref = labels(row[prefix + "KU"])
        ku = labels(pred["KU"])
        common += len(ku & ref)
        only_model += len(ku - ref)
        only_review += len(ref - ku)
        exact += ku == ref
        empty += not (ku or ref)
        ka += labels(pred["KA"]) == labels(row[prefix + "KA"])
        osint += (pred["osint_signal"] == "1") == (row[prefix + "osint_signal"] == "yes")
    n = len(review)
    return f"{exact}/{n} | {empty} | {ka}/{n} | {common} | {only_model} | {only_review} | {osint}/{n}"


def ids_with(rows, signal):
    if signal == "OSINT":
        return {i for i, row in rows.items() if row["osint_signal"] in ("1", "yes")}
    return {i for i, row in rows.items() if signal in labels(row["KU"])}


def load_reviews(corpus):
    locked = AUDIT / "kiem_dinh/g2_assisted_100_locked.csv"
    if hashlib.sha256(locked.read_bytes()).hexdigest() != (
            "bca873e874063819c71dbfe175b2e656ef6be8ed26302f96fb0c551a7ae14f0d"):
        raise ValueError("G2 review differs from the locked file")
    g2 = read_rows(locked, 100)
    g3 = read_rows(AUDIT / "g3/g3_full_review_34.csv", 34)
    if not g2.keys() <= corpus.keys():
        raise ValueError("Missing or inconsistent corpus IDs")
    if g3.keys() != {i for i, row in corpus.items() if row["format"] == "Attack-Defense"}:
        raise ValueError("G3 must cover all Attack-Defense IDs")
    return g2, g3


def main():
    v4, v5 = [read_rows(OUTPUT / f"classified_all_{tag}.csv", 7744) for tag in ("v4", "v5")]
    if v4.keys() != v5.keys():
        raise ValueError("Inconsistent corpus IDs")
    g2, g3 = load_reviews(v5)
    changed = []
    for ident, old in v4.items():
        new = v5[ident]
        if any(old[k] != new[k] for k in ("year", "format", "clean_characters")):
            raise ValueError("Mismatched input metadata: " + ident)
        before, after = labels(old["KU"]), labels(new["KU"])
        if (before ^ after) - {"Deployment and Maintenance", "Social Engineering"}:
            raise ValueError("Unexpected KU change: " + ident)
        if before != after or old["osint_signal"] != new["osint_signal"]:
            changed.append([ident, new["format"], "; ".join(sorted(after - before)),
                            "; ".join(sorted(before - after)), old["osint_signal"],
                            new["osint_signal"], g3.get(ident, {}).get("KU", "")])

    lines = [
        "# V5 — Đối chiếu với v4 trên cùng 7.744 ID",
        "",
        f"Có **{len(changed)} bài** thay đổi tập KU hoặc cờ OSINT. "
        "Xem [danh sách theo ID](v5_changes.csv). Mỗi bài có thể mang nhiều KU.",
        "",
        "| Trên 7.744 bài | v4 | v5 |",
        "|---|---:|---:|",
    ]
    for item in ("Có ≥1 KU", *TARGETS, "OSINT"):
        counts = [len(ids_with(rows, item)) if item != "Có ≥1 KU"
                  else sum(bool(row["KU"]) for row in rows.values()) for rows in (v4, v5)]
        lines.append(f"| {item} | {counts[0]} | {counts[1]} |")
    lines.extend([
        "",
        "## Đối chiếu nhãn theo ID",
        "",
        "G2 là tập phát triển có người rà chốt. G3 là AI full review chưa qua người rà chốt. "
        "V5 được xây dựng sau khi xem G3, nên kết quả trên cả hai tập là **in-sample**. "
        "Các số đếm chỉ chẩn đoán sai khác, không ước lượng độ chính xác trên 7.744 bài.",
        "",
        "| Tập / luật | Khớp tập KU | Trong đó cùng trống | Khớp tập KA | KU chung | "
        "KU chỉ luật | KU chỉ phiếu | Khớp cờ OSINT |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ])
    for name, review, prefix in (("G2", g2, "final_"), ("G3", g3, "")):
        for version, preds in (("v4", v4), ("v5", v5)):
            lines.append(f"| {name} / {version} | {metrics(review, preds, prefix)} |")
    lines.extend([
        "",
        "Khớp tập xét toàn bộ nhãn trên một bài, không xét thứ tự. Ba cột KU chung/riêng "
        "đếm theo cặp (ID, KU). OSINT là cờ riêng, không tạo KU mới.",
        "",
        "## G3 — Nhãn thay đổi và hai KU giữ nguyên luật v4",
        "",
        "| Nhãn/cờ | v4 | v5 | AI | ID chỉ v5 so với AI | ID chỉ AI so với v5 |",
        "|---|---:|---:|---:|---|---|",
    ])
    for item in (*TARGETS, "OSINT"):
        old, new, ref = [ids_with(rows, item) & g3.keys() for rows in (v4, v5, g3)]
        lines.append(f"| {item} | {len(old)} | {len(new)} | {len(ref)} | "
                     f"{', '.join(sorted(new - ref)) or '—'} | {', '.join(sorted(ref - new)) or '—'} |")
    lines.extend([
        "",
        "V5 giữ nguyên luật v4 cho `Network Defense` và `Systems Administration`. "
        "Hai KU này khớp giữa v4 và v5 theo từng ID trên cả 7.744 bài. "
        "Các bất đồng với phiếu AI trong G3 cần người rà xác nhận.",
    ])
    with (OUTPUT / "v5_changes.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["id", "format", "added_KU", "removed_KU", "v4_osint", "v5_osint", "g3_ai_KU"])
        writer.writerows(changed)
    (OUTPUT / "v5_comparison.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

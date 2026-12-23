"""Compare v7 with v6 on the full 7,744-ID corpus and the G2/G3 review sets."""

import csv

from classify_all_v7 import VERSION
from compare_v5 import OUTPUT, labels, load_reviews, metrics, read_rows


RESIDUAL_NOTES = {
    "27052": "Nhắc 'login bypass' nhưng phiếu G2 không gán System Access.",
    "26520": "Nội dung giống hệt 26517 nhưng phiếu G2 hai ID gán Access Control khác nhau.",
    "36883": "Tấn công RSA; phiếu G2 chỉ gán Cryptanalysis, v7 gán thêm Cryptography.",
    "28789": "V7 nhận diện truy xuất teams.json công khai; phiếu AI G3 chưa gán Social Engineering.",
    "38238": "Phiếu AI G3 gán Access Control khi đọc bài qua token; v7 chưa gán.",
    "40107": "Phiếu AI G3 chỉ gán Cryptanalysis; v7 gán thêm Cryptography cho cryptosystem RSA.",
    "38625": "Phiếu AI G3 không gán Cryptography; v7 gán Cryptography cho dịch vụ DES.",
}


def main():
    before, after = [read_rows(OUTPUT / f"classified_all_{tag}.csv", 7744) for tag in ("v6", "v7")]
    if before.keys() != after.keys():
        raise ValueError("Different corpus IDs between v6 and v7")
    changes = []
    for ident, old in before.items():
        new = after[ident]
        if any(old[k] != new[k] for k in ("year", "format", "clean_characters")):
            raise ValueError("Unexpected metadata change: " + ident)
        a, b = labels(old["KU"]), labels(new["KU"])
        if a != b or old["osint_signal"] != new["osint_signal"]:
            changes.append([
                ident, new["format"], "; ".join(sorted(b - a)), "; ".join(sorted(a - b)),
                "; ".join(sorted(labels(new["automatic_signals"]) - labels(old["automatic_signals"]))),
                "; ".join(sorted(labels(old["automatic_signals"]) - labels(new["automatic_signals"]))),
                old["osint_signal"], new["osint_signal"]])

    g2, g3 = load_reviews(after)
    full = {i: r for i, r in g3.items() if r["text_quality"] == "full_enough"}
    full2 = {i: r for i, r in g2.items() if r["final_text_quality"] == "full_enough"}
    lines = [
        "# V7 — Đối chiếu với v6 trên cùng 7.744 ID",
        "",
        f"`{VERSION}` kế thừa v6 và sửa các trường hợp sai ngữ cảnh được rà trong G2, G3. "
        f"Có **{len(changes)} bài** thay đổi nhãn KU hoặc cờ OSINT. "
        "Xem [thay đổi theo ID](v7_changes.csv).",
        "",
        "**In-sample:** G2 (100 case, có người rà chốt) và G3 (34 bài, nhãn AI chưa qua người rà chốt) "
        "đã được dùng để điều chỉnh luật. Các con số dưới đây chỉ là đối chiếu chẩn đoán, "
        "không phải ước lượng độ chính xác trên toàn tập hay kết quả kiểm định chính thức.",
        "",
        "## 1. Số bài mang nhãn trên 7.744 ID",
        "",
        "| Nhãn / chỉ tiêu | v6 | v7 |",
        "|---|---:|---:|",
    ]
    for item in ("Có ≥1 KU", "Deployment and Maintenance", "Implementation", "Cryptography",
                 "Cryptanalysis", "Access Control", "System Access", "Component Reverse Engineering",
                 "Network Defense", "Systems Administration", "System Control", "OSINT"):
        vals = []
        for rows in (before, after):
            if item == "Có ≥1 KU":
                vals.append(sum(bool(r["KU"]) for r in rows.values()))
            elif item == "OSINT":
                vals.append(sum(r["osint_signal"] == "1" for r in rows.values()))
            else:
                vals.append(sum(item in labels(r["KU"]) for r in rows.values()))
        lines.append(f"| {item} | {vals[0]:,} | {vals[1]:,} |")

    lines.extend([
        "",
        "## 2. Đối chiếu G2/G3 theo ID",
        "",
        "| Tập / luật | Khớp tập KU | Cùng trống | Khớp tập KA | KU chung | KU chỉ luật | KU chỉ phiếu | Khớp OSINT |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ])
    for name, review, prefix in (("G2", g2, "final_"), ("G2 full_enough", full2, "final_"),
                                 ("G3", g3, ""), ("G3 full_enough", full, "")):
        for version, preds in (("v6", before), ("v7", after)):
            lines.append(f"| {name} / {version} | {metrics(review, preds, prefix)} |")

    lines.extend(["", "## 3. Khác biệt còn lại của v7", ""])
    for name, review, prefix in (("G2", g2, "final_"), ("G3", g3, "")):
        bad = []
        for ident, row in review.items():
            a, b = labels(after[ident]["KU"]), labels(row[prefix + "KU"])
            if a != b:
                bad.append((ident, sorted(a - b), sorted(b - a)))
        lines.append(f"**{name}:** {len(review) - len(bad)}/{len(review)} bài khớp trọn tập KU; "
                     f"{len(bad)} bài còn khác.")
        if bad:
            lines.extend(["", "| ID | KU v7 thừa | KU v7 thiếu | Ghi chú |", "|---|---|---|---|"])
            for ident, extra, missing in bad:
                lines.append(f"| {ident} | {', '.join(extra) or '—'} | {', '.join(missing) or '—'} | "
                             f"{RESIDUAL_NOTES.get(ident, 'Cần người rà xác nhận.')} |")
        lines.append("")

    with (OUTPUT / "v7_changes.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["id", "format", "added_KU", "removed_KU", "added_signals",
                         "removed_signals", "v6_osint", "v7_osint"])
        writer.writerows(changes)
    (OUTPUT / "v7_comparison.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"v7 changes: {len(changes)}")
    print((OUTPUT / "v7_comparison.md").read_text())


if __name__ == "__main__":
    main()

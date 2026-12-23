"""Flask demo web server for NT140 — CTF Write-up CSEC2017 Classification & Audit."""

from __future__ import annotations

import argparse
from collections import Counter
from flask import Flask, jsonify, render_template, request

from data_loader import (
    DEMO_SAMPLES,
    G4_SKILL_SHEETS,
    KA_META,
    KA_ORDER,
    PAPER_REFERENCE,
    DemoDataStore,
    v4,
    v5,
)

app = Flask(__name__, template_folder="templates", static_folder="static")
store = DemoDataStore()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/overview")
def api_overview():
    total = len(store.corpus_records)
    v4_with_ku = sum(1 for r in store.corpus_records if r["v4"]["ku"])
    v5_with_ku = sum(1 for r in store.corpus_records if r["v5"]["ku"])
    v4_osint = sum(1 for r in store.corpus_records if r["v4"]["osint"])
    v5_osint = sum(1 for r in store.corpus_records if r["v5"]["osint"])
    jeopardy = sum(1 for r in store.corpus_records if r["format"] == "Jeopardy")
    attack_defense = sum(1 for r in store.corpus_records if r["format"] == "Attack-Defense")

    return jsonify(
        {
            "project": {
                "course": "NT140.R12.ANTT",
                "group": "Nhóm 9",
                "instructor": "Nghi Hoàng Khoa",
                "title": "Phân tích kiến thức và kỹ năng an ninh mạng trong write-up CTF (2021–2026)",
                "framework": "CSEC2017 (8 KA / 55 KU)",
                "v4_version": v4.VERSION,
                "v5_version": v5.VERSION,
                "base_dictionary_terms": 254,
                "v4_context_rules": len(v4.V4_CONTEXT_RULES),
                "v5_context_rules": len(v5.V5_CONTEXT_RULES),
                "compiled_unique_terms": store.unique_terms,
            },
            "funnel": store.funnel_stats,
            "corpus_summary": {
                "total": total,
                "jeopardy": jeopardy,
                "attack_defense": attack_defense,
                "v4_with_ku": v4_with_ku,
                "v4_without_ku": total - v4_with_ku,
                "v4_coverage_pct": round(v4_with_ku / total * 100, 2) if total else 0.0,
                "v4_osint": v4_osint,
                "v5_with_ku": v5_with_ku,
                "v5_without_ku": total - v5_with_ku,
                "v5_coverage_pct": round(v5_with_ku / total * 100, 2) if total else 0.0,
                "v5_osint": v5_osint,
                "v5_changed_count": len(store.v5_changes_by_id),
            },
            "yearly_overview": store.yearly_overview,
            "ka_meta": KA_META,
            "ka_order": KA_ORDER,
            "disclaimers": [
                "67,77% (5.248/7.744 bài) là ĐỘ PHỦ GỢI Ý của bộ quy tắc v4, KHÔNG phải độ chính xác (accuracy).",
                "Kết quả G2 96/100 là IN-SAMPLE trên tập phát triển (assisted review — LLM gợi ý, người rà chốt), không suy rộng cho 7.744 bài.",
                "Không kết luận chủ đề KA/KU tăng hay giảm so với giai đoạn 2012–2020 (khác corpus, từ điển và phép đo); năm 2026 chưa trọn kỳ.",
            ],
            "demo_samples": DEMO_SAMPLES,
        }
    )


@app.route("/api/classify", methods=["POST"])
def api_classify():
    payload = request.get_json(silent=True) or {}
    text = payload.get("text", "")
    if not isinstance(text, str):
        return jsonify({"error": "Trường 'text' phải là chuỗi văn bản."}), 400
    if len(text) > 200_000:
        return jsonify({"error": "Văn bản vượt quá giới hạn demo (200.000 ký tự)."}), 400

    result = store.classify_live(text)
    result["v4_version"] = v4.VERSION
    result["v5_version"] = v5.VERSION
    result["ka_meta"] = KA_META
    return jsonify(result)


@app.route("/api/analytics")
def api_analytics():
    version = request.args.get("version", "v4")
    if version not in {"v4", "v5"}:
        version = "v4"
    group = request.args.get("group", "overall")
    valid_groups = set(store.percentages[version].keys())
    if group not in valid_groups:
        group = "overall"

    ka_rows = store.percentages[version][group]["KA"]
    ku_rows = sorted(
        store.percentages[version][group]["KU"],
        key=lambda x: (-x["articles_with_label"], x["name"]),
    )

    # Yearly series for KA (from g1_yearly_labels_v4.csv)
    yearly_ka_series = {}
    for ka in KA_ORDER:
        yearly_ka_series[ka] = []
    for row in store.yearly_labels["KA"]:
        if row["name"] in yearly_ka_series:
            yearly_ka_series[row["name"]].append(
                {
                    "year": row["year"],
                    "pct": row["prevalence_selected_pct"],
                    "count": row["articles_with_label"],
                    "total": row["selected_articles"],
                }
            )
    for ka in yearly_ka_series:
        yearly_ka_series[ka].sort(key=lambda x: x["year"])

    # Compute top 6 KUs yearly series as well
    top_ku_names = [r["name"] for r in store.percentages["v4"]["overall"]["KU"]]
    top_ku_sorted = sorted(
        store.percentages["v4"]["overall"]["KU"],
        key=lambda x: -x["articles_with_label"],
    )[:6]
    top_ku_set = [r["name"] for r in top_ku_sorted]
    yearly_ku_series = {ku: [] for ku in top_ku_set}
    for row in store.yearly_labels["KU"]:
        if row["name"] in yearly_ku_series:
            yearly_ku_series[row["name"]].append(
                {
                    "year": row["year"],
                    "pct": row["prevalence_selected_pct"],
                    "count": row["articles_with_label"],
                    "total": row["selected_articles"],
                }
            )
    for ku in yearly_ku_series:
        yearly_ku_series[ku].sort(key=lambda x: x["year"])

    v4_overall_ka = {r["name"]: r for r in store.percentages["v4"]["overall"]["KA"]}
    v5_overall_ka = {r["name"]: r for r in store.percentages["v5"]["overall"]["KA"]}
    v4_overall_ku = {r["name"]: r for r in store.percentages["v4"]["overall"]["KU"]}
    v5_overall_ku = {r["name"]: r for r in store.percentages["v5"]["overall"]["KU"]}

    v4_vs_v5_highlights = [
        {
            "label": "Có ≥1 KU",
            "v4": 5248,
            "v5": 5239,
            "note": "Độ phủ gợi ý giảm nhẹ 67,77% → 67,65% sau khi siết luật nhiễu",
        },
        {
            "label": "Deployment and Maintenance",
            "v4": v4_overall_ku["Deployment and Maintenance"]["articles_with_label"],
            "v5": v5_overall_ku["Deployment and Maintenance"]["articles_with_label"],
            "note": "Nhận diện bản vá, sửa lỗi bảo mật và lỗi cấu hình triển khai",
        },
        {
            "label": "Network Defense",
            "v4": v4_overall_ku["Network Defense"]["articles_with_label"],
            "v5": v5_overall_ku["Network Defense"]["articles_with_label"],
            "note": "Siết ngữ cảnh kiểm soát phòng thủ mạng thực sự",
        },
        {
            "label": "Systems Administration",
            "v4": v4_overall_ku["Systems Administration"]["articles_with_label"],
            "v5": v5_overall_ku["Systems Administration"]["articles_with_label"],
            "note": "Yêu cầu thao tác quản trị hạ tầng/fleet rõ ràng (cần rà lại nhãn bị loại)",
        },
        {
            "label": "OSINT Signal",
            "v4": 417,
            "v5": 420,
            "note": "Xét tra cứu công khai teams.json trước khi lọc URL",
        },
    ]

    return jsonify(
        {
            "version": version,
            "group": group,
            "available_groups": sorted(
                valid_groups, key=lambda g: (0 if g == "overall" else 1, g)
            ),
            "ka": ka_rows,
            "ku": ku_rows,
            "yearly_ka_series": yearly_ka_series,
            "yearly_ku_series": yearly_ku_series,
            "yearly_overview": store.yearly_overview,
            "paper_reference": PAPER_REFERENCE,
            "group_reference": {
                "period": "2021 – 2026* (2026 chưa trọn kỳ)",
                "input_count": 7744,
                "matched_articles": 5248,
                "dictionary_size": 254,
                "context_rules": len(v4.V4_CONTEXT_RULES),
                "metric_description": "Tỷ lệ bài ưu tiên mang nhãn v4 (multi-label article prevalence)",
                "top_ka": [
                    {
                        "name": "Data Security",
                        "value": round(v4_overall_ka["Data Security"]["prevalence_all_pct"], 2),
                        "count": v4_overall_ka["Data Security"]["articles_with_label"],
                    },
                    {
                        "name": "Software Security",
                        "value": round(v4_overall_ka["Software Security"]["prevalence_all_pct"], 2),
                        "count": v4_overall_ka["Software Security"]["articles_with_label"],
                    },
                    {
                        "name": "Component Security",
                        "value": round(v4_overall_ka["Component Security"]["prevalence_all_pct"], 2),
                        "count": v4_overall_ka["Component Security"]["articles_with_label"],
                    },
                ],
                "crypto_ku_pct": round(v4_overall_ku["Cryptography"]["prevalence_all_pct"], 2),
                "crypto_ku_count": v4_overall_ku["Cryptography"]["articles_with_label"],
            },
            "v4_vs_v5_highlights": v4_vs_v5_highlights,
            "ka_meta": KA_META,
            "ka_order": KA_ORDER,
            "v4_ka_totals": {k: v["articles_with_label"] for k, v in v4_overall_ka.items()},
            "v5_ka_totals": {k: v["articles_with_label"] for k, v in v5_overall_ka.items()},
        }
    )


@app.route("/api/corpus")
def api_corpus():
    version = request.args.get("version", "v4")
    if version not in {"v4", "v5"}:
        version = "v4"
    year = request.args.get("year", "").strip()
    fmt = request.args.get("format", "").strip()
    ka = request.args.get("ka", "").strip()
    ku = request.args.get("ku", "").strip()
    status = request.args.get("status", "").strip()
    osint = request.args.get("osint", "").strip()
    changed_only = request.args.get("changed_only", "").strip() == "1"
    q = request.args.get("q", "").strip().lower()

    try:
        page = max(1, int(request.args.get("page", "1")))
    except ValueError:
        page = 1
    try:
        page_size = min(100, max(10, int(request.args.get("page_size", "25"))))
    except ValueError:
        page_size = 25

    filtered = []
    for rec in store.corpus_records:
        if year and str(rec["year"]) != year:
            continue
        if fmt and rec["format"] != fmt:
            continue
        if changed_only and not rec["changed_in_v5"]:
            continue
        ver_data = rec[version]
        if status and ver_data["status"] != status:
            continue
        if osint in {"0", "1"} and ver_data["osint"] != (osint == "1"):
            continue
        if ka and ka not in ver_data["ka"]:
            continue
        if ku and ku not in ver_data["ku"]:
            continue
        if q:
            haystack = " ".join(
                [
                    rec["id"],
                    rec["event_id"],
                    " ".join(ver_data["ka"]),
                    " ".join(ver_data["ku"]),
                    " ".join(ver_data["signals"]),
                ]
            ).lower()
            if q not in haystack:
                continue
        filtered.append(rec)

    total_filtered = len(filtered)
    start = (page - 1) * page_size
    end = start + page_size
    items = filtered[start:end]

    return jsonify(
        {
            "version": version,
            "total_corpus": len(store.corpus_records),
            "total_filtered": total_filtered,
            "page": page,
            "page_size": page_size,
            "total_pages": max(1, (total_filtered + page_size - 1) // page_size),
            "items": items,
        }
    )


@app.route("/api/corpus/<writeup_id>")
def api_corpus_detail(writeup_id: str):
    rec = store.corpus_by_id.get(writeup_id)
    if not rec:
        return jsonify({"error": f"Không tìm thấy write-up ID {writeup_id} trong corpus v1."}), 404
    g3_match = next((c for c in store.g3_cases if c["id"] == writeup_id), None)
    g2_match = next((c for c in store.g2_cases if c["id"] == writeup_id), None)
    return jsonify(
        {
            "record": rec,
            "g2_review": g2_match,
            "g3_review": g3_match,
        }
    )


@app.route("/api/validation/g2")
def api_validation_g2():
    cases = store.g2_cases
    full_cases = [c for c in cases if c["text_quality"] == "full_enough"]
    quality_counts = Counter(c["text_quality"] for c in cases)
    year_counts = Counter(c["year"] for c in cases)

    def calc_metrics(subset):
        n = len(subset)
        exact_ku = sum(1 for c in subset if c["exact_ku_match"])
        exact_ka = sum(1 for c in subset if c["exact_ka_match"])
        osint_ok = sum(1 for c in subset if c["osint_agree"])
        tp = sum(c["tp"] for c in subset)
        fp = sum(c["fp"] for c in subset)
        fn = sum(c["fn"] for c in subset)
        prec = tp / (tp + fp) if (tp + fp) else 0.0
        rec = tp / (tp + fn) if (tp + fn) else 0.0
        f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) else 0.0
        return {
            "n": n,
            "exact_ku": exact_ku,
            "exact_ku_pct": round(exact_ku / n * 100, 1) if n else 0.0,
            "exact_ka": exact_ka,
            "exact_ka_pct": round(exact_ka / n * 100, 1) if n else 0.0,
            "osint_agree": osint_ok,
            "tp": tp,
            "fp": fp,
            "fn": fn,
            "micro_precision": round(prec, 3),
            "micro_recall": round(rec, 3),
            "micro_f1": round(f1, 3),
        }

    return jsonify(
        {
            "metadata": {
                "seed": "14020261221",
                "eligible_pool": 7370,
                "excluded_prior": 374,
                "review_tag": "assisted_review_2026-12-20",
                "lock_sha256": "bca873e874063819c71dbfe175b2e656ef6be8ed26302f96fb0c551a7ae14f0d",
                "status_note": (
                    "Tập phát triển (assisted review — LLM gợi ý, người rà chốt). "
                    "V4 đã điều chỉnh quy tắc trên tập này nên 96/100 là kết quả IN-SAMPLE, "
                    "không phải kết quả kiểm định chính thức và không suy rộng cho 7.744 bài."
                ),
            },
            "all_metrics": calc_metrics(cases),
            "full_enough_metrics": calc_metrics(full_cases),
            "quality_counts": dict(quality_counts),
            "year_counts": {str(y): year_counts[y] for y in sorted(year_counts)},
            "cases": cases,
        }
    )


@app.route("/api/validation/g3")
def api_validation_g3():
    return jsonify(
        {
            "metadata": {
                "scope": "Toàn bộ 34/34 bài Attack–Defense trong corpus 7.744 bài (14 sự kiện)",
                "review_status": "ai_full_review_not_human_verified",
                "status_note": (
                    "Nhãn AI chưa qua người rà chốt; chỉ dùng để chẩn đoán sai khác của bộ luật, "
                    "không đo độ chính xác chính thức. V5 được phát triển sau khi xem G3 nên đối chiếu v5 cũng là in-sample."
                ),
            },
            "summary": store.g3_summary,
            "ku_breakdown": store.g3_ku_breakdown,
            "cases": store.g3_cases,
        }
    )


@app.route("/api/skills/g4")
def api_skills_g4():
    return jsonify(
        {
            "disclaimer": (
                "3 phiếu kỹ năng minh họa định tính dựa trên bài tự thuật (write-up), "
                "không đo lường hiệu quả học tập thực tế và không suy rộng cho toàn bộ corpus."
            ),
            "sheets": G4_SKILL_SHEETS,
        }
    )


@app.route("/api/schema")
def api_schema():
    return jsonify(
        {
            "total_ka": len(store.dictionary),
            "total_ku": len(store.ku_to_ka),
            "base_terms": 254,
            "v4_rules": len(v4.V4_CONTEXT_RULES),
            "v5_rules": len(v5.V5_CONTEXT_RULES),
            "osint_convention": (
                "OSINT không phải KU thứ 56; theo quy ước nhóm, tín hiệu OSINT được gộp vào "
                "Human Security → Social Engineering và lưu kèm cờ riêng osint_signal."
            ),
            "areas": store.get_schema_tree(),
        }
    )


def main():
    parser = argparse.ArgumentParser(description="Run NT140 Demo Web Server")
    parser.add_argument("--host", default="127.0.0.1", help="Host to bind (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=5000, help="Port to listen on (default: 5000)")
    parser.add_argument("--debug", action="store_true", help="Enable Flask debug mode")
    args = parser.parse_args()
    print(f"NT140 Demo Web running at http://{args.host}:{args.port}")
    app.run(host=args.host, port=args.port, debug=args.debug, use_reloader=False)


if __name__ == "__main__":
    main()

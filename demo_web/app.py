"""Flask demo web server for NT140 — CTF Write-up CSEC2017 Classification (v11 finalized)."""

from __future__ import annotations

import argparse
from collections import Counter
from flask import Flask, jsonify, render_template, request

from data_loader import (
    DEMO_SAMPLES,
    KA_META,
    KA_ORDER,
    PAPER_REFERENCE,
    DemoDataStore,
    _calc_eval_metrics,
    v4,
    v11,
)

app = Flask(__name__, template_folder="templates", static_folder="static")
store = DemoDataStore()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/meta")
def api_meta():
    total = len(store.corpus_records)
    v4_with_ku = sum(1 for r in store.corpus_records if r["v4"]["ku"])
    v11_with_ku = sum(1 for r in store.corpus_records if r["v11"]["ku"])
    v4_osint = sum(1 for r in store.corpus_records if r["v4"]["osint"])
    v11_osint = sum(1 for r in store.corpus_records if r["v11"]["osint"])
    return jsonify(
        {
            "project": {
                "course": "NT140.R12.ANTT",
                "group": "Nhóm 9",
                "v4_version": v4.VERSION,
                "v11_version": v11.VERSION,
                "base_dictionary_terms": 254,
                "v4_context_rules": len(v4.V4_CONTEXT_RULES),
                "v11_context_rules": len(v11.V11_CONTEXT_RULES),
            },
            "corpus_summary": {
                "total": total,
                "v4_with_ku": v4_with_ku,
                "v4_coverage_pct": round(v4_with_ku / total * 100, 2) if total else 0.0,
                "v4_osint": v4_osint,
                "v11_with_ku": v11_with_ku,
                "v11_coverage_pct": round(v11_with_ku / total * 100, 2) if total else 0.0,
                "v11_osint": v11_osint,
                "v11_changed_count": store.v11_changed_count,
            },
            "ka_meta": KA_META,
            "ka_order": KA_ORDER,
            "disclaimers": [
                "70,56% (5.464/7.744 bài) là ĐỘ PHỦ GỢI Ý của bản chốt v11 (122 luật ngữ cảnh), KHÔNG phải độ đúng; 67,77% là mốc v4.",
                "G2 97/100 và G3 30/34 là kết quả IN-SAMPLE trên tập phát triển; 100 ID cuối (34/100, F1 59,41%) đối chiếu với nhãn AI chưa qua người rà chốt.",
                "Không suy rộng cho 7.744 bài và không kết luận xu hướng 2012–2020 so với 2021–2026 (2026* chưa trọn kỳ).",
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
    result["v11_version"] = v11.VERSION
    result["v4_rules_count"] = len(v4.V4_CONTEXT_RULES)
    result["v11_rules_count"] = len(v11.V11_CONTEXT_RULES)
    result["ka_meta"] = KA_META
    return jsonify(result)


@app.route("/api/classify-file", methods=["POST"])
def api_classify_file():
    upload = request.files.get("file")
    if upload is None or not upload.filename:
        return jsonify({"error": "Chưa chọn tệp để phân loại."}), 400

    raw_bytes = upload.read(2 * 1024 * 1024 + 1)
    if not raw_bytes:
        return jsonify({"error": "Tệp trống, không có nội dung văn bản."}), 400
    if len(raw_bytes) > 2 * 1024 * 1024:
        return jsonify({"error": "Tệp vượt quá giới hạn 2 MB."}), 400
    if b"\x00" in raw_bytes[:4096]:
        return jsonify({"error": "Tệp có vẻ là tệp nhị phân; vui lòng chọn tệp văn bản (.txt, .md, .log...)."}), 400

    encoding = "utf-8"
    try:
        text = raw_bytes.decode("utf-8-sig")
    except UnicodeDecodeError:
        encoding = "latin-1"
        text = raw_bytes.decode("latin-1", errors="replace")

    truncated = False
    if len(text) > 200_000:
        text = text[:200_000]
        truncated = True

    result = store.classify_live(text)
    result["v4_version"] = v4.VERSION
    result["v11_version"] = v11.VERSION
    result["v4_rules_count"] = len(v4.V4_CONTEXT_RULES)
    result["v11_rules_count"] = len(v11.V11_CONTEXT_RULES)
    result["ka_meta"] = KA_META
    result["text"] = text
    result["file"] = {
        "name": upload.filename,
        "size_bytes": len(raw_bytes),
        "encoding": encoding,
        "truncated": truncated,
    }
    return jsonify(result)


@app.route("/api/analytics")
def api_analytics():
    version = request.args.get("version", "v11")
    if version not in {"v4", "v11"}:
        version = "v11"
    group = request.args.get("group", "overall")
    valid_groups = set(store.percentages[version].keys())
    if group not in valid_groups:
        group = "overall"

    ka_rows = store.percentages[version][group]["KA"]
    ku_rows = sorted(
        store.percentages[version][group]["KU"],
        key=lambda x: (-x["articles_with_label"], x["name"]),
    )

    yearly_ka_series = {ka: [] for ka in KA_ORDER}
    for row in store.yearly_labels[version]["KA"]:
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

    v4_ku = {r["name"]: r for r in store.percentages["v4"]["overall"]["KU"]}
    v11_ku = {r["name"]: r for r in store.percentages["v11"]["overall"]["KU"]}
    v11_ka = {r["name"]: r for r in store.percentages["v11"]["overall"]["KA"]}

    v4_vs_v11_highlights = [
        {
            "label": "Có ≥1 KU (độ phủ gợi ý)",
            "v4": 5248,
            "v11": 5464,
            "note": "Độ phủ tăng 67,77% → 70,56% trên 7.744 bài (thăm dò, không phải độ đúng)",
        },
        {
            "label": "Implementation",
            "v4": v4_ku["Implementation"]["articles_with_label"],
            "v11": v11_ku["Implementation"]["articles_with_label"],
            "note": "Mở rộng luật ngữ cảnh web, state management, SQL interpolation & pwn",
        },
        {
            "label": "Digital Forensics",
            "v4": v4_ku["Digital Forensics"]["articles_with_label"],
            "v11": v11_ku["Digital Forensics"]["articles_with_label"],
            "note": "Bổ sung luật phân tích artifact, log, disk/memory & stego",
        },
        {
            "label": "Cryptanalysis",
            "v4": v4_ku["Cryptanalysis"]["articles_with_label"],
            "v11": v11_ku["Cryptanalysis"]["articles_with_label"],
            "note": "Thêm luật tấn công khóa yếu, known-bits, factordb, mobile AES, WPA2 & Wiener",
        },
        {
            "label": "Data Integrity and Authentication",
            "v4": v4_ku["Data Integrity and Authentication"]["articles_with_label"],
            "v11": v11_ku["Data Integrity and Authentication"]["articles_with_label"],
            "note": "Mở rộng nhận diện giả mạo token, chữ ký & lỗi xác thực dữ liệu",
        },
        {
            "label": "Deployment and Maintenance",
            "v4": v4_ku["Deployment and Maintenance"]["articles_with_label"],
            "v11": v11_ku["Deployment and Maintenance"]["articles_with_label"],
            "note": "Nhận diện bản vá, sửa lỗi bảo mật và lỗi cấu hình triển khai",
        },
        {
            "label": "Access Control",
            "v4": v4_ku["Access Control"]["articles_with_label"],
            "v11": v11_ku["Access Control"]["articles_with_label"],
            "note": "Tăng độ phủ lỗi phân quyền truy cập tài nguyên/tenant",
        },
        {
            "label": "OSINT Signal",
            "v4": 417,
            "v11": 444,
            "note": "Gồm tra cứu công khai teams.json và các nguồn OSINT mở rộng trong v9–v11",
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
            "yearly_overview": store.yearly_overview[version],
            "v11_changed_count": store.v11_changed_count,
            "v4_vs_v11_highlights": v4_vs_v11_highlights,
            "paper_reference": PAPER_REFERENCE,
            "group_reference": {
                "period": "2021 – 2026* (2026 chưa trọn kỳ)",
                "input_count": 7744,
                "matched_articles": 5464,
                "dictionary_size": 254,
                "context_rules": len(v11.V11_CONTEXT_RULES),
                "metric_description": "Tỷ lệ bài ưu tiên mang nhãn v11 (đa nhãn)",
                "top_ka": [
                    {
                        "name": ka,
                        "value": round(v11_ka[ka]["prevalence_all_pct"], 2),
                        "count": v11_ka[ka]["articles_with_label"],
                    }
                    for ka in KA_ORDER
                ],
                "crypto_ku_pct": round(v11_ku["Cryptography"]["prevalence_all_pct"], 2),
                "crypto_ku_count": v11_ku["Cryptography"]["articles_with_label"],
                "impl_ku_pct": round(v11_ku["Implementation"]["prevalence_all_pct"], 2),
                "impl_ku_count": v11_ku["Implementation"]["articles_with_label"],
            },
            "ka_meta": KA_META,
            "ka_order": KA_ORDER,
        }
    )


@app.route("/api/corpus")
def api_corpus():
    version = request.args.get("version", "v11")
    if version not in {"v4", "v11"}:
        version = "v11"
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
        page_size = min(100, max(10, int(request.args.get("page_size", "20"))))
    except ValueError:
        page_size = 20

    filtered = []
    for rec in store.corpus_records:
        if year and str(rec["year"]) != year:
            continue
        if fmt and rec["format"] != fmt:
            continue
        if changed_only and not rec["changed_in_v11"]:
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

    return jsonify(
        {
            "version": version,
            "total_corpus": len(store.corpus_records),
            "total_filtered": total_filtered,
            "v11_changed_total": store.v11_changed_count,
            "page": page,
            "page_size": page_size,
            "total_pages": max(1, (total_filtered + page_size - 1) // page_size),
            "items": filtered[start:end],
        }
    )


@app.route("/api/corpus/<writeup_id>")
def api_corpus_detail(writeup_id: str):
    rec = store.corpus_by_id.get(writeup_id)
    if not rec:
        return jsonify({"error": f"Không tìm thấy write-up ID {writeup_id} trong corpus v1."}), 404
    g3_match = next((c for c in store.g3_cases if c["id"] == writeup_id), None)
    g2_match = next((c for c in store.g2_cases if c["id"] == writeup_id), None)
    v11_eval_match = next((c for c in store.v11_eval_cases if c["id"] == writeup_id), None)
    return jsonify(
        {
            "record": rec,
            "g2_review": g2_match,
            "g3_review": g3_match,
            "v11_eval": v11_eval_match,
        }
    )


@app.route("/api/validation/v11_final")
def api_validation_v11_final():
    cases = store.v11_eval_cases
    full_cases = [c for c in cases if c["text_quality"] == "full_enough"]
    quality_counts = Counter(c["text_quality"] for c in cases)
    same_as_v9 = sum(1 for c in cases if c["v9_same_as_v11"])
    empty_1ku_count = sum(1 for c in cases if c["is_empty_1ku_miss"])

    return jsonify(
        {
            "metadata": {
                "version": v11.VERSION,
                "seed": "22120261222",
                "eligible_pool": 7139,
                "excluded_prior": 605,
                "review_status": "ai_full_review_not_human_verified",
                "v9_v10_v11_unchanged": same_as_v9,
                "empty_1ku_misses": empty_1ku_count,
                "status_note": (
                    "Đối chiếu MỘT LẦN bản chốt v11 (122 luật) trên 100 ID cuối đã khóa (seed 22120261222). "
                    "Nhãn tham chiếu là nhãn AI chưa qua người rà chốt nên đây là đối chiếu thăm dò, "
                    "KHÔNG phải độ chính xác chính thức; 0/100 ID đổi nhãn so với v9/v10."
                ),
            },
            "all_metrics": _calc_eval_metrics(cases, "v11", "ai"),
            "full_enough_metrics": _calc_eval_metrics(full_cases, "v11", "ai"),
            "quality_counts": dict(quality_counts),
            "cases": cases,
        }
    )


@app.route("/api/validation/g2")
def api_validation_g2():
    cases = store.g2_cases
    full_cases = [c for c in cases if c["text_quality"] == "full_enough"]
    return jsonify(
        {
            "metadata": {
                "seed": "14020261221",
                "review_tag": "assisted_review_2026-12-20",
                "lock_sha256": "bca873e874063819c71dbfe175b2e656ef6be8ed26302f96fb0c551a7ae14f0d",
                "status_note": (
                    "Tập phát triển G2 (100 case, assisted review — LLM gợi ý, người rà chốt). "
                    "Cả v4 (96/100) và v11 (97/100) đều là kết quả IN-SAMPLE trên tập phát triển, "
                    "không dùng để tuyên bố độ chính xác ngoài tập hay suy rộng cho 7.744 bài."
                ),
            },
            "v4_metrics": _calc_eval_metrics(cases, "v4", "user"),
            "v11_metrics": _calc_eval_metrics(cases, "v11", "user"),
            "v11_full_enough_metrics": _calc_eval_metrics(full_cases, "v11", "user"),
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
                    "Tập phát triển/chẩn đoán G3 trên 34 bài Attack–Defense (nhãn AI chưa qua người rà chốt). "
                    "Kết quả v11 (30/34) là IN-SAMPLE do G3 đã tham gia phát triển quy tắc v5–v11."
                ),
            },
            "summary": store.g3_summary,
            "ku_breakdown": store.g3_ku_breakdown,
            "cases": store.g3_cases,
        }
    )


def main():
    parser = argparse.ArgumentParser(description="Run NT140 Demo Web Server (v11)")
    parser.add_argument("--host", default="127.0.0.1", help="Host to bind (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=5000, help="Port to listen on (default: 5000)")
    parser.add_argument("--debug", action="store_true", help="Enable Flask debug mode")
    args = parser.parse_args()
    print(f"NT140 Demo Web (v11) running at http://{args.host}:{args.port}")
    app.run(host=args.host, port=args.port, debug=args.debug, use_reloader=False)


if __name__ == "__main__":
    main()

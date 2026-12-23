"""Headless automated verification suite for the NT140 demo web app."""

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import app as demo_app  # noqa: E402
from data_loader import DEMO_SAMPLES  # noqa: E402


def run_tests() -> None:
    client = demo_app.app.test_client()

    # 1. HTML shell
    r = client.get("/")
    assert r.status_code == 200, f"GET / failed: {r.status_code}"
    assert "NT140" in r.get_data(as_text=True)

    # 2. Static assets
    for asset in ["/static/styles.css", "/static/app.js"]:
        r = client.get(asset)
        assert r.status_code == 200, f"GET {asset} failed: {r.status_code}"

    # 3. Overview
    ov = client.get("/api/overview").get_json()
    assert ov["corpus_summary"]["total"] == 7744
    assert ov["corpus_summary"]["v4_with_ku"] == 5248
    assert ov["corpus_summary"]["v5_with_ku"] == 5239
    assert ov["corpus_summary"]["v5_changed_count"] == 89
    assert ov["funnel"]["total_urls"] == 14713
    assert ov["funnel"]["downloaded_ok"] == 11836
    assert len(ov["yearly_overview"]) == 6

    # 4. Analytics (v4 & v5)
    for ver in ("v4", "v5"):
        an = client.get(f"/api/analytics?version={ver}&group=overall").get_json()
        assert len(an["ka"]) == 8
        assert len(an["ku"]) == 55
        assert len(an["yearly_ka_series"]["Data Security"]) == 6

    # 5. Corpus filtering & detail
    cp_all = client.get("/api/corpus?page=1&page_size=20").get_json()
    assert cp_all["total_filtered"] == 7744
    assert len(cp_all["items"]) == 20

    cp_changed = client.get("/api/corpus?changed_only=1&version=v5").get_json()
    assert cp_changed["total_filtered"] == 89

    cp_ad = client.get("/api/corpus?format=Attack-Defense").get_json()
    assert cp_ad["total_filtered"] == 34

    detail = client.get("/api/corpus/39632").get_json()
    assert detail["record"]["id"] == "39632"
    assert detail["g3_review"] is not None

    # 6. Validation G2 & G3
    g2 = client.get("/api/validation/g2").get_json()
    assert g2["all_metrics"]["n"] == 100
    assert g2["all_metrics"]["exact_ku"] == 96
    assert g2["full_enough_metrics"]["n"] == 83
    assert g2["full_enough_metrics"]["exact_ku"] == 80

    g3 = client.get("/api/validation/g3").get_json()
    assert g3["summary"]["total"] == 34
    assert g3["summary"]["v4"]["shared_pairs"] == 35
    assert g3["summary"]["v5"]["shared_pairs"] == 52
    assert g3["summary"]["v4"]["exact_ka"] == 11
    assert g3["summary"]["v5"]["exact_ka"] == 17

    # 7. G4 Skills & Schema
    g4 = client.get("/api/skills/g4").get_json()
    assert len(g4["sheets"]) == 3

    sc = client.get("/api/schema").get_json()
    assert sc["total_ka"] == 8
    assert sc["total_ku"] == 55

    # 8. Live classifier on all 5 synthetic samples
    print("\n--- Live Classifier Verification on 5 Demo Samples ---")
    for sample in DEMO_SAMPLES:
        res = client.post(
            "/api/classify",
            data=json.dumps({"text": sample["text"]}),
            content_type="application/json",
        )
        assert res.status_code == 200
        body = res.get_json()
        print(
            f"[{sample['id']}] v4={body['v4']['ku']} (osint={body['v4']['osint_signal']}) | "
            f"v5={body['v5']['ku']} (osint={body['v5']['osint_signal']}) | "
            f"canary={body['stats']['canary_detected']}"
        )
        if sample["id"] == "web_patch_ad":
            assert "Deployment and Maintenance" in body["v5"]["ku"], "Expected v5 to detect Deployment and Maintenance!"
            assert "Deployment and Maintenance" not in body["v4"]["ku"], "Expected v4 NOT to detect Deployment and Maintenance!"
        elif sample["id"] == "pwn_rev_chain":
            assert "Component Reverse Engineering" in body["v4"]["ku"]
            assert "Implementation" in body["v4"]["ku"]
            assert "System Control" in body["v4"]["ku"]
        elif sample["id"] == "crypto_attack":
            assert "Cryptanalysis" in body["v4"]["ku"]
        elif sample["id"] == "forensics_osint_v5":
            assert "Digital Forensics" in body["v5"]["ku"]
            assert body["v5"]["osint_signal"] is True
            assert "Social Engineering" in body["v5"]["ku"]
        elif sample["id"] == "canary_stub":
            assert body["stats"]["canary_detected"] is True
            assert body["stats"]["canary_stripped_blocks"] == 1
            assert body["v4"]["status"] == "unclassified"
            assert body["v5"]["status"] == "unclassified"

    # 9. Verify all DOM IDs referenced in app.js exist in index.html or app.js templates
    root = Path(__file__).resolve().parent
    html_src = (root / "templates" / "index.html").read_text(encoding="utf-8")
    js_src = (root / "static" / "app.js").read_text(encoding="utf-8")
    defined_ids = set(re.findall(r'id="([^"]+)"', html_src)) | set(re.findall(r'id="([^"]+)"', js_src))
    used_ids = set(re.findall(r'getElementById\("([^"]+)"\)', js_src))
    missing_ids = sorted(used_ids - defined_ids)
    assert not missing_ids, f"Missing DOM IDs in HTML/JS: {missing_ids}"
    print(f"DOM ID cross-check passed ({len(used_ids)} referenced IDs verified).")

    print("\nALL HEADLESS API & CLASSIFIER TESTS PASSED!")


if __name__ == "__main__":
    run_tests()

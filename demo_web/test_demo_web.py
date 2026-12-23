"""Headless automated verification suite for the NT140 v11 demo web app."""

import io
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import app as demo_app  # noqa: E402
from data_loader import DEMO_SAMPLES  # noqa: E402


def run_tests() -> None:
    client = demo_app.app.test_client()

    # 1. HTML shell — verify removed sections are gone & v11 is active
    r = client.get("/")
    assert r.status_code == 200, f"GET / failed: {r.status_code}"
    html_body = r.get_data(as_text=True)
    assert "v11" in html_body
    assert "openScriptBtn" not in html_body, "6-minute script button should be removed"
    assert "scriptModal" not in html_body, "6-minute script modal should be removed"
    assert "tab-overview" not in html_body, "Tab 1 (overview) should be removed"
    assert "tab-skills" not in html_body, "Tab 6 (G4 skills) should be removed"

    # 2. Static assets
    for asset in ["/static/styles.css", "/static/app.js"]:
        r = client.get(asset)
        assert r.status_code == 200, f"GET {asset} failed: {r.status_code}"

    # 3. Meta endpoint
    meta = client.get("/api/meta").get_json()
    assert meta["project"]["v11_context_rules"] == 122
    assert meta["corpus_summary"]["total"] == 7744
    assert meta["corpus_summary"]["v4_with_ku"] == 5248
    assert meta["corpus_summary"]["v11_with_ku"] == 5464
    assert meta["corpus_summary"]["v11_coverage_pct"] == 70.56
    assert meta["corpus_summary"]["v11_osint"] == 444

    # 4. Analytics (v11 & v4)
    for ver in ("v11", "v4"):
        an = client.get(f"/api/analytics?version={ver}&group=overall").get_json()
        assert len(an["ka"]) == 8
        assert len(an["ku"]) == 55
        assert len(an["yearly_ka_series"]["Data Security"]) == 6

    # 5. Corpus filtering & detail
    cp_all = client.get("/api/corpus?version=v11&page=1&page_size=20").get_json()
    assert cp_all["total_filtered"] == 7744
    assert len(cp_all["items"]) == 20

    cp_changed = client.get("/api/corpus?changed_only=1&version=v11").get_json()
    assert cp_changed["total_filtered"] > 0

    detail = client.get("/api/corpus/39632").get_json()
    assert detail["record"]["id"] == "39632"
    assert detail["g3_review"] is not None

    # 6. Validation — 100 ID Final Locked (v11)
    vf = client.get("/api/validation/v11_final").get_json()
    assert vf["all_metrics"]["n"] == 100
    assert vf["all_metrics"]["exact_ku"] == 34
    assert vf["all_metrics"]["exact_ka"] == 46
    assert vf["all_metrics"]["non_empty_exact_ku"] == 28
    assert vf["all_metrics"]["non_empty_ref"] == 93
    assert vf["all_metrics"]["tp"] == 71
    assert vf["all_metrics"]["fp"] == 28
    assert vf["all_metrics"]["fn"] == 69
    assert vf["full_enough_metrics"]["n"] == 82
    assert vf["full_enough_metrics"]["exact_ku"] == 25
    assert vf["metadata"]["v9_v10_v11_unchanged"] == 100
    assert vf["metadata"]["empty_1ku_misses"] == 18

    # 7. Validation — G2 (v11 in-sample)
    g2 = client.get("/api/validation/g2").get_json()
    assert g2["v4_metrics"]["exact_ku"] == 96
    assert g2["v11_metrics"]["exact_ku"] == 97
    assert g2["v11_metrics"]["tp"] == 137
    assert g2["v11_metrics"]["fp"] == 3
    assert g2["v11_metrics"]["fn"] == 0

    # 8. Validation — G3 (v11 in-sample)
    g3 = client.get("/api/validation/g3").get_json()
    assert g3["summary"]["total"] == 34
    assert g3["summary"]["v4"]["exact_ku"] == 7
    assert g3["summary"]["v11"]["exact_ku"] == 30
    assert g3["summary"]["v11"]["tp"] == 89
    assert g3["summary"]["v11"]["fp"] == 3
    assert g3["summary"]["v11"]["fn"] == 1

    # 9. Live classifier on all 5 synthetic samples
    print("\n--- Live Classifier Verification (v4 vs v11) on 5 Demo Samples ---")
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
            f"v11={body['v11']['ku']} (osint={body['v11']['osint_signal']}) | "
            f"canary={body['stats']['canary_detected']}"
        )
        if sample["id"] == "web_patch_ad":
            assert "Deployment and Maintenance" in body["v11"]["ku"]
            assert "Deployment and Maintenance" not in body["v4"]["ku"]
        elif sample["id"] == "v11_wpa_ssh":
            assert "Cryptanalysis" in body["v11"]["ku"]
            assert "System Access" in body["v11"]["ku"]
            assert body["diff"]["changed"] is True
        elif sample["id"] == "pwn_rev_chain":
            assert "Component Reverse Engineering" in body["v11"]["ku"]
            assert "Implementation" in body["v11"]["ku"]
            assert "System Control" in body["v11"]["ku"]
        elif sample["id"] == "forensics_osint_v11":
            assert "Digital Forensics" in body["v11"]["ku"]
            assert body["v11"]["osint_signal"] is True
            assert "Social Engineering" in body["v11"]["ku"]
        elif sample["id"] == "canary_stub":
            assert body["stats"]["canary_detected"] is True
            assert body["v4"]["status"] == "unclassified"
            assert body["v11"]["status"] == "unclassified"

    # 10. File upload endpoint (/api/classify-file)
    upload_text = (
        b"We captured an 802.11 WPA2 handshake and decrypted the passphrase with hashcat. "
        b"Fix: replace weak passphrase and enforce validation."
    )
    up_ok = client.post(
        "/api/classify-file",
        data={"file": (io.BytesIO(upload_text), "sample_writeup.txt")},
        content_type="multipart/form-data",
    )
    assert up_ok.status_code == 200
    up_body = up_ok.get_json()
    assert up_body["file"]["name"] == "sample_writeup.txt"
    assert "Cryptanalysis" in up_body["v11"]["ku"]
    assert "Deployment and Maintenance" in up_body["v11"]["ku"]

    up_bin = client.post(
        "/api/classify-file",
        data={"file": (io.BytesIO(b"\x7fELF\x02\x01\x01\x00\x00\x00"), "bad.bin")},
        content_type="multipart/form-data",
    )
    assert up_bin.status_code == 400

    # 11. Verify all DOM IDs referenced in app.js exist in index.html or app.js templates
    root = Path(__file__).resolve().parent
    html_src = (root / "templates" / "index.html").read_text(encoding="utf-8")
    js_src = (root / "static" / "app.js").read_text(encoding="utf-8")
    defined_ids = set(re.findall(r'id="([^"]+)"', html_src)) | set(re.findall(r'id="([^"]+)"', js_src))
    used_ids = set(re.findall(r'getElementById\("([^"]+)"\)', js_src))
    missing_ids = sorted(used_ids - defined_ids)
    assert not missing_ids, f"Missing DOM IDs in HTML/JS: {missing_ids}"
    print(f"DOM ID cross-check passed ({len(used_ids)} referenced IDs verified).")

    print("\nALL V11 HEADLESS API & CLASSIFIER TESTS PASSED!")


if __name__ == "__main__":
    run_tests()

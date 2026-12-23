"""V11: precision/recall refinements learned from G2, G3 and the old diagnostic set."""

from pathlib import Path

import classify_all_v4 as v4
import classify_all_v5 as v5
import classify_all_v7 as v7
import classify_all_v9 as v9
import classify_all_v10 as v10


VERSION = "team_rules_v11_2026-12-22"
BASE_DICTIONARY = Path(__file__).resolve().parent / "keywords_team_pilot_v0.json"
CRE = "Component Reverse Engineering"

V11_NEW_RULES = [
    ("Cryptanalysis", "v11_mobile_aes",
     r"\bSecretKeySpec\b[\s\S]{0,700}\bAES\b[\s\S]{0,700}\b"
     r"(?:decrypt\w*|encrypted|notes\.db|database)\b"),
    ("Cryptanalysis", "v11_wpa_decrypt",
     r"\b(?:802\.11|wpa(?:2)?|wpa[-_]pwd|cap2hashcat|hashcat)\b[\s\S]{0,200}\b"
     r"(?:decrypt\w*|handshake|key|passphrase)\b"),
    ("Cryptanalysis", "v11_wiener_plural", r"\bwiener'?s?\s+attack\b"),
    (CRE, "v11_re_shuffle", r"\bRE\s+the\s+(?:\w+\s+)?(?:algorithm|binary|code|app)\b"),
    (CRE, "v11_buffer_re",
     r"\b(?:gets\s*\(|buffer\s+overflow)\b[\s\S]{0,180}\b"
     r"(?:checksec|stack\s+canary|No canary|NX|PIE|seccomp)\b"),
    ("System Access", "v11_ssh_keys2",
     r"\bssh\s+(?:public|private)\s+keys?\b[\s\S]{0,260}\b"
     r"(?:get\s+(?:us\s+)?in|log\s*in|login|access|compromis\w*|authenticat\w*|credential\w*)\b"),
]
V11_CONTEXT_RULES = v10.V10_CONTEXT_RULES + V11_NEW_RULES


def compile_rules():
    return v4.compile_rules(V11_CONTEXT_RULES)


def classify_text(text, trie, max_depth, rules):
    baseline = rules[:len(v5.V5_CONTEXT_RULES)]
    hits, osint = v4.classify_text(
        text, trie, max_depth, baseline, team_lookup=v5.public_team_lookup,
        refine=lambda clean, hits: v7.refine(clean, hits, rules),
    )
    if v9.FACTORDB_LOOKUP.search(text):
        hits["Cryptanalysis"].add("rule:v9_factordb_lookup")
    if not osint and v9.PUBLIC_LOOKUP.search(text):
        hits["Social Engineering"].add("rule:v9_public_lookup")
        osint = True
    # Short summary/link text with only a generic strings clue is not enough
    # for a full reverse-engineering label.
    if hits.get(CRE) == {"rule:re_strings_binary_context"} and len(text.strip()) < 900:
        del hits[CRE]
    return hits, osint


if __name__ == "__main__":
    v4.main(
        version=VERSION,
        context_rules=V11_CONTEXT_RULES,
        classifier=classify_text,
        description=__doc__,
        version_notes=[
            "",
            "## 3. Thay đổi so với v10",
            "",
            "- Thêm 6 luật ngữ cảnh (tổng 122): mobile AES cryptanalysis, WPA/802.11 decrypt, Wiener plural, RE shorthand, buffer/checksec reverse engineering, SSH public keys access.",
            "- Bỏ CRE khi chỉ có tín hiệu `re_strings_binary_context` trên văn bản tóm tắt dưới 900 ký tự.",
            "- Chỉ phát triển từ G2, G3 và tập chẩn đoán cũ; không dùng lỗi/chi tiết của 100 ID mới.",
        ],
    )

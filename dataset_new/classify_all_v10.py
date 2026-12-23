"""V10: v9 plus local context refinements learned from G2/G3 and the old diagnostic set.

The fresh 100-ID sample drawn after v9 was locked is not used here.
"""

from pathlib import Path

import classify_all_v4 as v4
import classify_all_v5 as v5
import classify_all_v7 as v7
import classify_all_v9 as v9


VERSION = "team_rules_v10_2026-12-22"
BASE_DICTIONARY = Path(__file__).resolve().parent / "keywords_team_pilot_v0.json"

V10_NEW_RULES = [
    # Cookie tampering: decoding/re-encoding a session cookie changes a stored field.
    ("Data Integrity and Authentication", "v10_cookie_tamper",
     r"\bsession\s+cookies?\b[\s\S]{0,220}\b(?:decod\w*|re-?encod\w*|base32|base64)\b"),
    # Solidity/Web3 contract logic and authority checks.
    ("Implementation", "v10_solidity_logic",
     r"\b(?:solidity|smart\s+contract|erc20|evm|web3)\b[\s\S]{0,260}\b"
     r"(?:vulnerab\w*|purpose|function|drain\w*|redeem\w*|withdraw\w*|attack|exploit|bonus|tx\.origin)\b"),
    ("Access Control", "v10_solidity_access",
     r"\b(?:solidity|smart\s+contract|erc20|evm|web3)\b[\s\S]{0,260}\b"
     r"(?:manager|owner|onlyowner|modifier|tx\.origin|access\s+control|redeemers?|bonus|drain\w*|withdraw\w*)\b"),
    # Web same-origin/SAN-wildcard proxy flow and explicit bearer token replay.
    ("Implementation", "v10_same_origin_proxy",
     r"\b(?:same-origin|same origin|san\s+wildcard)\b[^.!?\n]{0,140}"
     r"\b(?:request|proxy|payload|browser|admin)\b|"
     r"\b(?:proxy|serve\s+payload)\b[^.!?\n]{0,120}\b(?:admin|second\s+request|same-origin)\b"),
    ("System Access", "v10_bearer_token",
     r"\bAuthorization\s*:\s*Bearer\b[\s\S]{0,180}\b(?:curl|GET|request|flag|/flag)\b|"
     r"\bcurl\b[\s\S]{0,160}\bAuthorization\s*:\s*Bearer\b"),
]
V10_CONTEXT_RULES = v9.V9_CONTEXT_RULES + V10_NEW_RULES


def compile_rules():
    return v4.compile_rules(V10_CONTEXT_RULES)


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
    return hits, osint


if __name__ == "__main__":
    v4.main(
        version=VERSION,
        context_rules=V10_CONTEXT_RULES,
        classifier=classify_text,
        description=__doc__,
        version_notes=[
            "",
            "## 3. Thay đổi so với v9",
            "",
            "- Thêm 5 luật ngữ cảnh (tổng 116): cookie tampering, Solidity logic/access, same-origin/SAN proxy, bearer token replay.",
            "- Chỉ phát triển từ G2, G3 và tập chẩn đoán cũ; không dùng lỗi của 100 ID mới.",
            "- Đây là thử nghiệm; v9 đã khóa vẫn là mốc so sánh.",
        ],
    )

"""V9 prototype for direction A: curated context rules on top of v7.

This is an exploratory version. G2/G3 were used to build v5-v7 and the
blind set was inspected for error analysis, so all comparisons are diagnostic,
not an official accuracy estimate.
"""

import re
from pathlib import Path

import classify_all_v4 as v4
import classify_all_v5 as v5
import classify_all_v7 as v7


VERSION = "team_rules_v9_2026-12-22"
BASE_DICTIONARY = Path(__file__).resolve().parent / "keywords_team_pilot_v0.json"

V9_NEW_RULES = [
    # Cryptanalysis: classical attacks, attacks named after authors/tools,
    # PRNG predictability, repeated-key XOR code, and password cracking.
    ("Cryptanalysis", "v9_classical",
     r"\b(?:frequency\s+analysis|partial\s+key|known\s+plaintext|chosen\s+plaintext|"
     r"ciphertext-only|key\s+is\s+partially|partially\s+recover\w*|cipher\s+identification)\b|"
     r"鍵を部分的|部分的に復元"),
    ("Cryptanalysis", "v9_wiener_attack",
     r"\b(?:wiener(?:'s)?\s+attack|owiener|h[åa]stad(?:'s)?\s+broadcast|factordb|"
     r"pollard(?:'s)?\s+(?:rho|p-1)|shared\s+modulus|common\s+modulus|"
     r"fermat\s+primality\s+test|legendre\s+symbol|small\s+public\s+exponent|related\s+message\s+attack|padding\s+oracle|broadcast\s+attack)\b"),
    ("Cryptanalysis", "v9_prng_predict",
     r"\b(?:predict\w*|recover\w*|break\w*)\b[^.!?\n]{0,90}\b(?:prng|lcg|mersenne\s+twister|"
     r"mt19937|random\s+output|random\s+generator|random\s+number\s+generators?|python'?s\s+random|"
     r"output\s+of\s+(?:the\s+)?(?:prng|generator))\b|"
     r"\b(?:prng|lcg|mersenne\s+twister|mt19937)\b[\s\S]{0,160}\b"
     r"(?:predict\w*|recover\w*)\b"),
    ("Cryptanalysis", "v9_xor_code",
     r"\bzip\([^\n]{0,120}\bcycle\([^\n]{0,80}\)[^\n]{0,100}\^|"
     r"\ba\s*\^\s*b\s+for\s+a\s*,\s*b\s+in\s+zip\("),
    ("Cryptanalysis", "v9_password_crack",
     r"\b(?:zip|archive|rar|7z)\b[\s\S]{0,300}\b(?:john\s+the\s+ripper|hashcat|"
     r"rockyou|dictionary\s+attack|password\s+cracking)\b|"
     r"\b(?:john\s+the\s+ripper|hashcat|rockyou|dictionary\s+attack|password\s+cracking)\b"
     r"[\s\S]{0,300}\b(?:zip|archive|rar|7z)\b|"
     r"\b(?:bruteforc\w*\s+each\s+character\s+of\s+the\s+key|base_n_decode)\b"),
    # Digital Forensics: concrete forensic tools/artifacts and audio/git evidence.
    ("Digital Forensics", "v9_forensic_tools",
     r"\b(?:foremost|scalpel|photorec|steghide|stegsolve|outguess|audacity|"
     r"spectrogram|sonic\s*visuali[sz]er|volatility|bulk_extractor|autopsy|"
     r"registry\s*explorer|regripper|file\s+carving|magic\s+bytes|file\s+magic|"
     r"corrupted\s+(?:zip|archive|file))\b|"
     r"\bbinwalk\b[\s\S]{0,260}\b(?:file\s*system|filesystem|mount|extract|offset|skip|image)\b|"
     r"\bgit\s+(?:log|reflog|cat-file|show|fsck)\b|"
     r"\.git(?:/|\b)[^.!?\n]{0,120}\b(?:recover\w*|history|commit\w*|secret|password|flag|leak\w*|object\w*)\b"),
    ("Digital Forensics", "v9_audio_forensics",
     r"\b(?:\.mp3\b|\.wav\b|audio\s+(?:file|steg\w*|analysis))\b"
     r"[^.!?\n]{0,120}\b(?:spectro\w*|audacity|decode|recover|flag|analy\w*|listen|sound|music)\b"),
    ("Digital Forensics", "v9_git_forensics",
     r"\b(?:git\s+(?:log|reflog|clone|show|cat-file|fsck)|\.git(?:/|\\b))\b"
     r"[^.!?\n]{0,120}\b(?:recover\w*|history|commit\w*|secret|password|flag|leak\w*|object\w*)\b"),
    # Implementation: client-side/hidden state, extra injection families,
    # SSRF by image URL, curl + ip parameter, Solidity logic.
    ("Implementation", "v9_hidden_client",
     r"\b(?:hidden\s+(?:input|field|value|parameter)|input\s+type\s*=\s*[\"']hidden|"
     r"devtools?|f12|javascript\s*:\s*(?:url|alert|fetch)?|csrf(?:\s+token)?|"
     r"pop-?up\s+blocker|self[- ]submitting\s+form)\b"),
    ("Implementation", "v9_injection_extra",
     r"\b(?:neo4j|cypher|load\s+csv|graphql|ldap\s+injection|xpath\s+injection|ssti|"
     r"template\s+injection|nosql|mongodb|xss|csrf|ssrf|command\s+injection|"
     r"os\s+command\s+injection)\b|\bgets\s*\([^)]{0,30}\)|\bformat\s+string\b|"
     r"\blogic\s+(?:bug|flaw|error)\b|\brace\s+condition\b|\btype\s+juggling\b|"
     r"\bprototype\s+pollution\b"),
    ("Implementation", "v9_client_validation",
     r"\b(?:client[- ]side\s+(?:checker|validation|check|validat\w*)|"
     r"variation\s+selector\w*|unicode\s+variation|hidden\s+parameter|debug\s+value|"
     r"tamper\w*\s+the\s+(?:parameter|value)|change\s+the\s+value)\b"),
    ("Implementation", "v9_web_ssrf",
     r"\b(?:image\s+url|url\s+of\s+(?:an?\s+)?image|server[- ]side\s+request\s+forgery|"
     r"ssrf|fetch\w*\s+(?:the\s+)?(?:url|image))\b"),
    ("Implementation", "v9_cmd_curl",
     r"\b(?:curl\s+-sL?|ip\s+parameter|parameter\s+ip|execute\s+curl|shell\s+command|"
     r"command\s+injection)\b"),
    ("Implementation", "v9_solidity_logic",
     r"\b(?:solidity|smart\s+contract|erc20|evm)\b[^.!?\n]{0,120}"
     r"\b(?:vulnerab\w*|access\s+control|drain|withdraw|logic|manager|modifier|owner)\b"),
    ("Access Control", "v9_solidity_access",
     r"\b(?:solidity|smart\s+contract|erc20|evm)\b[^.!?\n]{0,120}"
     r"\b(?:access\s+control|drain|withdraw|manager|modifier|onlyowner|authorization|owner)\b"),
    # System Access and System Control.
    ("System Access", "v9_ssh_login",
     r"\b(?:ssh\s+(?:public\s+|private\s+)?keys?|authorized_keys|ssh\s+keys?)\b"
     r"[^.!?\n]{0,180}\b(?:get\s+(?:us\s+)?in|log\s*in|login|access|compromis\w*|"
     r"authenticat\w*|credential\w*)\b|(?:\.bash_history|\bbash\s+history)\b"
     r"[^.!?\n]{0,160}\b(?:password|credential|ssh|login)\b|"
     r"\b(?:try\s+to\s+)?login\b[^.!?\n]{0,100}\bipv[46]\b"),
    ("System Control", "v9_jail_escape",
     r"\b(?:pyjail|jail\s+escape|escape\s+(?:the\s+)?(?:python\s+)?(?:jail|sandbox|vim)|"
     r"sandbox\s+escape|restricted\s+shell\s+escape|shell\s+escape|:sh\b|:shell\b|"
     r"banned\s+words?)\b"),
    # Component Reverse Engineering and network/secure communication.
    ("Component Reverse Engineering", "v9_qemu_re",
     r"\bqemu\b[^.!?\n]{0,120}\b(?:escape|emulat\w*|device|vulnerab\w*|binary|source)\b"),
    ("Component Reverse Engineering", "v9_re_strings",
     r"\b(?:strings\s+(?:on\s+)?(?:the\s+)?(?:binary|program|executable)|"
     r"reverse\s+the\s+(?:algorithm|binary|code|app)|"
     r"\bRE\s+the\s+(?:algorithm|binary|code|app)|"
     r"compiled\s+binary[\s\S]{0,260}\b(?:strings|password|flag|analyz\w*|extract)\b)\b"),
    ("Secure Communication Protocols", "v9_tls_cert",
     r"\b(?:certificate\s+san|san\s+wildcard|wildcard\s+certificate|tls\s+handshake|"
     r"keylog\s+file|decrypt(?:ing)?\s+(?:tls|https|http2|http/2)|wpa[-_]pwd|802\.11)\b"),
    ("Network Architecture", "v9_ipv6_net",
     r"\b(?:ipv6|link[- ]local|ifconfig|ip\s+neigh|arp\s+-an?|routing\s+table|subnet|vlan|"
     r"network\s+topology)\b[^.!?\n]{0,100}\b(?:interface|connect\w*|host|login|route\w*|"
     r"neigh\w*|address\w*)\b"),
    ("Cryptography", "v9_encoding_context",
     r"\b(?:base_n_decode|base\d+decode)\b|alphabet\[[^\]]+%\s*\d+\]|"
     r"\bbinary\s*\(base\s*2\)|\bbase\s*2\b[^.!?\n]{0,80}\b(?:ascii|binary|whitespace|convert)\b|"
     r"\bwhitespaces?\b[^.!?\n]{0,120}\b(?:binary|ascii|convert|text|hidden)\b|"
     r"\bmd5\s*\(\s*\$[A-Za-z_][^)\n]{0,60}\)"),
    ("Data Integrity and Authentication", "v9_cookie_tamper",
     r"\b(?:session\s+)?cookies?\b[^.!?\n]{0,120}\b(?:base32|base64|decode|re-?encod\w*|tamper\w*|modify|forge)\b|"
     r"\b(?:base32|base64)\b[^.!?\n]{0,80}\bcookies?\b"),
    ("Implementation", "v9_regex_injection",
     r"\b(?:regex|regular expression)\b[^.!?\n]{0,100}\b(?:injection|payload|user input|concatenat\w*)\b|"
     r"\bre\.(?:search|match|findall)\s*\([^)\n]{0,160}\+\s*(?:name|username|query|input|user_input)\b"),
]
V9_CONTEXT_RULES = v7.V7_CONTEXT_RULES + V9_NEW_RULES

FACTORDB_LOOKUP = re.compile(
    r"\b(?:requests\.get|urlopen|fetch|download|curl)\b[\s\S]{0,180}\bfactordb\.com\b|"
    r"\bfactordb\.com\b[\s\S]{0,180}\b(?:requests\.get|urlopen|fetch|download|curl)\b",
    re.I,
)
PUBLIC_LOOKUP = re.compile(
    r"\bsearch(?:ed|ing|es)?\b[^.\n]{0,90}\b(?:photo|picture|maps?|video|youtube|airline|"
    r"coordinates|location|spot)\b|"
    r"\b(?:put|mark|locate|find)\b[^.\n]{0,80}\b(?:on\s+(?:a\s+|the\s+)?)?maps?\b"
    r"[^.\n]{0,100}\b(?:found|coordinates|location|spot)\b|"
    + FACTORDB_LOOKUP.pattern,
    re.I,
)


def compile_rules():
    return v4.compile_rules(V9_CONTEXT_RULES)


def classify_text(text, trie, max_depth, rules):
    baseline = rules[:len(v5.V5_CONTEXT_RULES)]
    hits, osint = v4.classify_text(
        text, trie, max_depth, baseline, team_lookup=v5.public_team_lookup,
        refine=lambda clean, hits: v7.refine(clean, hits, rules),
    )
    if FACTORDB_LOOKUP.search(text):
        hits["Cryptanalysis"].add("rule:v9_factordb_lookup")
    if not osint and PUBLIC_LOOKUP.search(text):
        hits["Social Engineering"].add("rule:v9_public_lookup")
        osint = True
    return hits, osint


if __name__ == "__main__":
    v4.main(
        version=VERSION,
        context_rules=V9_CONTEXT_RULES,
        classifier=classify_text,
        description=__doc__,
        version_notes=[
            "",
            "## 3. Thay đổi so với v7",
            "",
            "- Giữ từ điển v0 254 từ + `V4_EXTRA_TERMS` và toàn bộ 87 luật/filters của v7; không dùng raw bộ 1.162 từ như v8.",
            "- Bổ sung 24 luật ngữ cảnh chọn lọc (tổng 111 luật): Cryptanalysis, Digital Forensics, Implementation, Access Control, System Access, System Control, CRE, Secure Communication Protocols, Network Architecture, Cryptography, Data Integrity and Authentication.",
            "- Tìm kiếm cục bộ trong câu/đoạn, ưu tiên bằng chứng hành động + đối tượng; thêm phát hiện tra cứu công khai (`factordb`, tìm ảnh/bản đồ/video) ở văn bản gốc trước khi loại URL.",
            "- G2, G3 và bộ 100 bài mù (ngoài repo) đã được xem để phân tích lỗi; mọi đối chiếu của v9 là in-sample/thăm dò, không phải kết quả độc lập.",
        ],
    )

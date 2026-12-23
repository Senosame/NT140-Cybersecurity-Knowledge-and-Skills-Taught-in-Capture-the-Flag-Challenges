"""V7: refine G2/G3 errors without changing the 8 KA/55 KU schema.

Focus: use context rules and low-risk guards for the G2 100-case assisted
review set and G3 34-case Attack-Defense review set. Both sets were used to
diagnose rules, so comparisons on them are in-sample.
"""

import re

import classify_all_v4 as v4
import classify_all_v5 as v5
import classify_all_v6 as v6


VERSION = "team_rules_v7_2026-12-21"
CRE = "Component Reverse Engineering"
SYSTEM_CONTROL = "System Control"
CSA = "Common Systems Architecture"

STRONG_REVERSE = re.compile(
    r"\b(?:reverse[- ]?engineer\w*|decompil\w*|disassembl\w*|ghidra|ida(?:\s*pro)?|"
    r"radare2?|objdump|readelf|angr|cutter|binary\s+ninja|deobfuscat\w*|"
    r"\.pyc\b|\.wasm\b)\b", re.I)
ADMIN_PATTERN = re.compile(next(p for ku, source, p in v4.V4_CONTEXT_RULES
                               if source == "org_admin_hardening"), re.I | re.S)
AC_PATTERN = re.compile(next(p for ku, source, p in v4.V4_CONTEXT_RULES
                            if source == "v4_access_control_context"), re.I | re.S)
NETWORK_PATTERN = next(p for ku, source, p in v4.V4_CONTEXT_RULES
                       if source == "conn_defense_tool_action")
NI_PATTERN = re.compile(next(p for ku, source, p in v4.V4_CONTEXT_RULES
                             if source == "conn_protocol_mechanism"), re.I | re.S)
NETWORK_FIXED = re.compile(NETWORK_PATTERN.replace("|ids|ips|", "|(?-i:IDS|IPS)|"),
                           re.I | re.S)
CRYPTO_CONTEXT = re.compile(
    r"\b(?:rsa|aes|des|3des|cipher\w*|encrypt\w*|cryptograph\w*|plaintext|ciphertext|"
    r"hmac|signature|hash\w*|password|crypto|keys?|public key|private key)\b", re.I)

V7_NEW_RULES = [
    # --- Cryptography: block encryption with XOR; not every mention of
    # decrypting is a cryptography topic (filter below handles incidental use).
    ("Cryptography", "v7_xor_cipher_context",
     r"\bxor\b[^.!?\n]{0,110}\b(?:encrypt\w*|blockencrypt\w*|ciphertext|keybuffer)\b|"
     r"\b(?:encrypt\w*|blockencrypt\w*|ciphertext|keybuffer)\b"
     r"[^.!?\n]{0,110}\bxor\b"),
    # --- Cryptanalysis: standard concrete attack descriptions.
    ("Cryptanalysis", "v7_factorization",
     r"\b(?:fermat|pollard(?:\s+rho)?)\s+factor(?:ization)?\b|"
     r"\bfactor(?:ing|ed)?\s+(?:the\s+)?(?:rsa\s+)?(?:modulus|key|n)\b|"
     r"\b(?:recover\w*|compute|derive)\b[^.!?\n]{0,90}\bfactorization\b"),
    ("Cryptanalysis", "v7_known_bits",
     r"\bknown\s+(?:high|low)[- ]bit\s+attacks?\b|"
     r"\b(?:low|high)\s+\d+\s+bits\b[^.!?\n]{0,60}\b(?:removed|known|missing)\b|"
     r"\bsmall_roots\b"),
    ("Cryptanalysis", "v7_iv_forgery",
     r"\b(?:new|forged?)\s+iv\b|"
     r"\biv\b[^.!?\n]{0,80}\b(?:not\s+(?:part of|covered)|change|modify|forge|xor)\b"),
    ("Cryptanalysis", "v7_key_bruteforce",
     r"\b(?:brute[- ]?forc\w*|bruteforc\w*|bruting)\b[^.!?\n]{0,110}"
     r"\b(?:secret(?:[ _]?keys?)?|keys?|integer|timestamps?|master key)\b|"
     r"\b(?:try|trying|tries)\s+(?:out\s+)?all\s+(?:possible\s+)?"
     r"(?:timestamps|keys|seeds|combinations)\b|"
     r"\b(?:сбрут\w*|перебир\w*)\b[^.!?\n]{0,110}\b(?:integer|keys?|secret|seed|state|hashid)\b"),
    # --- Implementation: language-independent bug logic, PRNG state and SQLi.
    ("Implementation", "v7_sql_interpolation",
     r"\b(?:select|update|delete)\b[^.\n]{0,120}\bwhere\b[^.\n]{0,120}"
     r"(?:=\s*['\"]\{|['\"][^'\"\n]{0,80}\{|%s|\+\s*['\"]|['\"]\s*\+)"),
    ("Implementation", "v7_prng_state",
     r"\b(?:mt19937|mersenne\s+twister)\b[^.!?\n]{0,140}"
     r"\b(?:predictable|raw output|recover\w*|state|weak|not safe)\b|"
     r"\b(?:predictable|recover\w*)\b[^.!?\n]{0,100}\b(?:mt19937|mersenne\s+twister)\b"),
    ("Implementation", "v7_condition_logic",
     r"\breturns?\s+`?1`?\s+if\b[\s\S]{0,220}"
     r"\b(?:command|input|password|parameter|argument|request)\b|"
     r"\bconditions?\s+(?:are|is)\s+met\b[\s\S]{0,220}"
     r"\b(?:command|input|password|parameter)\b"),
    # --- Access Control: object sharing and IDOR in non-English writeups.
    ("Access Control", "v7_share_arbitrary",
     r"\bshar(?:e|ed|ing)\b[^.!?\n]{0,100}\b(?:notes?|files?|documents?|records?|resources?)\b"
     r"[^.!?\n]{0,100}\b(?:arbitrary|another|other|any)\s+(?:user|viewer|account)\b|"
     r"\bshar(?:e|ed|ing)\b[^.!?\n]{0,80}\b(?:arbitrary|another|other)\s+(?:user|viewer)\b"
     r"[^.!?\n]{0,80}\b(?:notes?|files?|documents?|records?|resources?)\b"),
    ("Access Control", "v7_idor_resource",
     r"\bidor\b[\s\S]{0,240}\b(?:documents?|files?|records?|orders?|profiles?|"
     r"objects?|users?|passwords?)\b|"
     r"\b(?:documents?|files?|records?|orders?|profiles?|objects?)\b"
     r"[\s\S]{0,120}\bidor\b"),
    # --- System Access: recovering credentials and trying them on an account.
    ("System Access", "v7_recovered_login",
     r"\b(?:recover\w*|find|found|guess\w*|brute[- ]?forc\w*)\b[^.!?\n]{0,90}"
     r"\b(?:password|credentials?|master key)\b[^.!?\n]{0,240}"
     r"\b(?:try_login|log\s*in|login|authenticate|sign\s*in)\b|\btry_login\s*\("),
    # --- System Control: heap/libc and GOT leaks used in exploitation.
    (SYSTEM_CONTROL, "v7_libc_leak",
     r"\b(?:unsorted|large)\s+bins?\b[^.!?\n]{0,100}\b(?:libc|leak\w*|pointer|address)\b|"
     r"\bleak\w*\b[^.!?\n]{0,110}\b(?:libc\s+(?:pointer|base|address|leak)|got[- ]?entry|got\[[^\]]+\])\b"),
    # --- Component Reverse Engineering: Russian-language writeups (IDA,
    # reversing a neural-network model). Same KU as English tool contexts.
    (CRE, "v7_cre_russian",
     r"\b(?:ida|ид(?:а|ы|е|у|ой))\b[\s\S]{0,140}"
     r"\b(?:функци\w*|бинар\w*|код\w*|дизассембл\w*|декомпил\w*)\b|"
     r"\b(?:реверс\w*|отреверс\w*|дизассембл\w*|декомпил\w*)\b[\s\S]{0,140}"
     r"\b(?:функци\w*|бинар\w*|модел\w*|нейрон\w*|нейросет\w*|алгоритм\w*)\b"),
]
V7_CONTEXT_RULES = v6.V6_CONTEXT_RULES + V7_NEW_RULES


def refine(clean, hits, rules):
    # First apply v6 filters and add v6 rules, using passed slice only.
    v6.refine(clean, hits, rules[:len(v6.V6_CONTEXT_RULES)])

    # A short TL;DR-only note with no code blocks is a summary, not a write-up
    # with enough evidence to assign KU labels (G2 case 25752 is the example).
    if re.match(r"(?is)^\s*tl;?dr\b", clean) and "```" not in clean and len(clean) < 500:
        hits.clear()
        return

    # Keep v4 Network Defense contexts, but require uppercase IDS/IPS or a
    # real firewall/defense term; lowercase 'flag ids' and 'ids)]' are names,
    # not intrusion-detection systems.
    nd = hits.get("Network Defense")
    if nd and "rule:conn_defense_tool_action" in nd and not NETWORK_FIXED.search(clean):
        nd.discard("rule:conn_defense_tool_action")
        if not nd:
            del hits["Network Defense"]

    # org_admin_hardening can fire on a user-facing configurator or on a
    # script line "Host is patched, we ignore it"; those are not operational
    # administration advice.
    sa = hits.get("Systems Administration")
    if sa and "rule:org_admin_hardening" in sa:
        matches = list(ADMIN_PATTERN.finditer(clean))

        def noisy(m):
            text = m.group().lower()
            if re.search(r"allows?\s+users?\s+to\s+configur", text):
                return True
            if text.strip() == "host is patched":
                tail = clean[m.end():m.end() + 90].lower()
                return bool(re.search(r"ignore|skip|exit\(", tail))
            return False

        if matches and all(noisy(m) for m in matches):
            sa.discard("rule:org_admin_hardening")
            if not sa:
                del hits["Systems Administration"]

    # A compiler/assembly writeup and a web-service source audit are not
    # automatically reverse engineering. Require an explicit reversing cue
    # when the only hit is v4_binary_reverse_context.
    cre = hits.get(CRE)
    if cre == {"rule:v4_binary_reverse_context"} and not STRONG_REVERSE.search(clean):
        del hits[CRE]

    # "Java Virtual Machine"/JVM analogy is not Common Systems Architecture.
    csa = hits.get(CSA)
    if csa == {"term:virtual machine"}:
        occurrences = list(re.finditer(r"virtual\s+machine", clean, re.I))
        if occurrences and all(
                re.search(r"(?:java|jvm)[^.\n]{0,70}$", clean[max(0, m.start() - 90):m.start()], re.I)
                for m in occurrences):
            del hits[CSA]

    # A protocol term only meets "state" across a sentence boundary
    # ("tcp/8080. It keeps its state ...") is not protocol analysis.
    ni = hits.get("Network Implementations")
    if ni == {"rule:conn_protocol_mechanism"}:
        matches = list(NI_PATTERN.finditer(clean))
        if matches and all(re.search(r"[.!?]\s", m.group()) for m in matches):
            del hits["Network Implementations"]

    # A YAML `acl:` line next to ordinary "access to ..." is configuration
    # syntax, not an access-control finding.
    ac = hits.get("Access Control")
    if ac == {"rule:v4_access_control_context"}:
        matches = list(AC_PATTERN.finditer(clean))
        if matches and all("```yaml" in m.group().lower() and m.group().strip().lower().endswith("acl")
                           for m in matches):
            del hits["Access Control"]

    # Encoding plumbing is not Cryptography once Implementation is also
    # present (e.g. base64 for an exploit payload).
    if (hits.get("Cryptography") == {"rule:ctf_basic_encoding_extended"}
            and "Implementation" in hits):
        del hits["Cryptography"]

    # A lone incidental use of "decrypting" (travel directions/flag format)
    # is not a Cryptography topic; keep it when a crypto term is near.
    if hits.get("Cryptography") == {"term:decrypt"}:
        contextual = False
        for m in re.finditer(r"\bdecrypt\w*\b", clean, re.I):
            window = clean[max(0, m.start() - 90):m.end() + 90]
            if CRYPTO_CONTEXT.search(window):
                contextual = True
                break
        if not contextual:
            del hits["Cryptography"]

    # Add v7 rules on light Markdown-normalized text.
    prose = re.sub(r"[ \t]+", " ", clean.replace("`", "").replace("**", ""))
    for ku, source, pattern in rules[len(v6.V6_CONTEXT_RULES):]:
        if pattern.search(prose):
            hits[ku].add("rule:" + source)


def compile_rules():
    return v4.compile_rules(V7_CONTEXT_RULES)


def classify_text(text, trie, max_depth, rules):
    baseline = rules[:len(v5.V5_CONTEXT_RULES)]
    return v4.classify_text(text, trie, max_depth, baseline,
                            team_lookup=v5.public_team_lookup,
                            refine=lambda clean, hits: refine(clean, hits, rules))


if __name__ == "__main__":
    v4.main(version=VERSION, context_rules=V7_CONTEXT_RULES, classifier=classify_text,
            description=__doc__, version_notes=[
                "",
                "## 3. Thay đổi so với v6",
                "",
                "- Sửa dương tính giả của Network Defense (ids/ips viết thường), Systems Administration, CRE, CSA và ACL YAML.",
                "- Bổ sung Cryptanalysis: factorization, known bits, IV, brute-force khóa/seed.",
                "- Bổ sung Implementation: SQL interpolation, MT19937, logic điều kiện; Access Control: IDOR/share; System Control: libc/GOT leak.",
                "- Bổ sung ngữ cảnh tiếng Nga cho Component Reverse Engineering.",
                "- G2 và G3 là hai tập chẩn đoán; mọi đối chiếu là in-sample.",
            ])

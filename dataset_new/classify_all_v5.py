"""V5: context rules for maintenance, network defense, administration and public team data."""

import re

import classify_all_v4 as v4


VERSION = "team_rules_v5_2026-12-21"
MAINTENANCE = "Deployment and Maintenance"

# Bound the evidence to the same sentence. In particular, ids, IPs, login
# and blocks of data are not evidence of a network control.
CONTROL = (
    r"\b(?:(?<!application )firewalls?|iptables|nftables|snort|suricata|honeypots?|"
    r"packet filter(?:ing)?|intrusion (?:detection|prevention)(?: system)?|"
    r"(?-i:IDS|IPS)(?=\s+(?:rules?|signatures?|alerts?|sensors?|logs?)\b))\b"
)
DEFENSE_ACTION = (
    r"\b(?:block(?:s|ed|ing)?|drop(?:s|ped|ping)?|deny|denies|denied|"
    r"reject(?:s|ed|ing)?|detect(?:s|ed|ing)?|filter(?:ed|ing)?|"
    r"prevent(?:s|ed|ing)?|alert(?:ed|ing)?|action=(?:allow|deny|block))\b"
)
NETWORK_EVIDENCE = (
    r"\b(?:packets?|connections?|ports?|traffic|intrusions?|signatures?|"
    r"tcp|udp|inbound|outbound|incoming|outgoing|network|ip addresses?|"
    r"requests?|scans?|alerts?|action=(?:allow|deny|block))\b"
)
TRAFFIC = (
    r"\b(?:pcap|wireshark|tcpdump|tshark|network traffic|packet analysis|flow analysis)\b"
)
THREAT = (
    r"\b(?:malicious (?:traffic|packets?|connections?|activity)|intrusions?|"
    r"attack (?:traffic|packets?|detection)|suspicious (?:traffic|connections?))\b"
)
FLEET = (
    r"\b(?:servers|systems|containers|hosts|workstations|machines|endpoints|"
    r"fleet|infrastructure|production (?:server|cluster|database|environment)|"
    r"enterprise network|domain controllers?|server cluster|data center)\b"
)
ADMIN_ACTION = (
    r"\b(?:harden(?:ed|ing)?|patch(?:ed|ing)?|(?:apply|applied|install|installed) security updates|"
    r"enforce(?:d)? (?:a )?security baseline|roll(?:ed)? out (?:updates|patches)|"
    r"rotat(?:e|ed|ing) (?:keys|credentials)|restor(?:e|ed|ing) (?:from )?backups?|"
    r"configur(?:e|ed|ing) (?:automatic updates|backups|access policies)|"
    r"(?:enforce|enforced|deploy|deployed) group policy|"
    r"disable(?:d)? (?:root login|password authentication))\b"
)


def nearby(left, right):
    gap = r"[^.!?\n]{0,85}"
    return rf"{left}{gap}{right}|{right}{gap}{left}"


NEW_RULES = [
    # A patch heading alone, fixing a script, or patching a local binary
    # to bypass a check does not imply maintenance of the service.
    (MAINTENANCE, "v5_remediation_section",
     r"(?m)^[ \t]*(?:#{1,6}[ \t]+|\*{2})(?:(?:the|intended|potential) )?"
     r"(?:patch(?:ing)?|fix(?:ing)?|mitigation|remediation)"
     r"(?: it| the (?:vulnerability|backdoor|bug))?:?(?:\*{2})?[ \t]*\r?\n"
     r"(?:(?!\n#|patch (?:the )?binary|bypass (?:the )?check).){0,450}?"
     r"\b(?:replac\w*|chang\w*|correct\w*|restrict\w*|delet\w*|remov\w*|"
     r"generat\w*|get rid of|bind\w*|validat\w*|disabl\w*|upgrad\w*|"
     r"blocklist|mitigation|we can (?:just )?patch|fix is [^\n]{1,100}\n```|unsafe|instead of)\b"),
    (MAINTENANCE, "v5_security_fix",
     r"\b(?:patch(?:ed|ing)?|fix(?:ed|ing)?|remediat(?:e|ed|ing)) "
     r"(?:(?:the|this|a|our) )?(?:security (?:bug|flaw|issue)|vulnerabilit(?:y|ies)(?! function)|"
     r"backdoor|auth(?:entication)? bypass|injection flaw|access control bug)\b|"
     r"\b(?:fix|patch|mitigation):(?:\*{2})?\s+(?:bind|replace|disable|remove|"
     r"validate|restrict|upgrade|sanitize|update|add|use parameterized)\b|"
     r"\b(?:our|the) (?:fix|patch) (?:restricted|disabled|prevented|blocked|removed)\b|"
     r"\b(?:patch(?:ed|ing)?|fix(?:ed|ing)?) (?:the |our )?(?:service|application|server) "
     r"(?:to|by) (?:prevent|block|restrict|remov|disabl|validat|sanitiz|reject)\w*\b"),
    (MAINTENANCE, "v5_insecure_deployment",
     nearby(r"\b(?:misconfigur\w*|deploy(?:ment)? (?:error|mistake)|"
            r"insecure defaults?|incorrect configuration|configured to)\b",
            r"\b(?:same password|shared credentials|default (?:password|credentials)|"
            r"public(?:ly)? (?:accessible|readable|exposed)|exposed|unauthenticated|"
            r"anonymous access|allow anonymous|disable authentication|authentication disabled)\b")
     + r"|\b(?:preventing|disabling|blocking)\b[^.\n]{0,65}\b(?:cookies?|"
       r"authentication|access checks?|authorization)\b[^.\n]{0,50}\b(?:commented out|disabled)\b"),
    ("Network Defense", "v5_network_control",
     rf"{CONTROL}(?=[^.!?\n]{{0,120}}{NETWORK_EVIDENCE})[^.!?\n]{{0,85}}{DEFENSE_ACTION}"
     rf"|{DEFENSE_ACTION}(?=[^.!?\n]{{0,120}}{NETWORK_EVIDENCE})[^.!?\n]{{0,85}}{CONTROL}"
     + rf"|\b(?:configur(?:e|ed|ing)|enabl(?:e|ed|ing)|deploy(?:ed|ing)?) (?:the |a )?{CONTROL}"
       rf"|\b(?:add|added|write|wrote|apply|applied) (?:a |an |the )?{CONTROL} (?:rules?|signatures?)\b"),
    ("Network Defense", "v5_traffic_detection", nearby(TRAFFIC, THREAT)),
    ("Systems Administration", "v5_admin_fleet", nearby(ADMIN_ACTION, FLEET)),
]
REPLACED = {"conn_defense_tool_action", "conn_traffic_analysis", "org_admin_hardening"}
V5_CONTEXT_RULES = [rule for rule in v4.V4_CONTEXT_RULES if rule[1] not in REPLACED] + NEW_RULES

TEAM_FILE = re.compile(r"(?<![\w.-])teams\.json(?![\w.-])", re.I)
FETCH = re.compile(
    r"\b(?:requests\.get|urlopen|fetch|curl|wget|download(?:ed)?|quer(?:y|ied)|"
    r"retriev(?:e|ed)|fetch(?:ed)?|look(?:ed)? up|read|check(?:ed)?|GET)\b", re.I)
TEAM_DATA = re.compile(
    r"\b(?:flag_ids|flag[- ]store ids?|team[_ -]?(?:ids?|names?|data|list|addresses)|"
    r"list of teams|per team|scoreboard|public(?:ly)?(?: available| accessible)?)\b", re.I)
PUBLICATION = re.compile(r"\b(?:publish(?:es|ed)?|lists?|provides?|contains?)\b", re.I)


def public_team_lookup(text):
    """Check only a small window; don't reintroduce URL tokens into other KUs."""
    for match in TEAM_FILE.finditer(text):
        before = text[max(0, match.start() - 140):match.start()]
        after = text[match.end():match.end() + 140]
        window = before + match.group() + after
        if v4.OSINT_NEGATIVE.search(window) or re.search(
                r"\b(?:localhost|127\.0\.0\.1|local (?:file|teams\.json)|test fixture|private file|"
                r"not found|404|failed to fetch)\b", window, re.I):
            continue
        url = re.search(r"https?://[^\s\"'<>]+/$", before, re.I)
        if FETCH.search(window) and (url or TEAM_DATA.search(window)):
            return True
        if PUBLICATION.search(after[:75]) and TEAM_DATA.search(after):
            return True
    return False


def compile_rules():
    return v4.compile_rules(V5_CONTEXT_RULES)


def classify_text(text, trie, max_depth, rules):
    return v4.classify_text(text, trie, max_depth, rules, team_lookup=public_team_lookup)


if __name__ == "__main__":
    v4.main(version=VERSION, context_rules=V5_CONTEXT_RULES, classifier=classify_text,
            description=__doc__, version_notes=[
                "",
                "## 3. Thay đổi so với v4",
                "",
                "- Nhận diện sửa lỗi bảo mật, bản vá và cấu hình triển khai thiếu an toàn.",
                "- Yêu cầu ngữ cảnh phòng thủ mạng hoặc quản trị hạ tầng cho hai KU tương ứng.",
                "- Xét tra cứu `teams.json` trước khi lọc URL, giữ OSINT trong Social Engineering.",
                "- G2 và G3 đã tham gia phát triển quy tắc. Đối chiếu là in-sample; "
                "nhãn AI của G3 chưa qua người rà chốt.",
            ])

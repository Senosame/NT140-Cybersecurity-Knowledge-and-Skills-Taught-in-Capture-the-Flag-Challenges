"""V6: distinguish code defects, object permissions, data authenticity and account access."""

import re

import classify_all_v4 as v4
import classify_all_v5 as v5


VERSION = "team_rules_v6_2026-12-21"
IMPLEMENTATION = "Implementation"
RESOURCE = "Access Control"
INTEGRITY = "Data Integrity and Authentication"
SYSTEM = "System Access"
TARGETS = (IMPLEMENTATION, RESOURCE, INTEGRITY, SYSTEM)

# Limit paired evidence to one sentence/line. Markdown emphasis, quotes and
# inline code delimiters are normalized only for the new rules.
OBJECT = (
    r"\b(?:files?|records?|documents?|notes?|posts?|messages?|photos?|images?|"
    r"profiles?|orders?|data|resources?|invoices?|reports?|objects?|entries|comments?)\b"
)
OPERATION = (
    r"\b(?:read(?:ing)?|view(?:ed|ing)?|download(?:ed|ing)?|edit(?:ed|ing)?|"
    r"delet(?:e|ed|ing)|modif(?:y|ied|ying)|access(?:ed|ing)?|shar(?:e|ed|ing)|"
    r"updat(?:e|ed|ing)|overwrit(?:e|ing)|retrieve[ds]?)\b"
)
OTHER_OWNER = (
    r"\b(?:(?:another|other|arbitrary|different|target|any|victim) "
    r"(?:users?|tenants?|accounts?|customers?|teams?)|someone else|the victim)(?:['’]s)?\b"
)
TOKEN = r"\b(?:jwts?|(?:session |auth(?:entication)? |signed |access )?tokens?|cookies?)\b"
AUTHENTICATOR = r"\b(?:hmac(?:-sha\d+)?|message authentication code|digital signature|signature|mac tag)\b"

NEW_RULES = [
    (IMPLEMENTATION, "v6_input_validation",
     r"\b(?:missing|insufficient|incorrect|improper|broken|incomplete|flawed) "
     r"(?:(?:user )?input (?:validation|saniti[sz]ation|filtering)|bounds? check|length check|null check)\b|"
     r"\b(?:fails? to|forgot to|does not|doesn't|never|without) (?:properly )?"
     r"(?:validat(?:es?|ing)|saniti[sz](?:es?|ing)|escap(?:es?|ing)|check(?:ing) (?:the )?length of) "
     r"(?:(?:the|user|supplied|provided|untrusted|request|user-supplied) ){0,3}"
     r"(?:input|parameters?|strings?|filename|path|payload|arguments?|data)\b|"
     r"\b(?:string literals?|input|parameters?|user data) (?:is|are|was|were) "
     r"(?:not (?:properly )?(?:escaped|validated|saniti[sz]ed)|incorrectly escaped)\b|"
     r"\b(?:không kiểm tra|thiếu kiểm tra|không lọc) (?:dữ liệu |độ dài )?đầu vào\b"),
    (IMPLEMENTATION, "v6_state_management",
     r"\b(?:forgot|failed) to (?:re)?initiali[sz]e\b[^.!?\n]{0,45}\b(?:field|variable|state|buffer)\b|"
     + v5.nearby(r"\b(?:session|state|cache|field|variable|login|counter|password|permissions?)\b",
                 r"\b(?:not reset|never reset|fails? to reset|not cleared|uninitiali[sz]ed|"
                 r"overwritten with (?:none|null)|stale state|state desync\w*)\b")
     + r"|\b(?:all|subsequent|future) (?:future |subsequent )?login attempts (?:will )?succeed\b|"
       r"\b(?:race condition|time.of.check.to.time.of.use|toctou)\b[^.!?\n]{0,90}"
       r"\b(?:request|update|load|check|concurrent|database|thread|state|session)\w*\b|"
       r"\b(?:deleted|removed|loaded) from (?:the )?database\b[^.!?\n]{0,65}"
       r"\b(?:still|previously|before)\b[^.!?\n]{0,50}\b(?:context|cache|memory)\b"),
    (IMPLEMENTATION, "v6_application_logic",
     v5.nearby(r"\b(?:logic (?:bug|flaw|error)|race condition|incorrectly checks?|"
               r"checks? the wrong|off.by.one (?:error|bug)|missing return|missing null check)\b",
               r"\b(?:function|handler|server|application|service|request|parser|login|password|"
               r"middleware|loop|condition|user|endpoint|code|database)\b")
     + r"|\bonly (?:the first )?(?:\d+|n) (?:bytes|characters) (?:are|were) compared\b|"
       r"\b(?:custom|input|xml|json) parser\b[^.!?\n]{0,40}\b(?:buggy|flawed|broken|unsafe)\b|"
       r"\b(?:cache poisoning|poison(?:ed|ing)? the (?:cache|cached response|service response))\b"
       r"[^.!?\n]{0,100}\b(?:session|user|endpoint|request|response)\b"),
    (RESOURCE, "v6_object_ownership",
     r"\b(?:missing|no|without|bypass(?:ed|ing)?|lacks?) (?:an? |the )?"
     r"(?:ownership|owner|permission|object.level access|authori[sz]ation) check\b|"
     r"\b(?:does not|doesn't|never|fails? to|without) (?:check(?:ing)?|verify(?:ing)?) "
     r"(?:if |whether |that )?[^.!?\n]{0,55}\b(?:owner|owns?|belongs? to)\b|"
     + rf"{OPERATION}[^.!?\n]{{0,40}}{OTHER_OWNER}[^.!?\n]{{0,25}}{OBJECT}"
       rf"|{OPERATION}[^.!?\n]{{0,40}}{OBJECT}[^.!?\n]{{0,42}}(?:of|from|for|to|belonging to) {OTHER_OWNER}"
       rf"|{OPERATION}[^!?\n]{{0,75}}(?:from|for|of) (?:arbitrary|other) tenants?\b"
       r"|\b(?:đọc|xem|sửa|xóa|tải) (?:được )?(?:tệp|dữ liệu|hồ sơ|tin nhắn) của (?:người(?: dùng)?|tài khoản) khác\b"),
    (RESOURCE, "v6_resource_policy",
     rf"\b(?:only (?:the )?(?:owner|admins?|administrators?|moderators?)|anyone|"
     rf"unauthori[sz]ed users?|users? without permission) (?:can |may |could |is allowed to )?"
     rf"{OPERATION}[^.!?\n]{{0,40}}{OBJECT}|"
     rf"\b(?:can|could|able to|allowed to) {OPERATION} any {OBJECT}[^.!?\n]{{0,80}}"
     r"\b(?:without (?:permission|authori[sz]ation)|only need|just need|knowing|given (?:the )?id)\b|"
     rf"\brestrict(?:ed|ing)? (?:the )?access to (?:the )?{OBJECT}[^.!?\n]{{0,50}}"
     r"\b(?:owner|belongs to|role|admins?)\b|"
     rf"\b(?:read|write|access) token\b[^.!?\n]{{0,60}}{OPERATION} any {OBJECT}|"
     rf"\b(?:role|permission|acl) checks?[^.!?\n]{{0,65}}{OBJECT}|"
     rf"\b(?:broken access control|access control bypass|bypass(?:ing)? (?:the )?authori[sz]ation)\b"
     rf"[^.!?\n]{{0,70}}{OBJECT}"),
    (INTEGRITY, "v6_token_verification",
     rf"\b(?:sign(?:s|ed|ing)?|verif(?:y|ies|ied|ying)|validat(?:e|es|ed|ing)|"
     rf"forg(?:e|es|ed|ing)|tamper(?:ed|ing)? with) (?:the |an? |our |this |that )?{TOKEN}|"
     rf"{TOKEN} (?:is |was |are |were )?(?:not |never )?(?:signed|verified|validated|forged|"
     r"verification|validation|signature)\b|"
     r"\b(?:kiểm tra|xác minh|giả mạo) (?:chữ ký|token|jwt|hmac)\b|"
     + v5.nearby(TOKEN, r"\b(?:signature verification|verify the signature|invalid signature|"
                         r"missing signature|unsigned token|predictable token|signature check)\b")),
    (INTEGRITY, "v6_data_authenticity",
     v5.nearby(AUTHENTICATOR,
               r"\b(?:verify|verifies|verified|verification|validate|validation|checking|"
               r"does not cover|not covered|not part of|not protected|not authenticated|"
               r"tamper(?:ed|ing)?|mismatch|recompute|recalculate)\b")
     + r"|\b(?:flawed|weak|custom|broken),? (?:hash.based authentication|authentication hash)\b|"
       r"\b(?:password hash|password digest|hashed password)\b[^.!?\n]{0,65}"
       r"\b(?:matches|compared|verified|checked|validated)\b|"
       r"\b(?:token|auth_token|session_token)\s*=\s*(?:hashlib\.)?(?:md5|sha(?:1|256|512))\("
       r"[^)\n]{0,40}\b(?:timestamp|time|username|user_id)\b"),
    (SYSTEM, "v6_account_impersonation",
     r"\b(?:log(?:ged|ging)? ?in|sign(?:ed|ing)? ?in|authenticat(?:e|ed|ing)) "
     r"(?:again )?as (?:an? |the )?(?:another |any |arbitrary |target |other |different )"
     r"(?:user|account|customer|admin)\b|"
     r"\b(?:password|credentials|session token)\b[^.!?\n]{0,65}\b(?:sign|log) in as that user\b|"
     r"\b(?:we (?:can |could )?impersonate|impersonated|assum(?:ed|ing) the identity of) "
     r"(?:(?:an?|the|any|another|arbitrary|target|other|different) ){0,3}"
     r"(?:users?|admins?|accounts?|victim)\b|"
     + v5.nearby(r"\b(?:issue|issued|generate|create|created|forge|forged) (?:an? |the )?(?:jwt|session token)\b",
                 r"\b(?:impersonate|impersonating|log in as|sign in as|authenticate as)\b")),
    (SYSTEM, "v6_privileged_entry",
     r"\b(?:gain(?:ed|ing)?|obtain(?:ed|ing)?|acquir(?:e|ed|ing)|grant(?:ed|ing)? ourselves) "
     r"(?:the )?(?:administrator|admin|root|elevated|superuser) (?:privileges?|rights?|access)\b|"
     r"\b(?:logged in|signed in|authenticated|log in|login) (?:as (?:the )?(?:admin(?:istrator)?|root)"
     r"|without (?:a |the |knowing the )?(?:password|credentials))\b|"
     r"\b(?:became|become) (?:an? |the )?(?:administrator|root|superuser)\b|"
     r"\b(?:gained access to|logged into|log into|move into|accessed|took over) "
     r"(?:the |an )?admin (?:panel|account)\b|"
     r"\b(?:set|change[ds]?|modify|modified|flip(?:ped)?) (?:the )?(?:is_admin|admin flag|role) "
     r"(?:to|=) (?:true|1|admin)\b|"
     r"\b(?:đăng nhập (?:với tư cách|dưới quyền) (?:admin|root|người dùng khác)|"
     r"leo thang đặc quyền|chiếm quyền quản trị)\b"),
]
V6_CONTEXT_RULES = v5.V5_CONTEXT_RULES + NEW_RULES

# These legacy matches describe an object, a field, or a signed artifact.
# They are not proof that a login or privilege boundary was crossed.
AMBIGUOUS_SYSTEM = re.compile(
    r"broken access control|access control bypass|bypass(?:ing)? (?:the )?authori[sz]ation|"
    r"forg(?:e|ed|ing) (?:an? )?jwt|is_admin|parameter admin|admin (?:panel|account)|"
    r"access (?:the )?private channel", re.I)


def refine(clean, hits, rules):
    # Keep a legacy signal if *any* occurrence supplies stronger evidence.
    if SYSTEM in hits:
        hits[SYSTEM].difference_update({"term:broken access control", "term:access control bypass",
                                        "term:user authentication", "term:single sign-on"})
    for ku, source, pattern in rules[:len(v5.V5_CONTEXT_RULES)]:
        signal = "rule:" + source
        if signal not in hits.get(ku, ()):
            continue
        if ku == SYSTEM:
            ambiguous = AMBIGUOUS_SYSTEM.fullmatch
        elif source == "v4_web_exploit" and "is_admin" in clean.lower():
            ambiguous = re.compile(r"is_admin", re.I).fullmatch
        else:
            continue
        matches = (" ".join(m.group().split()) for m in pattern.finditer(clean))
        if all(ambiguous(m) for m in matches):
            hits[ku].remove(signal)
    for ku in (SYSTEM, IMPLEMENTATION):
        if ku in hits and not hits[ku]:
            del hits[ku]
    prose = re.sub(r"[ \t]+", " ", clean.replace("`", "").replace("**", ""))
    for ku, source, pattern in rules[len(v5.V5_CONTEXT_RULES):]:
        if pattern.search(prose):
            hits[ku].add("rule:" + source)


def compile_rules():
    return v4.compile_rules(V6_CONTEXT_RULES)


def classify_text(text, trie, max_depth, rules):
    baseline = rules[:len(v5.V5_CONTEXT_RULES)]
    return v4.classify_text(text, trie, max_depth, baseline, team_lookup=v5.public_team_lookup,
                            refine=lambda clean, hits: refine(clean, hits, rules))


if __name__ == "__main__":
    v4.main(version=VERSION, context_rules=V6_CONTEXT_RULES, classifier=classify_text,
            description=__doc__, version_notes=[
                "",
                "## 3. Thay đổi so với v5",
                "",
                "- Implementation: xử lý đầu vào, logic ứng dụng và trạng thái.",
                "- Access Control: quyền trên tài nguyên, vai trò và chủ sở hữu.",
                "- Data Integrity and Authentication: kiểm tra token, chữ ký và toàn vẹn dữ liệu.",
                "- System Access: phân biệt quyền trên đối tượng với đăng nhập, giả danh và nâng quyền.",
                "- G2 và G3 đã tham gia phát triển luật. Đối chiếu là in-sample; "
                "nhãn AI của G3 chưa qua người rà chốt.",
            ])

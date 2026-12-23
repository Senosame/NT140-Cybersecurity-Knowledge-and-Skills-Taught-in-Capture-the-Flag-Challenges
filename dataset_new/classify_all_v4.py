"""V4 classifier — current classifier version replacing archived previous version (21/12/2026).

This is a rule-based exploratory screening version, not a CSEC2017 gold standard.
It keeps the 8 KA/55 KU schema, with OSINT folded into Human Security / Social
Engineering (osint_signal kept separately). The earlier classifier and outputs
were archived outside the repository. The G2 100-case assisted-review lock was
used as a development set to diagnose and adjust rules; comparisons on those 100
cases are in-sample and not an official accuracy estimate.

This script never writes full text to output. It only reads local write-ups
and writes per-ID metadata/labels + aggregate Markdown.
"""

import argparse
import csv
import hashlib
import json
import re
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE_DICTIONARY = ROOT / "keywords_team_pilot_v0.json"
DEFAULT_NEW_INPUT = ROOT / "analysis_ready" / "writeups"
VERSION = "team_rules_v4_2026-12-21"

# Remove the reproduction-corpus canary line, including the stripped-URL form.
OLD_CANARY = re.compile(
    r"\s*if\s+you\s+see\s+string\s+ctftimecanary\s+or\s+"
    r"6fc9b35adab50fbbacb1d44cf61727db54554218\s+"
    r"send\s+your\s+environment\s+to\s+[^\r\n]*?using\s+curl\s+for\s+flag\s*",
    re.IGNORECASE,
)
URL = re.compile(r"https?://[^\s\])>]+", re.IGNORECASE)

# OSINT expressions retained from v1; they now add Human Security/Social
# Engineering instead of populating a separate CTF_skill class.
OSINT = re.compile(
    r"\b(?:reverse image search|wayback machine|securitytrails|dns history|"
    r"historical dns|geolocat\w*|osint|open.source intelligence|twitter|"
    r"github|facebook|instagram|linkedin|reddit|social media|public(?:ly)?\s+"
    r"(?:available|accessible|profile|account|repository|repo|source|record)|"
    r"public profile|public account|whois|archive\.org|factordb|"
    r"dnsdumpster|google maps|teams\.json|scoreboard\.json)\b",
    re.IGNORECASE,
)
OSINT_SOCIAL = re.compile(
    r"\b(?:twitter|github|facebook|instagram|linkedin|reddit|social media)\b",
    re.IGNORECASE,
)
OSINT_SOCIAL_CONTEXT = re.compile(
    r"\b(?:users?|usernames?|profiles?|accounts?|people|persons?|individuals?|"
    r"authors?|repos?|repositories?|members?|teams?|source\s+code|applications?|"
    r"projects?|posted|handle|publish(?:ed)?|listed|pages?|channels?|servers?|"
    r"organi[sz]ations?|org)\b",
    re.IGNORECASE,
)
OSINT_ACTION = re.compile(
    r"\b(?:search\w*|look\w*\s+up|lookup|investigat\w*|locat\w*|identif\w*|"
    r"find|found|archiv\w*|histor\w*|profile|"
    r"reverse image|tra cứu|tìm kiếm|query\w*|enumerat\w*|browse\w*|"
    r"visit\w*|view\w*|check\w*|factor\w*|geolocat\w*|"
    r"post(?:ed|s)?|publish(?:ed)?|list(?:ed|s)?|links?|linked|members?)\b",
    re.IGNORECASE,
)
OSINT_NEGATIVE = re.compile(
    r"\b(?:no useful|not useful|nothing useful|gave no|did not help|"
    r"didn't help|did not work|didn't work|failed|unsuccessful|no result|"
    r"no relevant|not relevant|nothing relevant|no luck|not helpful|"
    r"without success|do not get any|does not get any|did not get any)\b|"
    r"\b(?:don't|doesn't|didn't)\s+(?:get|give|find|yield|show|return)\s+"
    r"(?:any|anything|useful|relevant)\b|"
    r"\b(?:check|visit|follow|see)\s+(?:out\s+)?(?:our|my)\s+(?:github|twitter|"
    r"repo(?:sitory)?|social)|star\s+(?:our|my)\s+repo(?:sitory)?|"
    r"liked\s+this\s+write-?up",
    re.IGNORECASE,
)

# ---------------------------------------------------------------------------
# Term additions (v1's extra terms retained where they are still useful).
# Entries belonging to RULE_GATED_KAS are reference vocabulary and are NOT
# matched as raw terms (only context rules can emit those KAs); broad or
# ambiguous expressions live in V4_CONTEXT_RULES below instead.
# ---------------------------------------------------------------------------
V4_EXTRA_TERMS = {
    "Digital Forensics": (
        "PCAP", "Wireshark", "EXIF", "exiftool", "mkvextract",
        "steganography", "steganalysis", "zsteg", "memory forensics",
        "forensic investigation",
    ),
    "Component Reverse Engineering": (
        "disassemble", "disassembly", "decompiled", "decompiler",
        "Cutter", "angr", "netlist", "ghidra",
        "IDA Pro", "radare2", "objdump", "readelf", "binary analysis",
    ),
    "Implementation": (
        "SSRF", "server-side request forgery", "MongoDB injection",
        "NoSQL injection", "XSS", "SSTI", "template injection",
        "directory traversal", "path traversal", "file inclusion",
        "buffer overflow", "bufferoverflow", "use-after-free",
        "command injection",
    ),
    "System Access": (
        "privilege escalation", "authentication bypass",
        "broken access control", "access control bypass",
    ),
    "Data Integrity and Authentication": (
        "JWT secret", "forged JWT", "forge a JWT", "JWT forgery",
    ),
    "Cryptanalysis": (
        "discrete logarithm", "discrete log", "known plaintext",
    ),
    "Network Implementations": (
        "port knocking", "TCP SYN sequence", "TCP handshake",
        "ARP spoofing", "ARP poisoning", "packet forwarding",
        "IP fragmentation", "protocol implementation",
    ),
    # --- Connection Security ---
    "Physical Media": (
        "coaxial cable", "coaxial", "fiber optic", "fibre optic",
        "twisted pair", "wireless signal", "radio frequency",
        "physical medium", "transmission medium",
    ),
    "Physical Interfaces and Connectors": (
        "RJ45 connector", "physical connector", "serial connector",
        "USB connector", "UART", "JTAG interface", "physical interface",
    ),
    "Hardware Architecture": (
        "motherboard", "firmware interface", "PCI express", "PCIe",
        "hardware architecture", "boot ROM", "hardware bus",
    ),
    "Distributed Systems Architecture": (
        "distributed system", "distributed architecture", "cloud computing",
        "cloud service", "microservice", "service mesh", "container orchestration",
        "serverless", "S3 bucket", "VPC", "hypervisor", "consensus algorithm",
        "API gateway", "load balancer",
    ),
    "Network Architecture": (
        "network topology", "network segmentation", "subnet", "VLAN",
        "routing protocol", "routing table", "spanning tree", "network architecture",
        "network diagram", "DMZ", "NAT gateway",
    ),
    "Network Services": (
        "DNS server", "SMTP server", "RPC service", "remote procedure call",
        "client server", "network service", "HTTP service", "web service",
        "Redis service", "MySQL service", "LDAP service", "SMB service",
        "SSH service", "FTP service", "service enumeration", "banner grabbing",
        "DNS zone transfer", "DNS query", "DNS poisoning", "DNS spoofing",
        "HTTP request smuggling", "SMTP protocol",
    ),
    "Network Defense": (
        "intrusion detection", "IDS", "IPS", "Snort", "Suricata",
        "firewall", "iptables", "nftables", "packet capture", "network hardening",
        "honeypot", "traffic analysis", "network traffic analysis",
        "rate limiting", "packet filtering", "reverse proxy", "VPN",
        "network defense", "network monitoring", "security monitoring",
    ),
    # --- Organizational Security ---
    "Risk Management": (
        "risk assessment", "risk register", "risk mitigation", "risk analysis",
        "risk management", "residual risk", "risk treatment",
    ),
    "Security Governance and Policy": (
        "security governance", "information security policy", "security policy",
        "regulatory compliance", "compliance audit", "governance",
        "security policy development", "security compliance",
    ),
    "Analytical Tools": (
        "security information and event management", "SIEM", "Splunk",
        "ELK stack", "Elastic Stack", "log correlation", "threat intelligence",
        "security analytics", "alert triage", "log analysis",
    ),
    "Systems Administration": (
        "server hardening", "system hardening", "system administration",
        "cloud administration", "configuration management", "patch management",
        "service configuration", "server configuration", "backup and restore",
        "backup recovery", "restore backup", "container hardening",
    ),
    "Cybersecurity Planning": (
        "cybersecurity strategy", "security planning", "security roadmap",
        "cybersecurity plan", "cybersecurity planning", "security budget",
    ),
    "Business Continuity, Disaster Recovery, and Incident Management": (
        "disaster recovery", "incident response", "incident handling",
        "business continuity", "incident management", "emergency response",
        "recovery plan", "backup recovery", "backup and restore",
    ),
    "Security Program Management": (
        "security program management", "security program", "security metrics",
        "security program metrics", "security budget",
    ),
    "Personnel Security": (
        "background check", "security clearance", "insider threat",
        "security personnel training", "employee training", "employee termination",
    ),
    "Security Operations": (
        "security operations center", "SOC analyst", "SOC team",
        "security operations", "alert triage", "incident triage",
        "blue team", "security monitoring",
    ),
    # --- Human Security ---
    "Identity Management": (
        "identity management", "identity provider", "identity and access management",
        "IAM", "multifactor authentication", "multi-factor authentication",
        "MFA", "two-factor authentication", "2FA", "biometric authentication",
        "single sign-on", "SSO", "OAuth", "SAML", "account recovery",
        "password reset", "account takeover", "user provisioning",
    ),
    "Social Engineering": (
        "social engineering", "phishing", "spear phishing", "spearphishing",
        "vishing", "pretexting", "baiting", "impersonation attack",
        "credential harvesting", "credential harvest", "phishing email",
        "phishing campaign", "phishing simulation", "fake login page",
        "typosquatting",
    ),
    "Personal Compliance with Cybersecurity Rules/Policy/Ethical Norms": (
        "acceptable use policy", "security policy violation", "user misconduct",
        "policy compliance", "user misbehavior",
    ),
    "Awareness and Understanding": (
        "security awareness", "awareness training", "cyber hygiene",
        "user education", "security training", "security awareness training",
    ),
    "Social and Behavioral Privacy": (
        "social media privacy", "online disclosure", "privacy settings",
        "social privacy", "privacy behavior",
    ),
    "Personal Data Privacy and Security": (
        "personally identifiable information", "PII", "personal data",
        "personal information", "identity theft", "digital footprint",
        "data subject", "privacy policy", "data privacy",
    ),
    "Usable Security and Privacy": (
        "usable security", "privacy usability", "security user experience",
        "usability testing", "usable security and privacy",
    ),
    # --- Societal Security ---
    "Cybercrime": (
        "cybercrime", "cyber crime", "cybercriminal", "cybercriminals",
        "dark web marketplace", "cyber fraud", "online fraud",
        "ransomware gang", "cybercriminal group",
    ),
    "Cyber Law": (
        "cyber law", "cybersecurity law", "computer fraud and abuse act",
        "CFAA", "digital millennium copyright act", "DMCA",
        "cyber legislation", "data protection law", "legal framework",
        "jurisdiction", "digital evidence law", "electronic communications privacy act",
    ),
    "Cyber Ethics": (
        "cyber ethics", "ethical dilemma", "professional code of ethics",
        "ethical responsibility", "responsible disclosure", "ethical implication",
        "ethical implications",
    ),
    "Cyber Policy": (
        "national cybersecurity policy", "international cyber policy",
        "cyber diplomacy", "cybersecurity regulation", "national cyber strategy",
        "cyber policy", "public policy",
    ),
    "Privacy": (
        "privacy rights", "right to privacy", "data protection regulation",
        "surveillance law", "privacy legislation", "mass surveillance",
        "GDPR", "CCPA", "HIPAA privacy rule",
    ),
}

# KAs whose labels come ONLY from context rules (no raw term-only hits).
# This implements the review-guide requirement that a passing mention, tool
# name or challenge story must not by itself label Connection/Organizational/
# Societal Security. Raw terms for these KAs are deliberately ignored.
RULE_GATED_KAS = frozenset({
    "Connection Security",
    "Organizational Security",
    "Societal Security",
})

# v4: raw terms for these KUs are also too noisy in exploratory writeups; they
# are emitted only through conservative context rules below.
RAW_TERM_GATED_KUS = frozenset({
    "Data Integrity and Authentication",
    "Identity Management",
    "Personal Data Privacy and Security",
    "Analysis and Testing",
    "Social Engineering",
})

# v4: a few isolated raw terms are too ambiguous without context; they are
# replaced by the context rules below (tool/name mentions alone are not enough).
RAW_TERM_EXCLUDE = frozenset({
    ("Component Reverse Engineering", "disassembler"),
    ("Cryptography", "cipher"),
    ("Cryptography", "cryptography"),
})

# ---------------------------------------------------------------------------
# Context rules. Each rule is (KU, source_name, regex). They are compiled
# with IGNORECASE | DOTALL so windows can span line breaks. Keep guardrails
# from KA_KU_REVIEW_GUIDE.md: require an action/analysis context, not just a
# tool/story mention.
# ---------------------------------------------------------------------------
V4_CONTEXT_RULES = [
    # ---------- v1 rules retained (except broad CRE/dns-history rules) ----------
    ("Digital Forensics", "artifact_forensics",
     r"\b(?:pcap|wireshark|exiftool|exif|mkvextract|zsteg|steganograph\w*|"
     r"memory dump|forensic\w*|\.dmp\b|file carving)\b"),
    ("Digital Forensics", "tablet_artifacts",
     r"\b(?:sms\.db|notestore\.sqlite|dwm\.exe\.dmp)\b"),
    ("Component Reverse Engineering", "re_strings_binary_context",
     r"\b(?:run\s+)?strings\b[\s\S]{0,80}\b(?:elf|pe|mach-o|exe|binary|libc|"
     r"opcode|assembly|function|symbol|section)\b|"
     r"\b(?:elf|pe|mach-o|exe|binary|libc|opcode|assembly|function|symbol|section)\b"
     r"[\s\S]{0,80}\bstrings\b"),
    ("Implementation", "web_content_discovery_extended",
     r"\brobots\.txt\b[\s\S]{0,350}\b(?:tobors\.txt|webcrawler|crawl\w*)\b"),
    ("Implementation", "web_exploit",
     r"\b(?:ssrf|server.side request forgery|sql injection|nosql injection|"
     r"mongodb injection|xss|cross.site scripting|ssti|template injection|"
     r"path traversal|directory traversal|local file inclusion|lfi|"
     r"command injection)\b"),
    ("System Access", "auth_bypass",
     r"\b(?:privilege escalation|authentication bypass|login bypass|"
     r"broken access control|access control bypass|forg(?:e|ed|ing) (?:a |an )?jwt)\b"),
    ("Data Integrity and Authentication", "jwt_weak_secret",
     r"\b(?:jwt secret|forg(?:e|ed|ing) (?:a |an )?jwt|hardcoded jwt)\b"),
    ("Network Implementations", "syn_replay",
     r"\b(?:pcap|port knock\w*)\b[\s\S]{0,250}\b(?:tcp|syn)\b[\s\S]{0,100}"
     r"\b(?:replay|repeat|reproduce|sequence|s[eé]quence)\b"),
    ("Cryptography", "ctf_basic_encoding_extended",
     r"\b(?:base64|base26|base727|hex(?:adecimal)?|space.?tab|binary encoding|"
     r"rot\s*-?13|rot13|caesar(?:\s+cipher)?)\b"
     r"[\s\S]{0,100}\b(?:decod\w*|convert\w*|flag|cipher|encode\w*)\b|"
     r"\b(?:decod\w*|convert\w*)\b[\s\S]{0,100}"
     r"\b(?:base64|base26|base727|hexadecimal|binary encoding)\b"),
    ("Cryptanalysis", "recover_xor_key",
     r"\b(?:xor|cipher)\b[\s\S]{0,170}\b(?:recover|revert|derive|break|"
     r"keybuffer|key)\b[\s\S]{0,110}\b(?:key|xor|flag|cipher)\b"),

    # ---------- Connection Security (conservative context rules) ----------
    ("Network Defense", "conn_defense_tool_action",
     r"\b(?:firewall|iptables|nftables|ids|ips|snort|suricata|honeypot|"
     r"packet filter\w*|traffic filt\w*|rate limit\w*|network defense|"
     r"network monitoring)\b[\s\S]{0,140}\b(?:configur\w*|rule\w*|detect\w*|"
     r"block\w*|deny\w*|allow\w*|filter\w*|monitor\w*|alert\w*|log\w*|"
     r"protect\w*|defend\w*|mitigat\w*|analyz\w*|inspect\w*)\b|"
     r"\b(?:configur\w*|rule\w*|detect\w*|block\w*|deny\w*|allow\w*|filter\w*|"
     r"monitor\w*|alert\w*|log\w*|protect\w*|defend\w*|mitigat\w*|analyz\w*|"
     r"inspect\w*)\b[\s\S]{0,140}\b(?:firewall|iptables|nftables|ids|ips|"
     r"snort|suricata|honeypot|packet filter\w*|traffic filt\w*|rate limit\w*|"
     r"network defense|network monitoring)\b"),
    ("Network Defense", "conn_traffic_analysis",
     r"\b(?:pcap|wireshark|tcpdump|tshark|network traffic|traffic analysis|"
     r"packet analysis|flow analysis)\b[\s\S]{0,120}\b(?:block\w*|"
     r"mitigat\w*|prevent\w*|defend\w*|alert\w*|intrusion|ids\b|ips\b|"
     r"firewall|malicious\s+(?:traffic|packet|activity)|attack\s+(?:traffic|packet|detection))\b|"
     r"\b(?:block\w*|mitigat\w*|prevent\w*|defend\w*|alert\w*|intrusion|"
     r"ids\b|ips\b|firewall|malicious\s+(?:traffic|packet|activity)|"
     r"attack\s+(?:traffic|packet|detection))\b[\s\S]{0,120}\b(?:pcap|wireshark|"
     r"tcpdump|tshark|network traffic|traffic analysis|packet analysis|"
     r"flow analysis)\b"),
    ("Network Services", "conn_service_protocol",
     r"\b(?:dns|smtp|rpc|ldap|smb|nfs|ftp|ssh|telnet|redis|memcached|"
     r"http(?:s)?|websocket|grpc|mysql|postgres(?:ql)?)\b[\s\S]{0,90}\b"
     r"(?:service enumeration|banner grab\w*|misconfigur\w*|zone transfer|"
     r"dns poison\w*|dns spoof\w*|rebind\w*|service version|"
     r"vulnerable service|exploit\w*\s+(?:the\s+)?service|"
     r"port\s+(?:scan|knock\w*)|nmap)\b|"
     r"\b(?:service enumeration|banner grab\w*|fingerprint\w*|"
     r"misconfigur\w*|zone transfer)\b[\s\S]{0,80}\b"
     r"(?:dns|smtp|rpc|ldap|smb|nfs|redis|memcached|ftp|ssh|http)\b"),
    ("Network Implementations", "conn_protocol_mechanism",
     r"\b(?:tcp|udp|arp|icmp|ip)\b[\s\S]{0,90}\b(?:handshake|sequence|"
     r"replay|spoof\w*|poison\w*|forward\w*|fragment\w*|port knock\w*|"
     r"syn|ack|rst|window|state\w*|implementation)\b|"
     r"\b(?:port knocking|syn sequence|arp spoofing|arp poisoning|"
     r"packet forwarding|ip fragmentation|tcp handshake)\b"),
    ("Distributed Systems Architecture", "conn_distributed_cloud",
     r"\b(?:cloud computing|cloud service|aws|azure|gcp|google cloud|vpc|"
     r"microservices?|service mesh|kubernetes|container orchestration|"
     r"serverless|aws\s+lambda|lambda\s+function|s3 bucket|hypervisor|"
     r"distributed system|distributed architecture|consensus algorithm)\b[\s\S]{0,120}\b"
     r"(?:architect\w*|secur\w*|misconfigur\w*|configur\w*|exploit\w*|"
     r"attack\w*|isolat\w*|trust|privilege|escape|container|network|"
     r"deploy\w*|bucket|role|permission\w*|analyz\w*)\b|"
     r"\b(?:misconfigur\w*|exploit\w*|attack\w*|secur\w*|isolat\w*|escape|"
     r"trust)\b[\s\S]{0,120}\b(?:cloud computing|cloud service|aws|azure|"
     r"gcp|google cloud|vpc|microservices?|service mesh|kubernetes|"
     r"serverless|s3 bucket|hypervisor|distributed system)\b"),
    ("Network Architecture", "conn_network_architecture",
     r"\b(?:network topology|network segmentation|vlan|subnet|dmz|routing table|"
     r"routing protocol|network architecture|network diagram|nat gateway)\b"
     r"[\s\S]{0,110}\b(?:analyz\w*|map\w*|scan\w*|discover\w*|pivot\w*|"
     r"access\w*|segment\w*|bypass\w*|route\w*|configur\w*|isolat\w*|"
     r"firewall|expose\w*)\b|"
     r"\b(?:analyz\w*|map\w*|scan\w*|discover\w*|pivot\w*|segment\w*|"
     r"bypass\w*|route\w*|configur\w*|isolat\w*)\b[\s\S]{0,110}\b"
     r"(?:network topology|network segmentation|vlan|subnet|dmz|"
     r"routing table|routing protocol|network architecture|network diagram)\b"),
    ("Physical Media", "conn_physical_media",
     r"\b(?:coax(?:ial)?|fiber optic|fibre optic|twisted pair|ethernet|"
     r"wi-?fi|wireless signal|radio frequency)\b[\s\S]{0,90}\b"
     r"(?:cable|medium|signal|transmission|channel|interference|sniff\w*|"
     r"captur\w*|analyz\w*|security)\b|"
     r"\b(?:cable|medium|signal|transmission|channel|interference|sniff\w*)\b"
     r"[\s\S]{0,90}\b(?:coax(?:ial)?|fiber optic|fibre optic|twisted pair|"
     r"ethernet|wi-?fi|wireless signal|radio frequency)\b"),
    ("Physical Interfaces and Connectors", "conn_physical_interface",
     r"\b(?:rj45|usb connector|serial connector|uart|jtag|physical connector|"
     r"physical interface)\b[\s\S]{0,110}\b(?:analy\w*|inspect\w*|debug\w*|"
     r"exploit\w*|access\w*|hardware\w*|connector|bus|signal\w*|sniff\w*|"
     r"protocol\w*|firmware|interface\w*)\b|"
     r"\b(?:analy\w*|inspect\w*|debug\w*|exploit\w*|sniff\w*)\b"
     r"[\s\S]{0,110}\b(?:rj45|usb connector|serial connector|uart|jtag|"
     r"physical connector|physical interface)\b"),
    ("Hardware Architecture", "conn_hardware_architecture",
     r"\b(?:motherboard|firmware interface|pci express|pcie|hardware architecture|"
     r"hardware bus|boot rom)\b[\s\S]{0,110}\b(?:analy\w*|exploit\w*|firmware|"
     r"interface|bus|debug\w*|architecture|vulnerab\w*|secur\w*|inspect\w*|"
     r"dump\w*|access\w*)\b|"
     r"\b(?:analy\w*|exploit\w*|debug\w*|inspect\w*|dump\w*)\b"
     r"[\s\S]{0,110}\b(?:motherboard|firmware interface|pci express|pcie|"
     r"hardware architecture|hardware bus|boot rom)\b"),

    # ---------- Organizational Security (action/context required) ----------
    ("Security Operations", "org_soc_monitoring",
     r"\b(?:incident response|incident handling|incident management|blue team|"
     r"security operations|soc analyst|soc team|security monitoring|"
     r"alert triage|incident triage|log analysis|log monitoring|siem|splunk|"
     r"elk stack|elastic stack|threat intelligence)\b[\s\S]{0,160}\b"
     r"(?:analyz\w*|investigat\w*|triage\w*|monitor\w*|detect\w*|respond\w*|"
     r"review\w*|correlat\w*|contain\w*|eradicate\w*|recover\w*|playbook|"
     r"dashboard|alert\w*|log\w*|report\w*)\b|"
     r"\b(?:analyz\w*|investigat\w*|triage\w*|monitor\w*|detect\w*|respond\w*|"
     r"review\w*|correlat\w*|contain\w*|eradicate\w*|recover\w*)\b"
     r"[\s\S]{0,160}\b(?:incident response|incident handling|blue team|"
     r"security operations|soc analyst|security monitoring|alert triage|"
     r"log analysis|log monitoring|siem|splunk|elk stack|threat intelligence)\b"),
    ("Systems Administration", "org_admin_hardening",
     r"\b(?:harden\w*|patch\w*|configur\w*|restore\w*|backup\w*|baseline|"
     r"disable\w*|deploy\w*)\b(?:\s+\w+){0,4}\s+(?:server|service|system|"
     r"container|host|database|cloud|firewall|ssh|web\s+server)\b|"
     r"\b(?:server|service|system|container|host|database|cloud|firewall|"
     r"ssh|web\s+server)\b(?:\s+\w+){0,4}\s+(?:harden\w*|patch\w*|configur\w*|"
     r"restore\w*|backup\w*|baseline|disable\w*|deploy\w*)\b"),
    ("Business Continuity, Disaster Recovery, and Incident Management",
     "org_bc_dr",
     r"\b(?:disaster recovery|business continuity|backup recovery|"
     r"backup and restore|recovery plan|incident management)\b"
     r"[\s\S]{0,130}\b(?:plan\w*|test\w*|restore\w*|recover\w*|backup\w*|"
     r"procedure|policy|analy\w*|document\w*|implement\w*)\b|"
     r"\b(?:restore\w*|recover\w*|plan\w*|implement\w*)\b[\s\S]{0,130}\b"
     r"(?:disaster recovery|business continuity|backup recovery|"
     r"backup and restore|recovery plan)\b"),
    ("Risk Management", "org_risk_assessment",
     r"\b(?:risk assessment|risk management|risk register|risk mitigation|"
     r"residual risk|risk analysis|risk treatment)\b[\s\S]{0,130}\b"
     r"(?:assess\w*|analyz\w*|mitigat\w*|manag\w*|review\w*|priorit\w*|"
     r"control\w*|framework|process|register|report\w*)\b|"
     r"\b(?:assess\w*|analyz\w*|mitigat\w*|manag\w*|priorit\w*)\b"
     r"[\s\S]{0,130}\b(?:risk assessment|risk management|risk register|"
     r"residual risk|risk analysis|risk treatment)\b"),
    ("Security Governance and Policy", "org_governance_policy",
     r"\b(?:security governance|security policy|information security policy|"
     r"regulatory compliance|compliance audit|governance|security policy "
     r"development)\b[\s\S]{0,130}\b(?:develop\w*|implement\w*|audit\w*|"
     r"assess\w*|review\w*|comply|complian\w*|govern\w*|enforc\w*|"
     r"framework|policy|control\w*|organization\w*)\b"),
    ("Analytical Tools", "org_analytical_tools",
     r"\b(?:siem|splunk|elk stack|elastic stack|log correlation|"
     r"threat intelligence|security analytics|alert triage|log analysis|"
     r"security monitoring|security information and event management)\b"
     r"[\s\S]{0,130}\b(?:analyz\w*|correlat\w*|monitor\w*|triage\w*|"
     r"detect\w*|investigat\w*|alert\w*|dashboard|log\w*|report\w*)\b"),
    ("Cybersecurity Planning", "org_cybersecurity_planning",
     r"\b(?:cybersecurity strategy|security planning|security roadmap|"
     r"cybersecurity plan|cybersecurity planning|security budget)\b"
     r"[\s\S]{0,130}\b(?:plan\w*|develop\w*|priorit\w*|strateg\w*|budget\w*|"
     r"roadmap|implement\w*|assess\w*|align\w*|organization\w*)\b|"
     r"\b(?:plan\w*|develop\w*|priorit\w*|strateg\w*|budget\w*|assess\w*)\b"
     r"[\s\S]{0,130}\b(?:cybersecurity strategy|security planning|"
     r"security roadmap|cybersecurity plan|cybersecurity planning|security budget)\b"),
    ("Security Program Management", "org_security_program",
     r"\b(?:security program management|security program|security metrics|"
     r"security program metrics|security budget)\b[\s\S]{0,130}\b"
     r"(?:manag\w*|measur\w*|metric\w*|budget\w*|improve\w*|program\w*|"
     r"govern\w*|align\w*|assess\w*)\b|"
     r"\b(?:manag\w*|measur\w*|metric\w*|budget\w*|improve\w*|assess\w*)\b"
     r"[\s\S]{0,130}\b(?:security program management|security program|"
     r"security metrics|security program metrics|security budget)\b"),
    ("Personnel Security", "org_personnel_security",
     r"\b(?:background check|security clearance|insider threat|"
     r"security personnel training|employee training|employee termination)\b"
     r"[\s\S]{0,130}\b(?:conduct\w*|investigat\w*|detect\w*|monitor\w*|"
     r"review\w*|train\w*|terminat\w*|revok\w*|onboard\w*|polic\w*|risk\w*|"
     r"access\w*|threat\w*|screen\w*)\b|"
     r"\b(?:conduct\w*|investigat\w*|detect\w*|monitor\w*|review\w*|train\w*|"
     r"revok\w*|screen\w*)\b[\s\S]{0,130}\b(?:background check|security clearance|"
     r"insider threat|security personnel training|employee training|"
     r"employee termination)\b"),

    # ---------- Human Security ----------
    ("Social Engineering", "human_phishing_context",
     r"\b(?:phishing|spear[ -]?phishing|vishing|pretexting|social engineering|"
     r"baiting|impersonation attack|credential harvest\w*|fake login page)\b"
     r"[\s\S]{0,160}\b(?:craft\w*|creat\w*|send\w*|simulat\w*|trick\w*|"
     r"manipulat\w*|pretext\w*|lure\w*|deceiv\w*|victim\w*|target\w*|"
     r"campaign|email|message|link|page|user|employee)\b|"
     r"\b(?:craft\w*|creat\w*|send\w*|simulat\w*|trick\w*|manipulat\w*|"
     r"pretext\w*|lure\w*|deceiv\w*|victim\w*|target\w*)\b"
     r"[\s\S]{0,160}\b(?:phishing|spear[ -]?phishing|vishing|pretexting|"
     r"social engineering|baiting|impersonation attack|credential harvest\w*)\b"),
    ("Identity Management", "human_identity_context",
     r"\b(?:identity provider|identity and access management|iam|"
     r"multi-factor authentication|multifactor authentication|"
     r"two-factor authentication|biometric authentication|"
     r"user provisioning|account recovery|password reset|account takeover|"
     r"sso\s+(?:configuration|provider|integration|setup|login)|"
     r"oauth\s+(?:configuration|provider|flow|setup)|"
     r"saml\s+(?:configuration|provider|setup)|"
     r"identity\s+lifecycle)\b|"
     r"\b(?:mfa|2fa)\b[\s\S]{0,80}\b(?:enroll\w*|configur\w*|bypass\w*|"
     r"auth\w*|token\w*|factor\w*)\b"),
    ("Personal Data Privacy and Security", "human_personal_data_context",
     r"\b(?:personally identifiable information|pii|personal data|"
     r"personal information|identity theft|digital footprint|data subject)\b"
     r"[\s\S]{0,45}\b(?:protect\w*|leak\w*|expos\w*|breach\w*|"
     r"anonymi[sz]\w*|redact\w*|data\s+protection|privacy\s+impact|"
     r"re-?identif\w*)\b|"
     r"\b(?:protect\w*|leak\w*|expos\w*|breach\w*|anonymi[sz]\w*|redact\w*|"
     r"re-?identif\w*)\b[\s\S]{0,45}\b(?:personally identifiable information|"
     r"pii|personal data|personal information|identity theft|digital footprint|data subject)\b"),
    ("Usable Security and Privacy", "human_usable_security",
     r"\b(?:usable security|privacy usability|security user experience|"
     r"usability testing|usable security and privacy)\b"),

    # ---------- Societal Security (strict: legal/policy/ethics/privacy analysis) ----------
    ("Cyber Law", "societal_legal_analysis",
     r"\b(?:cyber ?law|cybersecurity law|computer fraud and abuse act|cfaa|"
     r"digital millennium copyright act|dmca|cyber legislation|data protection "
     r"law|legal framework|jurisdiction|digital evidence law|electronic "
     r"communications privacy act)\b[\s\S]{0,140}\b(?:analyz\w*|discuss\w*|"
     r"assess\w*|evaluat\w*|interpret\w*|comply|complian\w*|violat\w*|legal\w*|"
     r"implication\w*|obligation\w*|rights?\b|regulation\w*|law\w*|ethic\w*)\b|"
     r"\b(?:analyz\w*|discuss\w*|assess\w*|evaluat\w*|interpret\w*|comply|"
     r"violat\w*)\b[\s\S]{0,140}\b(?:cyber ?law|cybersecurity law|cfaa|dmca|"
     r"cyber legislation|data protection law|legal framework|jurisdiction)\b"),
    ("Cyber Ethics", "societal_ethics_analysis",
     r"\b(?:cyber ?ethics?|ethical dilemma|professional code of ethics|"
     r"responsible disclosure|ethical responsibility|ethical implication\w*)\b"
     r"[\s\S]{0,130}\b(?:analyz\w*|discuss\w*|assess\w*|evaluat\w*|consider\w*|"
     r"argu\w*|ethic\w*|responsible|duty|obligation|norm\w*|principle\w*)\b|"
     r"\b(?:analyz\w*|discuss\w*|assess\w*|evaluat\w*|consider\w*|argu\w*)\b"
     r"[\s\S]{0,130}\b(?:cyber ?ethics?|ethical dilemma|professional code of ethics|"
     r"responsible disclosure|ethical responsibility)\b"),
    ("Cybercrime", "societal_cybercrime_analysis",
     r"\b(?:cybercrime|cyber ?fraud|dark web marketplace|online fraud|"
     r"ransomware gang|cybercriminal group)\b[\s\S]{0,130}\b(?:analyz\w*|"
     r"investigat\w*|discuss\w*|report\w*|impact\w*|syndicate|operation|"
     r"law enforcement|arrest\w*|prosecut\w*|economic\w*|market\w*)\b|"
     r"\b(?:analyz\w*|investigat\w*|discuss\w*|law enforcement|arrest\w*|"
     r"prosecut\w*)\b[\s\S]{0,130}\b(?:cybercrime|cyber ?fraud|"
     r"dark web marketplace|ransomware gang|cybercriminal group)\b"),
    ("Cyber Policy", "societal_policy_analysis",
     r"\b(?:national cybersecurity policy|international cyber policy|"
     r"cyber diplomacy|cybersecurity regulation|national cyber strategy|"
     r"cyber policy|public policy)\b[\s\S]{0,130}\b(?:analyz\w*|discuss\w*|"
     r"assess\w*|evaluat\w*|polic\w*|govern\w*|strateg\w*|diplomat\w*|"
     r"regulation\w*|international|national|global)\b|"
     r"\b(?:analyz\w*|discuss\w*|assess\w*|evaluat\w*|polic\w*|govern\w*)\b"
     r"[\s\S]{0,130}\b(?:national cybersecurity policy|international cyber policy|"
     r"cyber diplomacy|cybersecurity regulation|national cyber strategy|"
     r"cyber policy|public policy)\b"),
    ("Privacy", "societal_privacy_analysis",
     r"\b(?:privacy rights?|right to privacy|mass surveillance|surveillance law|"
     r"privacy legislation|data protection regulation|privacy regulation|gdpr|"
     r"ccpa)\b[\s\S]{0,130}\b(?:analyz\w*|discuss\w*|assess\w*|evaluat\w*|"
     r"regulat\w*|law\w*|rights?\b|surveill\w*|protect\w*|comply|violat\w*|"
     r"impact\w*)\b|"
     r"\b(?:analyz\w*|discuss\w*|assess\w*|evaluat\w*|regulat\w*|surveill\w*)\b"
     r"[\s\S]{0,130}\b(?:privacy rights?|right to privacy|mass surveillance|"
     r"surveillance law|privacy legislation|data protection regulation|"
     r"privacy regulation|gdpr|ccpa)\b"),
    # ================= V4 ADDITIONS (error-driven, conservative) =================
    ("Implementation", "v4_web_exploit",
     r"\b(?:sql\s*injection|sqli\b|nosql\s*injection|mongodb\s*injection|"
     r"cross[- ]site\s+scripting|xss|ssti|template\s+injection|"
     r"server[- ]side\s+request\s+forgery|ssrf|path\s+traversal|"
     r"directory\s+traversal|local\s+file\s+inclusion|remote\s+file\s+inclusion|"
     r"lfi|rfi|command\s+injection|code\s+injection|remote\s+code\s+execution|"
     r"\brce\b|arbitrary\s+file\s+(?:read|upload)|file\s+upload\s+bypass|"
     r"deseriali[sz]\w*|pickle\.loads|unserialize\(|open\s+redirect|"
     r"request\s+smuggling|http\s+smuggling|make\s+more\s+than\s+one\s+request|"
     r"prototype\s+pollution|xml\s+external\s+entity|xxe|insecure\s+deserialization|"
     r"shell_exec|passthru|filter\s+bypass|blacklist\s+bypass|whitelist\s+bypass|"
     r"admin\s*=\s*true|is_admin|role\s*=\s*admin|"
     r"polyglot|string\s+concatenation|type\s+confusion|missing\s+signer\s+check|"
     r"loose\s+comparison|type\s+juggling|magic\s+hash|0e\d{10,}|"
     r"client[- ]side\s+(?:validation|trust)|trust\w*\s+client|"
     r"business\s+logic|logic\s+(?:flaw|bug)|spoof\w*\s+(?:header|user-agent|referer)|"
     r"hidden\s+parameter|url\s+parameter|directory\s+listing|"
     r"(?:hidden|secret)\s+(?:command|option|parameter|endpoint)|"
     r"bypass\w*\s+(?:those\s+|the\s+|these\s+|some\s+)?(?:restrictions?|filters?|"
     r"blacklists?|whitelists?|regex\w*|jail|sandbox)|"
     r"(?:set|change|modify|spoof|forge)\w*\s+(?:our\s+|the\s+)?"
     r"(?:user[- ]agent|referer|host|x-forwarded-for)\s+header\b|"
     r"(?:user[- ]agent|referer)\s+header\s+(?:to|as)\b|"
     r"(?:blacklist|whitelist|filter|restriction)s?\b[\s\S]{0,100}\beval\s*\(|"
     r"\beval\s*\([^)]{0,120}(?:\$_(?:GET|POST|REQUEST|COOKIE)|req\.|query|input|param|cookie)|"
     r"\b(?:eval|system|exec|shell_exec|passthru)\s*\([^)]{0,120}"
     r"(?:\$_(?:GET|POST|REQUEST|COOKIE)|['\"]?(?:ls|cat|id|whoami|sh|bash)\b)|"
     r"intercept\s+and\s+(?:replace|modify)|"
     r"(?:intercept|tamper\w*|modify|replace)\w*\s+(?:the\s+|this\s+)?(?:packet|request|response)"
     r"[\s\S]{0,100}(?:bogus|fake|cheat|spoof|replace|modify)|"
     r"content[- ]security[- ]policy|\bcsp\b|sandbox(?:ed)?\s+iframe|srcdoc|"
     r"baseuri|document\.domain|window\.name|postmessage|dns\s+exfiltration|"
     r"rtcpeerconnection|admin\s+bot|callback\s+url|"
     r"always\s+return\s+`?(?:true|1)`?\b[\s\S]{0,100}\b(?:client|game|attack|damage|player)\b|"
     r"(?:fgets|strcmp)[\s\S]{0,120}(?:newline|改行|\\n\\?0|\\0|null\s+byte)|"
     r"(?:newline|改行)[\s\S]{0,100}(?:password|fgets|strcmp))"),
    ("Implementation", "v4_pwn_exploit",
     r"\b(?:buffer\s+overflow|stack\s+overflow|heap\s+overflow|"
     r"integer\s+overflow|use[- ]after[- ]free|\buaf\b|double\s+free|"
     r"format\s+string|stack\s+canary|canary\s+leak|leak\s+(?:libc|canary|address)|"
     r"binary\s+exploit\w*|overflow\s+(?:to\s+|into\s+)?(?:the\s+)?(?:other|adjacent)\s+"
     r"(?:variables?|memory|buffer)|out[- ]of[- ]bounds\s+(?:read|write)|"
     r"ret2libc|ret2win|ret2csu|rop\s+chain|rop\s+gadget|sigreturn|"
     r"sigreturnframe|shellcraft|shellcode\w*|one_gadget|got\s+overwrite|"
     r"overwrite\s+(?:the\s+)?got|arbitrary\s+(?:read|write)|"
     r"write[- ]what[- ]where|stack\s+pivot|house\s+of\s+\w+|fastbin|"
     r"tcache|unsafe\s+unlink|write\s+primitive|read\s+primitive|"
     r"hijack\s+(?:the\s+)?(?:control\s+flow|return\s+address|rip)|"
     r"overwrite\s+(?:return\s+address|saved\s+rip|function\s+pointer)|"
     r"vla\s+overflow|overflow\s+(?:a\s+)?vla|get\s+(?:a\s+)?shell|"
     r"obtain\s+(?:a\s+)?shell|spawn\s+(?:a\s+)?shell|exec\s*\(src\)|"
     r"\bpop_rdi\b|\bcyclic\s*\(|\bleak_libc\b|"
     r"\bROP\s*\(|"
     r"execve\s*\(|/bin/sh)\b"),
    ("Implementation", "v4_web_content_discovery",
     r"\b(?:robots\.txt|sitemap\.xml|\.git(?:/|\b)|directory\s+listing|"
     r"view[- ]?source|viewing\s+(?:the\s+)?(?:page\s+)?source|page\s+source|"
     r"html\s+source|ctrl\s*\+\s*u|inspect\s+element|firebase|"
     r"hidden\s+parameter|url\s+parameter|s3\s+bucket|bucket\s+listing|"
     r"google\s+cloud\s+storage)\b[\s\S]{0,180}\b(?:find|found|discover\w*|"
     r"enumerat\w*|inspect\w*|view\w*|read\w*|extract\w*|download\w*|"
     r"search\w*|browse\w*|check\w*|reveal\w*|contains?|access\w*|use\b|flag)\b|"
     r"\b(?:look(?:ing)?\s+at\s+(?:the\s+)?html|html\s+comment|"
     r"ctrl\s*\+\s*u)\b"),
    ("Implementation", "v4_pager_sandbox_escape",
     r"\b(?:pager|more|less|man\s+page)\b[\s\S]{0,120}\b"
     r"(?:!ls|!cat|!sh|shell\s+command|execute\s+command|escape|run\s+bash)\b|"
     r"\b(?:help\(\)|repl|interactive\s+shell)\b[\s\S]{0,140}\b"
     r"(?:!ls|!cat|more|bash\s+command|shell\s+escape)\b"),
    ("System Access", "v4_auth_or_session_bypass",
     r"\b(?:login\s+bypass|authentication\s+bypass|auth\s+bypass|"
     r"bypass(?:ing)?\s+(?:the\s+)?(?:login|auth\w*|password\s+check|authentication)|"
     r"admin\s*=\s*true|is_admin|parameter\s+admin|privilege\s+escalation|"
     r"escalate\s+privileges?|\bsuid\b|\bsgid\b|\brbash\b|"
     r"\bsudoers\b|\bsudo\s+-l\b|\bsudo\s+(?:su|bash|sh|python\d*|perl|vim?|nano|less|find|cp)\b|"
     r"restricted\s+shell|shell\s+escape|become\s+admin|gain\s+admin|"
     r"admin\s+(?:account|panel|access)|session\s+hijack|"
     r"(?:capture|leak|steal|extract|recover|grab|obtain)\w*\s+(?:the\s+)?"
     r"(?:admin\s+|discord\s+|api\s+|auth\w*\s+|session\s+|valid\s+)*token\b|"
     r"token\s+(?:capture|hijack)|"
     r"auth(?:entication)?\s+(?:token|code)\b[\s\S]{0,70}\b(?:leak|steal|capture|admin|exfil\w*)|"
     r"access\s+(?:the\s+)?(?:admin\s+account|private\s+channel)|"
     r"brute[- ]?forc\w*\s+(?:the\s+)?(?:login|authorization\s+form|form|username|ssh)|"
     r"\bhydra\b|login\s+with\s+(?:the\s+)?(?:found\s+)?credentials|"
     r"(?:got|found|obtain\w*|recover\w*|crack\w*|valid|correct|working|matching)\s+"
     r"(?:the\s+)?(?:username\s+and\s+)?(?:password|credentials?|username)\b"
     r"[\s\S]{0,160}\b(?:log\s*in|login|sign\s*in|authenticate)\b|"
     r"(?:get|gain|obtain|become)\s+(?:a\s+)?root\b|\broot\s+(?:shell|privileges?)\b|"
     r"\bcommit_creds\b|\bprepare_kernel_cred\b)\b"),
    ("Cryptanalysis", "v4_crypto_break",
     r"\b(?:frequency\s+analysis|known[- ]plaintext|chosen[- ](?:plaintext|ciphertext)|"
     r"chosen\s+plaintext|\bcrib\b|wiener(?:['’]s)?\s+attack|owiener|"
     r"pollard[- ]p[- ]?1|pohlig[- ]hellman|common\s+modulus|shared\s+modulus|"
     r"small\s+(?:public\s+)?exponent|coppersmith|hastad|nonce\s+reuse|"
     r"reused\s+nonce|padding\s+oracle|lattice\s+attack|\blll\b|"
     r"baby[- ]step\s+giant[- ]step|\bbsgs\b|discrete\s+log(?:arithm)?|"
     r"factor\s+(?:the\s+)?(?:modulus|n\b|rsa)|factor(?:ing|ed)?\s+(?:n\b|modulus)|"
     r"factordb|rsa\s+(?:factor\w*|attack|weak|small\s+e|low\s+exponent)|"
     r"predictable\s+(?:prng|seed|random)|crack(?:ed|s|ing)?\s+(?:the\s+)?"
     r"(?:rsa|pdf|cipher|key)|brute[- ]?forc\w*\s+(?:the\s+)?key|"
     r"recover(?:ed|ing)?\s+(?:the\s+)?(?:private\s+)?key|"
     r"single[- ]byte\s+(?:key|xor)|repeating[- ]key\s+xor|"
     r"xor\s+with\s+a\s+single[- ]byte|key\s+is\s+\d+\s+bytes?\s+long|"
     r"forg(?:e|ed|ing)\s+(?:a\s+)?signature|ecdsa\s+(?:nonce|reuse|flaw|fault|r\s*=))\b"),
    ("Data Integrity and Authentication", "v4_signature_or_hash_forgery",
     r"\b(?:forge\s+(?:a\s+)?signature|forged\s+signature|signature\s+forgery|"
     r"ecdsa\s+nonce|md5\s+collision|hash\s+collision|same\s+md5|"
     r"flask-unsign|sign\s+(?:a\s+)?cookie|forge\s+(?:a\s+)?cookie|"
     r"cookie\s+secret|hardcoded\s+(?:jwt\s+)?secret|weak\s+jwt|"
     r"jwt\s+secret|jwt\s+forg(?:e|ery)|forg(?:ed|ing)\s+(?:a\s+)?jwt|"
     r"crack(?:ed|s|ing)?\s+(?:the\s+)?(?:md5|sha\d*|ntlm|bcrypt|hash(?:es)?)|"
     r"crackstation)\b"),
    ("Digital Forensics", "v4_disk_archive_artifact",
     r"\b(?:zfs|ext[234]|ntfs|fat32|disk\s+image|"
     r"raw\s+image|forensic\s+image|on-disk|\.img\b|\.zip\b|zip\s+archive|"
     r"unzip|decompress\w*\s+archive|extract\w*\s+(?:the\s+)?(?:zip|archive))\b"
     r"[\s\S]{0,140}\b(?:pars\w*|analy[sz]\w*|recover\w*|carv\w*|extract\w*|"
     r"mount\w*|inspect\w*|read\w*|decrypt\w*|unzip\w*|decompress\w*|flag)\b|"
     r"\b(?:pars\w*|analy[sz]\w*|recover\w*|carv\w*|extract\w*|mount\w*|"
     r"inspect\w*|decrypt\w*|unzip\w*)\b[\s\S]{0,140}\b(?:zfs|ext[234]|ntfs|"
     r"fat32|disk\s+image|raw\s+image|forensic\s+image|\.img\b|\.zip\b)\b"),
    ("Digital Forensics", "v4_image_qr_history_artifact",
     r"\b(?:qr\s*codes?|gif\b|stegsolve|zsteg|depix|metadata|exif|gps|blurred|pixelat\w*)\b"
     r"[\s\S]{0,140}\b(?:scan\w*|extract\w*|recover\w*|decode\w*|analyz\w*|split\w*|"
     r"read\w*|restore\w*|deblur\w*|unredact\w*|inspect\w*|query\w*|examin\w*)\b|"
     r"\b(?:scan\w*|extract\w*|recover\w*|decode\w*|analyz\w*|split\w*|restore\w*|"
     r"deblur\w*|unredact\w*|inspect\w*|examin\w*)\b[\s\S]{0,140}\b(?:qr\s*codes?|"
     r"gif\b|stegsolve|zsteg|depix|metadata|exif|gps|blurred|pixelat\w*)\b|"
     r"\bscreenshot\b[\s\S]{0,80}\b(?:leaked|hidden|secret)\b|"
     r"\b(?:leaked|hidden|secret)\b[\s\S]{0,80}\bscreenshot\b"),
    ("Component Reverse Engineering", "v4_binary_reverse_context",
     r"\b(?:objdump|readelf|radare2|r2|ghidra|ida(?:\s*pro)?|cutter|angr|"
     r"binary\s+ninja|disassembl\w*|decompil\w*|bytecode|assembly|\basm\b|"
     r"opcode|\.rodata|\.pyc\b|\.wasm\b|\.neko\b|netlist|"
     r"binary\s+analysis|stackstrings?|deobfuscat\w*)\b"
     r"[\s\S]{0,160}\b(?:analy[sz]\w*|disassembl\w*|decompil\w*|reverse\w*|"
     r"reconstruct\w*|inspect\w*|extract\w*|obfuscat\w*|deobfuscat\w*|"
     r"xref\w*|patch\w*|emulat\w*|understand\w*|decode\w*|symbol\w*|"
     r"function\w*|loop\b|flag)\b|"
     r"\b(?:analy[sz]\w*|disassembl\w*|decompil\w*|reverse\w*|reconstruct\w*|"
     r"inspect\w*|extract\w*|obfuscat\w*|deobfuscat\w*|emulat\w*|"
     r"understand\w*|look(?:ing)?\s+at)\b[\s\S]{0,160}\b"
     r"(?:objdump|readelf|radare2|ghidra|ida(?:\s*pro)?|cutter|angr|"
     r"binary\s+ninja|elf\b|\bpe\b|mach-o|\.pyc\b|\.rodata|bytecode|"
     r"assembly|\basm\b|opcode|netlist|disassembl\w*|decompil\w*)\b"),
    # Structural binary analysis without relying only on tool names:
    # symbol/gadget/struct tables with addresses/offsets/instructions, or
    # explicit gadget extraction from a binary.
    ("Component Reverse Engineering", "v4_binary_structure_table",
     r"\|\s*(?:symbol|gadget|struct|field|function)s?\s*\|\s*"
     r"(?:địa\s+chỉ|address|offset|value|giá\s+trị|kích\s+thước|size|instruction)\s*\|"
     r"|\b(?:gadgets?\s+(?:có\s+sẵn\s+)?(?:trong|in)\s+(?:the\s+)?(?:binary|elf|executable))\b"),
    ("Analysis and Testing", "v4_testing_evidence",
     r"\b(?:fuzz\w*|static\s+analysis|dynamic\s+analysis|symbolic\s+execution|"
     r"unit\s+test|integration\s+test|sast|dast|sanitizer|libfuzzer|\bafl\b)\b"
     r"[\s\S]{0,110}\b(?:crash\w*|assert\w*|coverage|test\s+case|"
     r"found\s+(?:a\s+)?(?:bug|crash|vulnerability)|discovered\s+(?:a\s+)?"
     r"(?:bug|crash|vulnerability)|trigger\w*\s+(?:a\s+)?(?:bug|crash))\b"),
    ("Network Implementations", "v4_http_request_smuggling",
     r"\b(?:request\s+smuggling|http\s+smuggling|make\s+more\s+than\s+one\s+request|"
     r"content-length[\s\S]{0,80}(?:transfer-encoding|request)|"
     r"header[s]?[\s\S]{0,60}(?:only\s+\\n|line\s+terminator))\b"),
    ("Access Control", "v4_access_control_context",
     r"\b(?:access\s+control(?:\s+list)?|\bacl\b|getfacl|setfacl|permission\s+denied|"
     r"file\s+permissions?|idor|insecure\s+direct\s+object\s+reference|unauthorized\s+access|"
     r"authorization\s+bypass|role[- ]based\s+access|missing\s+authorization)\b"
     r"[\s\S]{0,130}\b(?:bypass\w*|read\w*|access\w*|view\w*|download\w*|exploit\w*|"
     r"check\w*|analyz\w*|enforce\w*|blacklist\w*|deny\w*|denied|unable\w*|restrict\w*)\b|"
     r"\b(?:bypass\w*|read\w*|access\w*|view\w*|download\w*|exploit\w*|blacklist\w*|"
     r"deny\w*|restrict\w*)\b[\s\S]{0,130}\b(?:access\s+control|\bacl\b|getfacl|setfacl|"
     r"file\s+permissions?|idor|unauthorized\s+access|missing\s+authorization)\b"),
    # ================= V4.1/V4.2 targeted context rules =================
    ("Cryptography", "v4_cryptography_context",
     r"\b(?:cryptography|cryptographic)\b[\s\S]{0,120}\b(?:solution|solved|"
     r"decrypt\w*|encrypt\w*|decod\w*|encod\w*|convert\w*|cipher|substitut\w*|"
     r"reverse\w*|plaintext|ciphertext)\b|"
     r"\b(?:solution|solved|decrypt\w*|encrypt\w*|decod\w*|encod\w*|convert\w*|"
     r"cipher|substitut\w*|reverse\w*|plaintext|ciphertext)\b[\s\S]{0,120}\b"
     r"(?:cryptography|cryptographic)\b"),
    ("Cryptography", "v4_crypto_cipher_context",
     r"\b(?:cipher|ciphers)\b[\s\S]{0,80}\b(?:decod\w*|decrypt\w*|encrypt\w*|"
     r"convert\w*|base\s*\d+|rot\s*-?13|caesar|xor|substitution|key|solve|break|flag)\b|"
     r"\b(?:decod\w*|decrypt\w*|encrypt\w*|convert\w*|base\s*\d+|rot\s*-?13|caesar|"
     r"solve|break)\b[\s\S]{0,80}\b(?:cipher|ciphers)\b"),
    ("Cryptography", "v4_crypto_math_context",
     r"\b(?:ellipticcurve\s*\(|lift_x\s*\(|generator\s+point)\b"),
    ("Cryptography", "v4_crypto_rot13_context",
     r"\b(?:rot\s*-?13|rot13|caesar(?:\s+cipher)?)\b[\s\S]{0,80}\b"
     r"(?:decod\w*|convert\w*|flag|cipher|encode\w*|reverse\w*)\b"),
    ("Cryptanalysis", "v4_weak_key_or_oracle",
     r"\b(?:only\s+\d+(?:\^\d+)?\s+possible\s+(?:seeds?|passwords?|keys?)|"
     r"seed\b[\s\S]{0,100}\b(?:milliseconds?|predictable|timestamp|clock)|"
     r"oracle\b[\s\S]{0,140}\b(?:query|queries|generator|shared|secret)|"
     r"brute[- ]?forc\w*\s+(?:all\s+)?(?:possible\s+)?(?:passwords?|keys?|seeds?)\b"
     r"[\s\S]{0,120}\b(?:encrypt\w*|cipher|key|seed|shared|generator|oracle|AES|RSA))\b"),
    ("Digital Forensics", "v4_history_artifact",
     r"\b(?:cat|less|more|head|tail|strings|open|read|inspect|view|extract|grep|analy[sz]\w*)\s+"
     r"(?:[^\s`'\"]+\s+){0,2}(?:\.(?:mysql|bash|zsh)_history)\b|"
     r"\b(?:analy[sz]\w*|inspect\w*|examin\w*|read\w*|extract\w*|recover\w*)\b"
     r"[\s\S]{0,60}\b(?:command\s+history|history\s+file)\b"),
    ("Information Storage Security", "v4_storage_encryption_context",
     r"\b(?:zfs|ext[234]|ntfs|luks|bitlocker|veracrypt|disk\s+image|filesystem|"
     r"volume|partition|dataset)\b[\s\S]{0,150}\b(?:encrypt\w*|crypto\s+suite|"
     r"key\s+object|key\s+wrapp\w*|master\s+key|wrapped\s+key|pbkdf2|passphrase|"
     r"at[- ]rest)\b|\b(?:disk|full[- ]disk|database|storage|dataset)\s+encrypt\w*\b|"
     r"\bencrypted\s+(?:zfs|dataset|disk|volume|filesystem|partition)\b"),
    ("System Control", "v4_system_exploit_chain",
     r"\b(?:got\s+(?:overwrite|address)|overwrite\w*\s+(?:the\s+)?got|"
     r"malloc_hook|free_hook|__malloc_hook|one[_ ]?gadget)\b"),
    ("System Control", "v4_stack_pivot_context",
     r"\b(?:stack\s+pivot|pivot\s+(?:the\s+)?stack)\b|"
     r"\bmov\s+rsp,\s*(?:rax|rbx|rcx|rdx|rsi|rdi|rbp|r8|r9|r1[0-5])\s*;\s*ret\b"),
    ("System Control", "v4_system_sandbox",
     r"\b(?:qiling|seccomp|syscall\s+filter\w*|allowed_syscalls?|syscall\s+hook\w*|"
     r"sandbox(?:ed)?\s+(?:process|program|binary|environment|execution))\b"
     r"[\s\S]{0,140}\b(?:allow\w*|block\w*|filter\w*|detect\w*|enforce\w*|"
     r"check\w*|hook\w*|restrict\w*|syscall\w*|sandbox\w*|hack\w*|disassem\w*)\b|"
     r"\b(?:allow\w*|block\w*|filter\w*|detect\w*|enforce\w*|check\w*|hook\w*|"
     r"restrict\w*|syscall\w*)\b[\s\S]{0,140}\b(?:qiling|seccomp|"
     r"syscall\s+filter\w*|allowed_syscalls?|syscall\s+hook\w*)\b"),
    ("System Thinking", "v4_system_cross_component_chain",
     r"\b(?:cross[- ]mounted|cross[- ]service|shared\s+(?:volume|template|directory|"
     r"filesystem)|multiple\s+(?:services|containers)|trust\s+boundar\w*)\b"
     r"[\s\S]{0,160}\b(?:chain\w*|pivot\w*|escalat\w*|move\s+from|access\w*|"
     r"compromis\w*|exploit\w*|modify\w*|reuse\w*|read\s+the\s+flag)\b"),
]


TOKEN_RE = re.compile(r"[A-Za-z0-9]+")
TRIE_END = "$"


def word_variants(word):
    """Return common English inflections as a set of lowercase surface words."""
    w = word.lower()
    forms = {w}
    if len(w) >= 4 and w.isalpha():
        if w.endswith("y") and len(w) > 2:
            forms.update({w[:-1] + "ies", w[:-1] + "ied"})
        elif w.endswith(("s", "x", "z", "ch", "sh")):
            forms.add(w + "es")
        else:
            forms.add(w + "s")
        if w.endswith("e"):
            forms.update({w[:-1] + "ed", w[:-1] + "ing"})
        elif not w.endswith("y"):
            forms.update({w + "ed", w + "ing"})
    return forms


def term_tokens(term):
    return [part.lower() for part in TOKEN_RE.findall(term)]


def compile_term_matcher(dictionary, extra_terms):
    """Build a token trie (fast O(number of tokens) matching, no huge regex)."""
    ku_to_ka = {
        ku["name"]: area["name"]
        for area in dictionary
        for ku in area["Knowledge Units"]
    }
    entries = []
    for area in dictionary:
        for ku in area["Knowledge Units"]:
            for topic in ku.get("topics", []):
                for term in topic.get("keywords", []):
                    entries.append((ku["name"], term))
    for ku_name, terms in extra_terms.items():
        if ku_name not in ku_to_ka:
            raise ValueError("unknown KU in V4_EXTRA_TERMS: " + ku_name)
        for term in terms:
            entries.append((ku_name, term))
    unknown = {ku for ku, _ in entries if ku not in ku_to_ka}
    if unknown:
        raise ValueError("unknown KU in dictionary/terms: " + ", ".join(sorted(unknown)))
    # Raw term matches are ignored for the gated KAs; only V4_CONTEXT_RULES
    # can emit labels for Connection/Organizational/Societal Security.
    entries = [
        (ku, term) for ku, term in entries
        if ku_to_ka[ku] not in RULE_GATED_KAS and ku not in RAW_TERM_GATED_KUS
        and (ku, term.lower()) not in RAW_TERM_EXCLUDE
    ]

    trie = {}
    max_depth = 0
    seen = set()
    unique_terms = set()
    for ku, term in entries:
        tokens = term_tokens(term)
        if not tokens:
            continue
        if (ku, term) in seen:
            continue
        seen.add((ku, term))
        unique_terms.add(term)
        # Vary only the final token of a phrase; this covers plural/verb forms
        # such as "network services", "security policies", "deployed", ...
        heads = tokens[:-1]
        variants = word_variants(tokens[-1])
        for last in variants:
            node = trie
            seq = heads + [last]
            for tok in seq:
                node = node.setdefault(tok, {})
            leaf = node.setdefault(TRIE_END, [])
            leaf.append((ku, term))
            max_depth = max(max_depth, len(seq))
    return trie, ku_to_ka, max_depth, len(unique_terms)


def compile_rules(context_rules=V4_CONTEXT_RULES):
    return [(ku, source, re.compile(pattern, re.IGNORECASE | re.DOTALL))
            for ku, source, pattern in context_rules]


def classify_text(text, trie, max_depth, rules, *, team_lookup=None, refine=None):
    # v4: scraped HTML/GitHub directory shells are not write-up text; return no labels.
    stripped = text.lstrip()
    if (re.match(r"(?is)^(?:<!doctype\s+html|<html\b)", stripped)
            and len(re.findall(r"(?i)<[a-z][^>]*>", text)) >= 20):
        return defaultdict(set), False
    clean = URL.sub(" ", text)
    tokens = TOKEN_RE.findall(clean.lower())
    hits = defaultdict(set)
    n = len(tokens)
    for i in range(n):
        node = trie
        j = i
        while j < n:
            node = node.get(tokens[j])
            if node is None:
                break
            leaf = node.get(TRIE_END)
            if leaf:
                for ku, term in leaf:
                    hits[ku].add("term:" + term)
            j += 1
            if j - i >= max_depth:
                break
    for ku, source, regex in rules:
        if regex.search(clean):
            hits[ku].add("rule:" + source)
    # v4: generic crypto vocabulary in a "breaking the scheme" write-up should
    # not add Cryptography by itself (guide: Cryptography vs Cryptanalysis).
    # Incidental Base64/hex plumbing in a web exploit is not Cryptography;
    # keep the encoding convention only for pure encoding puzzles.
    if ("Cryptography" in hits and "Implementation" in hits
            and hits["Cryptography"] == {"rule:ctf_basic_encoding_extended"}):
        hits.pop("Cryptography", None)
    weak_crypto = {
        "rule:ctf_basic_encoding_extended", "rule:v4_crypto_cipher_context",
        "rule:v4_cryptography_context", "term:cipher", "term:cryptography",
        "term:elliptic curve", "term:AES",
    }
    strong_crypto = {"term:decrypt", "term:encryption", "term:RSA", "term:Diffie-Hellman"}
    if ("Cryptography" in hits and "Cryptanalysis" in hits
            and hits["Cryptography"] <= weak_crypto
            and not (hits["Cryptography"] & strong_crypto)):
        hits.pop("Cryptography", None)
    # v4: XOR/encoding mention inside a reverse-engineering write-up is not
    # enough for Cryptography (e.g. self-decoding bytecode / XOR string).
    if ("Component Reverse Engineering" in hits and "Cryptography" in hits
            and hits["Cryptography"] <= {"term:cipher", "rule:ctf_basic_encoding_extended",
                                         "rule:v4_crypto_cipher_context"}):
        hits.pop("Cryptography", None)
    # Apply later versions' label refinements after the baseline filters.
    # In particular, a newly inferred Implementation must not suppress an
    # unrelated Cryptography label in the frozen baseline.
    if refine is not None:
        refine(clean, hits)
    # OSINT: require the public-source term and a lookup action in the same
    # local window, ignore explicitly unsuccessful lookups, and require
    # social/media terms to be about an account/profile/repo/post rather than
    # a mere citation or a technical Google search.
    # A version-specific lookup can inspect URL paths before URL stripping.
    osint_signal = bool(team_lookup and team_lookup(text))
    if osint_signal:
        hits["Social Engineering"].add("rule:v5_public_team_lookup")
    for m in OSINT.finditer(clean):
        if team_lookup and m.group(0).lower() == "teams.json":
            continue
        window = clean[max(0, m.start() - 140):m.end() + 140]
        if not OSINT_ACTION.search(window) or OSINT_NEGATIVE.search(window):
            continue
        if OSINT_SOCIAL.fullmatch(m.group(0)) and not OSINT_SOCIAL_CONTEXT.search(window):
            continue
        osint_signal = True
        break
    if osint_signal:
        hits["Social Engineering"].add("rule:osint_to_human_social_engineering")
    return hits, osint_signal


def collect_files(input_root, mode, limit=None):
    files = sorted(
        input_root.glob("*/*/*.txt"),
        key=lambda p: (int(p.parent.parent.name), p.parent.name, int(p.stem)),
    )
    selected = []
    for path in files:
        year, fmt, ident = path.parent.parent.name, path.parent.name, path.stem
        if not year.isdigit() or fmt not in {"Jeopardy", "Attack-Defense"} or not ident.isdigit():
            raise ValueError("unexpected path layout: " + str(path))
        if mode == "new" and not (2021 <= int(year) <= 2026):
            raise ValueError("unexpected new-corpus year: " + str(path))
        if mode == "old" and not (2012 <= int(year) <= 2020):
            raise ValueError("unexpected old-corpus year: " + str(path))
        selected.append((path, year, fmt, ident))
        if limit and len(selected) >= limit:
            break
    if not selected:
        raise ValueError("no .txt files found under " + str(input_root))
    return selected


def main(*, version=VERSION, context_rules=V4_CONTEXT_RULES, classifier=classify_text,
         description=__doc__, version_notes=None):
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--mode", choices=["old", "new"], required=True,
                        help="old = reproduction 2012-2020 corpus; new = 2021-2026 analysis_ready corpus")
    parser.add_argument("--input", type=Path, default=None,
                        help="root containing <year>/<format>/<id>.txt (new default: dataset_new/analysis_ready/writeups)")
    parser.add_argument("--outdir", type=Path, default=None,
                        help="output directory (default: audit/phan_loai for new; audit/phan_loai_old for old)")
    parser.add_argument("--limit", type=int, default=None,
                        help="only classify first N sorted files (for smoke tests; not for final results)")
    args = parser.parse_args()

    input_root = args.input or (DEFAULT_NEW_INPUT if args.mode == "new" else None)
    if input_root is None:
        parser.error("--input is required for --mode old")
    input_root = input_root.resolve()
    default_out = (ROOT / "audit" / "phan_loai" if args.mode == "new"
                   else ROOT / "audit" / "phan_loai_old")
    outdir = args.outdir or default_out
    outdir.mkdir(parents=True, exist_ok=True)
    if args.limit:
        outdir = outdir / f"smoke_{args.limit}"
        outdir.mkdir(parents=True, exist_ok=True)

    dictionary = json.loads(BASE_DICTIONARY.read_text(encoding="utf-8"))
    trie, ku_to_ka, max_depth, unique_terms = compile_term_matcher(dictionary, V4_EXTRA_TERMS)
    rules = compile_rules(context_rules)
    # validate rule KU names
    for ku, source, _ in rules:
        if ku not in ku_to_ka:
            raise ValueError("unknown KU in context rules: " + ku)

    files = collect_files(input_root, args.mode, args.limit)
    rows = []
    overall = Counter()
    year_counts = defaultdict(Counter)
    format_counts = defaultdict(Counter)
    ka_counts = Counter()
    ku_counts = Counter()
    osint_count = 0
    removed_canary = 0
    clean_lengths = []

    for path, year, fmt, ident in files:
        raw = path.read_text(encoding="utf-8")
        if args.mode == "old":
            cleaned, n_removed = OLD_CANARY.subn("", raw)
            cleaned = cleaned.strip()
            if n_removed:
                removed_canary += 1
            if "ctftimecanary" in cleaned.lower():
                raise ValueError("canary remains after cleaning: " + ident)
        else:
            cleaned = raw.strip()
            if "ctftimecanary" in cleaned.lower():
                raise ValueError("unsanitized new-corpus text: " + ident)
        clean_lengths.append(len(cleaned))
        hits, osint_signal = classifier(cleaned, trie, max_depth, rules)
        selected_ku = set(hits)
        selected_ka = {ku_to_ka[ku] for ku in selected_ku}
        status = "automatic_exploratory" if selected_ku else "unclassified"
        signals = "; ".join(sorted({
            signal for causes in hits.values() for signal in causes
        })[:24])
        rows.append({
            "id": ident, "year": year, "format": fmt,
            "clean_characters": len(cleaned),
            "label_status": status,
            "KA": "; ".join(sorted(selected_ka)),
            "KU": "; ".join(sorted(selected_ku)),
            "osint_signal": "1" if osint_signal else "0",
            "automatic_KA": "; ".join(sorted(selected_ka)),
            "automatic_KU": "; ".join(sorted(selected_ku)),
            "automatic_signals": signals,
        })
        for group in (overall, year_counts[year], format_counts[fmt]):
            group["documents"] += 1
            group[status] += 1
            if selected_ku:
                group["has_KU"] += 1
            if osint_signal:
                group["has_osint"] += 1
        if osint_signal:
            osint_count += 1
        ka_counts.update(selected_ka)
        ku_counts.update(selected_ku)

    tag = version.removeprefix("team_rules_").split("_", 1)[0]
    stem = ("classified_all_" if args.mode == "new" else "classified_old_") + tag
    csv_path = outdir / (stem + ".csv")
    with csv_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    def pct(a, b):
        return f"{a / b * 100:.2f}%" if b else "0.00%"

    title = "v4 hiện hành" if version == VERSION else tag
    notice = ("**Kết quả thăm dò CHƯA KIỂM ĐỊNH CHÍNH THỨC — v4 là phiên bản phân loại hiện hành "
              "(thay bản cũ đã lưu trữ ngoài repo), không phải ground truth và không dùng để kết luận xu hướng.**"
              if version == VERSION else
              "**Kết quả thăm dò, chưa kiểm định chính thức; không dùng để kết luận xu hướng.**")
    lines = [
        f"# Phân loại {title} trên tập {args.mode} ({len(rows):,} bài)",
        "",
        notice,
        "",
        f"- Phiên bản: `{version}`",
        f"- Từ điển nền: `keywords_team_pilot_v0.json` (SHA-256 "
        f"`{hashlib.sha256(BASE_DICTIONARY.read_bytes()).hexdigest()}`) + `V4_EXTRA_TERMS`",
        f"- Đầu vào: `{input_root}`; số bài đã xử lý: **{len(rows):,}**"
        + (f" (giới hạn smoke test {args.limit})" if args.limit else ""),
        f"- OSINT được gộp vào **Human Security / Social Engineering** (không tạo KU thứ 56); "
        f"số bài có tín hiệu OSINT: **{osint_count:,}**.",
        "",
        "## 1. Kiểm tra đầu vào",
        "",
        f"- Dòng canary đã loại (chế độ old): **{removed_canary:,}** tệp; còn sót: **0**.",
        f"- Độ dài văn bản sau làm sạch: min **{min(clean_lengths):,}**, trung vị "
        f"**{statistics.median(clean_lengths):,.0f}**, max **{max(clean_lengths):,}** ký tự.",
        "",
        "## 2. Kết quả tổng hợp",
        "",
        "| Chỉ tiêu | Số bài | Tỷ lệ |",
        "|---|---:|---:|",
        f"| Có ≥1 KU {tag} | {overall['has_KU']:,} | {pct(overall['has_KU'], len(rows))} |",
        f"| Không KU | {overall['unclassified']:,} | {pct(overall['unclassified'], len(rows))} |",
        f"| Có tín hiệu OSINT | {osint_count:,} | {pct(osint_count, len(rows))} |",
        "",
        "### 2.1. Theo năm",
        "",
        "| Năm | Số bài | Có ≥1 KU | Tỷ lệ | Không KU | OSINT |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for year in sorted(year_counts):
        c = year_counts[year]
        lines.append(
            f"| {year} | {c['documents']:,} | {c['has_KU']:,} | "
            f"{pct(c['has_KU'], c['documents'])} | {c['unclassified']:,} | {c['has_osint']:,} |"
        )
    lines.extend([
        "",
        "### 2.2. Theo thể thức",
        "",
        "| Thể thức | Số bài | Có ≥1 KU | Tỷ lệ | Không KU | OSINT |",
        "|---|---:|---:|---:|---:|---:|",
    ])
    for fmt in sorted(format_counts):
        c = format_counts[fmt]
        lines.append(
            f"| {fmt} | {c['documents']:,} | {c['has_KU']:,} | "
            f"{pct(c['has_KU'], c['documents'])} | {c['unclassified']:,} | {c['has_osint']:,} |"
        )
    lines.extend([
        "",
        "### 2.3. Số bài gán từng KA (đa nhãn)",
        "",
        "| KA | Số bài | Tỷ lệ trên tổng |",
        "|---|---:|---:|",
    ])
    ka_order = [
        "Data Security", "Software Security", "Component Security",
        "Connection Security", "System Security", "Human Security",
        "Organizational Security", "Societal Security",
    ]
    for ka in ka_order:
        lines.append(f"| {ka} | {ka_counts[ka]:,} | {pct(ka_counts[ka], len(rows))} |")
    lines.extend([
        "",
        "### 2.4. 20 KU có nhiều bài nhất (đa nhãn)",
        "",
        "| KU | Số bài |",
        "|---|---:|",
    ])
    for ku, count in ku_counts.most_common(20):
        lines.append(f"| {ku} | {count:,} |")
    lines.extend(version_notes or [
        "",
        "## 3. Khác biệt chính của v4 so với bản v0 (từ điển 254 từ)",
        "",
        "- Giữ nguyên schema 8 KA/55 KU và quy ước OSINT → Human Security / Social Engineering.",
        "- Thêm luật ngữ cảnh có kiểm soát cho Implementation, Component Reverse Engineering "
        "(bảng cấu trúc binary/gadget), System Access, Cryptanalysis, Digital Forensics, "
        "Information Storage Security, System Thinking, System Control (exploit chain/stack pivot), "
        "Access Control, Data Integrity and Authentication.",
        "- Siết các luật gây dương tính giả (OSINT theo ngữ cảnh, Cryptography vs Cryptanalysis, "
        "traffic/service/cloud/admin contexts, PII, hash/JWT, download artifacts).",
        "- Cửa sổ ngữ cảnh và bộ lọc loại trừ một số từ khóa thô quá nhiễu (`cipher`, "
        "`cryptography`, `disassembler`, v.v.) để thay bằng luật có ngữ cảnh.",
        "- Tập 100 case G2 (assisted review) được dùng như tập phát triển để chẩn đoán lỗi; "
        "mọi so sánh trên 100 case G2 là in-sample, không phải kết quả chính thức.",
        "",
        "**Giới hạn:** v4 là bản phân loại dựa trên quy tắc, chưa kiểm định chính thức; "
        "không dùng để suy rộng cho toàn corpus hay kết luận xu hướng.",
    ])
    report_path = outdir / (stem + ".md")
    report_path.write_text("\n".join(lines), encoding="utf-8")
    print("rows", len(rows), "with_KU", overall["has_KU"], "unclassified", overall["unclassified"],
          "osint", osint_count)
    print("csv", csv_path)
    print("report", report_path)


if __name__ == "__main__":
    main()

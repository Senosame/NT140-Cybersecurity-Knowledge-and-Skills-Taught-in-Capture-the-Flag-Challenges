#!/usr/bin/env python3
"""V3 exploratory classifier — current official version replacing v1.

V1 and its outputs were archived outside the repository; v3 keeps the same
8 KA/55 KU schema and uses the v3 rules documented below. This remains an
UNVALIDATED exploratory screening version, not a CSEC2017 gold standard.

Changes in v3:
- OSINT (CTF skill) is mapped into Human Security / Social Engineering.
  CSEC2017 has no OSINT KU, so no 56th KU is created.
- Dictionary terms match common plural/verb variants instead of only the
  exact stored form. Matching still respects word boundaries and strips URLs.
- New conservative context rules for Connection, Organizational, Human and
  Societal Security, based on KA_KU_DEFINITIONS.md and KA_KU_REVIEW_GUIDE.md.
- The broad v1 `static_binary_inspection` rule is replaced by a narrow
  `strings` + binary-artifact rule; `grep` and generic `strings ... flag`
  no longer imply Component Reverse Engineering by themselves.
- No labels from v1/group_reviewed_cases or 50-case validation are applied.
  Output labels are automatic only; this is still an exploratory rule-based
  screening version, not a validated ground truth.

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
VERSION = "team_rules_v3_exploratory_2026-12-20"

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
    r"historical dns|geolocat\w*|osint|open.source intelligence)\b",
    re.IGNORECASE,
)
OSINT_ACTION = re.compile(
    r"\b(?:search\w*|look\w* up|investigat\w*|locat\w*|identif\w*|"
    r"discover\w*|find|found|archiv\w*|histor\w*|profile|"
    r"reverse image|tra cứu|tìm kiếm)\b",
    re.IGNORECASE,
)

# ---------------------------------------------------------------------------
# Term additions (v1's extra terms retained where they are still useful).
# Entries belonging to RULE_GATED_KAS are reference vocabulary and are NOT
# matched as raw terms (only context rules can emit those KAs); broad or
# ambiguous expressions live in V3_CONTEXT_RULES below instead.
# ---------------------------------------------------------------------------
V3_EXTRA_TERMS = {
    "Digital Forensics": (
        "PCAP", "Wireshark", "EXIF", "exiftool", "mkvextract",
        "steganography", "steganalysis", "zsteg", "memory forensics",
        "forensic investigation",
    ),
    "Component Reverse Engineering": (
        "disassemble", "disassembly", "decompiled", "decompiler",
        "Cutter", "angr", "netlist", "reverse engineer", "ghidra",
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

# ---------------------------------------------------------------------------
# Context rules. Each rule is (KU, source_name, regex). They are compiled
# with IGNORECASE | DOTALL so windows can span line breaks. Keep guardrails
# from KA_KU_REVIEW_GUIDE.md: require an action/analysis context, not just a
# tool/story mention.
# ---------------------------------------------------------------------------
V3_CONTEXT_RULES = [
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
     r"\b(?:base64|base26|base727|hex(?:adecimal)?|space.?tab|binary encoding)\b"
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
     r"\b(?:packet capture|pcap|wireshark|tcpdump|tshark|network traffic|"
     r"traffic analysis|packet analysis|flow analysis)\b[\s\S]{0,120}\b"
     r"(?:analyz\w*|inspect\w*|monitor\w*|detect\w*|filter\w*|follow\w*|"
     r"reassembl\w*|reconstruct\w*|identif\w*|investigat\w*|explain\w*|"
     r"understand\w*)\b|"
     r"\b(?:analyz\w*|inspect\w*|monitor\w*|detect\w*|filter\w*|follow\w*|"
     r"reassembl\w*|reconstruct\w*|identif\w*|investigat\w*|explain\w*|"
     r"understand\w*)\b[\s\S]{0,120}\b(?:packet capture|pcap|wireshark|"
     r"tcpdump|tshark|network traffic|traffic analysis|packet analysis|"
     r"flow analysis)\b"),
    ("Network Services", "conn_service_protocol",
     r"\b(?:dns|smtp|rpc|ldap|smb|nfs|ftp|ssh|telnet|redis|memcached|"
     r"http(?:s)?|websocket|grpc|mysql|postgres(?:ql)?)\b[\s\S]{0,100}\b"
     r"(?:service|server|protocol|banner|enumerat\w*|misconfigur\w*|"
     r"configur\w*|zone transfer|poison\w*|spoof\w*|smuggl\w*|rebind\w*|"
     r"tunnel\w*|query|record)\b|"
     r"\b(?:service enumeration|enumerat\w*|banner grab\w*|fingerprint\w*|"
     r"misconfigur\w*|configur\w*|zone transfer|request smuggling)\b"
     r"[\s\S]{0,80}\b(?:dns|smtp|rpc|ldap|smb|nfs|redis|memcached|"
     r"service|protocol)\b"),
    ("Network Implementations", "conn_protocol_mechanism",
     r"\b(?:tcp|udp|arp|icmp|ip)\b[\s\S]{0,90}\b(?:handshake|sequence|"
     r"replay|spoof\w*|poison\w*|forward\w*|fragment\w*|port knock\w*|"
     r"syn|ack|rst|window|state\w*|implementation)\b|"
     r"\b(?:port knocking|syn sequence|arp spoofing|arp poisoning|"
     r"packet forwarding|ip fragmentation|tcp handshake)\b"),
    ("Distributed Systems Architecture", "conn_distributed_cloud",
     r"\b(?:cloud computing|cloud service|aws|azure|gcp|google cloud|vpc|"
     r"microservices?|service mesh|kubernetes|container orchestration|"
     r"serverless|lambda|s3 bucket|hypervisor|distributed system|"
     r"distributed architecture|consensus algorithm)\b[\s\S]{0,120}\b"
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
     r"disable\w*|deploy\w*)\b[\s\S]{0,100}\b(?:server|service|system|"
     r"container|host|database|cloud|firewall|ssh|web server)\b|"
     r"\b(?:server|service|system|container|host|database|cloud|firewall|"
     r"ssh|web server)\b[\s\S]{0,100}\b(?:harden\w*|patch\w*|configur\w*|"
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
     r"multi-factor authentication|multifactor authentication|mfa|"
     r"two-factor authentication|2fa|biometric authentication|single sign-on|"
     r"sso|oauth|saml|account recovery|password reset|account takeover)\b"),
    ("Personal Data Privacy and Security", "human_personal_data_context",
     r"\b(?:personally identifiable information|pii|personal data|"
     r"personal information|identity theft|digital footprint|data subject)\b"
     r"[\s\S]{0,110}\b(?:protect\w*|leak\w*|expos\w*|collect\w*|share\w*|"
     r"track\w*|privacy|security|sensitiv\w*|risk\w*|breach\w*|expos\w*)\b|"
     r"\b(?:protect\w*|leak\w*|expos\w*|collect\w*|share\w*|track\w*|breach\w*)\b"
     r"[\s\S]{0,110}\b(?:personally identifiable information|pii|personal data|"
     r"personal information|identity theft|digital footprint|data subject)\b"),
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
            raise ValueError("unknown KU in V3_EXTRA_TERMS: " + ku_name)
        for term in terms:
            entries.append((ku_name, term))
    unknown = {ku for ku, _ in entries if ku not in ku_to_ka}
    if unknown:
        raise ValueError("unknown KU in dictionary/terms: " + ", ".join(sorted(unknown)))
    # Raw term matches are ignored for the gated KAs; only V3_CONTEXT_RULES
    # can emit labels for Connection/Organizational/Societal Security.
    entries = [
        (ku, term) for ku, term in entries
        if ku_to_ka[ku] not in RULE_GATED_KAS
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


def compile_rules():
    compiled = []
    valid_ku = {"Data Security", "Software Security", "Component Security",
                "Connection Security", "System Security", "Human Security",
                "Organizational Security", "Societal Security"}
    # collect valid KUs from the dictionary later via caller? Rules only use
    # KU names; validate against dictionary inside classify_run.
    for ku, source, pattern in V3_CONTEXT_RULES:
        compiled.append((ku, source, re.compile(pattern, re.IGNORECASE | re.DOTALL)))
    return compiled


def classify_text(text, trie, max_depth, rules):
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
    osint_signal = bool(OSINT.search(clean) and OSINT_ACTION.search(clean))
    if osint_signal:
        # OSINT is folded into Human Security / Social Engineering in v3.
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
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
    trie, ku_to_ka, max_depth, unique_terms = compile_term_matcher(dictionary, V3_EXTRA_TERMS)
    rules = compile_rules()
    # validate rule KU names
    for ku, source, _ in rules:
        if ku not in ku_to_ka:
            raise ValueError("unknown KU in V3_CONTEXT_RULES: " + ku)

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
        hits, osint_signal = classify_text(cleaned, trie, max_depth, rules)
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

    stem = ("classified_all_v3_exploratory" if args.mode == "new"
            else "classified_old_v3_exploratory")
    csv_path = outdir / (stem + ".csv")
    with csv_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    def pct(a, b):
        return f"{a / b * 100:.2f}%" if b else "0.00%"

    lines = [
        f"# Phân loại v3 thăm dò trên tập {args.mode} ({len(rows):,} bài)",
        "",
        "**Kết quả thăm dò CHƯA KIỂM ĐỊNH CHÍNH THỨC — v3 thay thế v1 làm phiên bản hiện hành, "
        "nhưng không phải kết quả chính thức/ground truth và không dùng để kết luận xu hướng.**",
        "",
        f"- Phiên bản: `{VERSION}`",
        f"- Từ điển nền: `keywords_team_pilot_v0.json` (SHA-256 "
        f"`{hashlib.sha256(BASE_DICTIONARY.read_bytes()).hexdigest()}`) + `V3_EXTRA_TERMS`",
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
        f"| Có ≥1 KU v3 | {overall['has_KU']:,} | {pct(overall['has_KU'], len(rows))} |",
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
    lines.extend([
        "",
        "## 3. Thay đổi v3 so với v1 (v1 đã được lưu trữ ngoài repo)",
        "",
        "- OSINT → Human Security / Social Engineering; không còn là lớp `CTF_skill` riêng trong script này.",
        "- Matching từ điển có biến thể số nhiều/động từ (ví dụ `network service` khớp `network services`).",
        "- Thêm luật ngữ cảnh cho Connection, Organizational, Human, Societal Security.",
        "- **Connection, Organizational và Societal Security chỉ được gán qua luật ngữ cảnh** (không gán từ từ khóa đơn lẻ/đoạn mô tả); các từ khóa tương ứng bị bỏ qua ở bước khớp từ điển.",
        "- Bỏ `static_binary_inspection` cũ; chỉ dùng `strings` khi gần artifact nhị phân và giữ các công cụ/hành động RE rõ ràng; bỏ `grep` khỏi rule CRE.",
        "- Không áp dụng 17 nhãn `group_reviewed` của tập 2021–2026; tất cả dòng là tự động.",
        "",
        "**Giới hạn:** v3 vẫn là bộ quy tắc thăm dò chưa kiểm định chính thức; kết quả phụ thuộc "
        "từ điển/quy tắc nhóm tự xây và chỉ nên dùng như gợi ý có ghi rõ giới hạn.",
        "",
    ])
    report_path = outdir / (stem + ".md")
    report_path.write_text("\n".join(lines), encoding="utf-8")
    print("rows", len(rows), "with_KU", overall["has_KU"], "unclassified", overall["unclassified"],
          "osint", osint_count)
    print("csv", csv_path)
    print("report", report_path)


if __name__ == "__main__":
    main()

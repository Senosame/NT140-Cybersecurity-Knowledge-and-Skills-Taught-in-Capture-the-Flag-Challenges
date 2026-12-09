#!/usr/bin/env python3
"""Build an ORIGINAL, small, review-required CSEC2017-aligned pilot dictionary.

This is NOT the unpublished keyword set used by Švábenský et al.
KA/KU order follows dataset/src/writeup_analyzer.py (lines 35–59).
Candidate terms were curated from CSEC2017 chapter 4 and CTF usage;
group reviewers must check ambiguity and coverage before research claims.
"""

import json
from pathlib import Path

from prepare_analyzer import EXPECTED_KU_COUNTS, KA_NAMES, validate_keywords


ROOT = Path(__file__).resolve().parent
TARGET = ROOT / "keywords_team_pilot_v0.json"
SOURCE = "https://cybered.hosting.acm.org/wp-content/uploads/2018/02/newcover_csec2017.pdf"

# KU name, then deliberately specific English terms/phrases. Generic words
# like "class", "log", "payload", "security", and "attack" alone are omitted.
LEXICON = (
    (
        ("Cryptography", "cipher", "cryptography", "AES", "RSA", "Diffie-Hellman", "elliptic curve", "encryption", "decrypt"),
        ("Digital Forensics", "digital forensics", "file carving", "memory dump", "Volatility", "disk image", "forensic artifact"),
        ("Data Integrity and Authentication", "HMAC", "digital signature", "password hash", "authentication token", "bcrypt", "hash collision"),
        ("Access Control", "access control list", "RBAC", "ABAC", "discretionary access control", "authorization bypass"),
        ("Secure Communication Protocols", "TLS handshake", "SSL certificate", "IPsec", "secure communication protocol", "certificate authority"),
        ("Cryptanalysis", "cryptanalysis", "frequency analysis", "chosen plaintext", "padding oracle", "lattice attack", "Wiener attack"),
        ("Data Privacy", "data anonymization", "privacy preserving", "data privacy", "personal data leakage"),
        ("Information Storage Security", "disk encryption", "database encryption", "secure deletion", "data masking", "encrypted storage"),
    ),
    (
        ("Fundamental Principles", "least privilege", "fail-safe defaults", "complete mediation", "separation of duties", "defense in depth"),
        ("Design", "secure design", "threat modeling", "security requirements", "trust boundary", "secure architecture"),
        ("Implementation", "buffer overflow", "SQL injection", "cross-site scripting", "command injection", "integer overflow", "use after free", "input validation"),
        ("Analysis and Testing", "static analysis", "dynamic analysis", "fuzzing", "unit test", "integration test", "SAST"),
        ("Deployment and Maintenance", "security patch", "vulnerability patch", "secure configuration", "patch management", "DevSecOps"),
        ("Documentation", "security documentation", "installation guide", "security manual", "assurance documentation"),
        ("Ethics", "responsible disclosure", "ethical hacking", "software ethics", "coordinated disclosure"),
    ),
    (
        ("Component Design", "hardware trojan", "secure component design", "physical unclonable function", "anti tamper", "hardware side channel"),
        ("Component Procurement", "supply chain attack", "supplier vetting", "component supply chain", "split manufacturing"),
        ("Component Testing", "component testing", "hardware fuzzing", "security unit testing", "component verification"),
        ("Component Reverse Engineering", "reverse engineering", "decompile", "disassembler", "Ghidra", "IDA Pro", "binary analysis"),
    ),
    (
        ("Physical Media", "coaxial cable", "fiber optic", "wireless signal", "radio frequency", "physical medium"),
        ("Physical Interfaces and Connectors", "RJ45 connector", "physical connector", "serial connector", "USB connector"),
        ("Hardware Architecture", "PCI express", "hardware architecture", "motherboard", "firmware interface"),
        ("Distributed Systems Architecture", "distributed systems", "cloud computing", "microservices", "hypervisor", "web architecture"),
        ("Network Architecture", "network topology", "OSI model", "routing protocol", "spanning tree protocol"),
        ("Network Implementations", "TCP/IP", "ARP spoofing", "packet forwarding", "network protocol implementation"),
        ("Network Services", "DNS server", "SMTP server", "remote procedure call", "client server", "network service"),
        ("Network Defense", "intrusion detection", "firewall", "packet capture", "network hardening", "honeypot", "network traffic analysis"),
    ),
    (
        ("System Thinking", "system threat model", "system trust boundary", "system lifecycle", "system-level risk"),
        ("System Management", "system configuration", "system administration policy", "system monitoring", "vulnerability lifecycle"),
        ("System Access", "single sign-on", "login bypass", "user authentication", "privilege escalation"),
        ("System Control", "penetration testing", "ASLR", "ransomware", "malware", "exploit chain", "intrusion prevention"),
        ("System Retirement", "decommissioning", "media sanitization", "system retirement", "secure disposal"),
        ("System Testing", "system testing", "formal verification", "system security test", "validation testing"),
        ("Common Systems Architecture", "industrial control system", "SCADA", "Internet of Things", "embedded system", "virtual machine"),
    ),
    (
        ("Identity Management", "identity management", "biometric authentication", "identity provider", "multifactor authentication", "IAM"),
        ("Social Engineering", "phishing", "spear phishing", "vishing", "pretexting", "impersonation attack"),
        ("Personal Compliance with Cybersecurity Rules/Policy/Ethical Norms", "user misconduct", "policy compliance", "acceptable use policy", "user misbehavior"),
        ("Awareness and Understanding", "security awareness training", "cyber hygiene", "end user education", "risk perception"),
        ("Social and Behavioral Privacy", "social media privacy", "online disclosure", "social privacy", "privacy behavior"),
        ("Personal Data Privacy and Security", "personally identifiable information", "personal data protection", "identity theft", "digital footprint"),
        ("Usable Security and Privacy", "usable security", "privacy usability", "security user experience", "usability testing"),
    ),
    (
        ("Risk Management", "risk assessment", "risk register", "risk mitigation", "residual risk"),
        ("Security Governance and Policy", "security governance", "information security policy", "regulatory compliance", "security policy development"),
        ("Analytical Tools", "security information and event management", "SIEM", "threat intelligence", "security analytics"),
        ("Systems Administration", "server hardening", "system administration", "cloud administration", "configuration management"),
        ("Cybersecurity Planning", "cybersecurity strategy", "security planning", "security roadmap", "cybersecurity plan"),
        ("Business Continuity, Disaster Recovery, and Incident Management", "disaster recovery", "incident response", "business continuity", "incident handling", "backup recovery"),
        ("Security Program Management", "security program management", "security program budget", "security program metrics"),
        ("Personnel Security", "background check", "security clearance", "insider threat", "security personnel training"),
        ("Security Operations", "security operations center", "SOC analyst", "security operations", "incident triage"),
    ),
    (
        ("Cybercrime", "cybercrime", "cybercriminal", "dark web marketplace", "cyber fraud"),
        ("Cyber Law", "cyber law", "digital millennium copyright act", "computer fraud and abuse act", "cyber legislation"),
        ("Cyber Ethics", "cyber ethics", "ethical responsibility", "professional code of ethics", "ethical dilemma"),
        ("Cyber Policy", "national cybersecurity policy", "international cyber policy", "cyber diplomacy", "cybersecurity regulation"),
        ("Privacy", "privacy rights", "data protection regulation", "surveillance law", "privacy legislation"),
    ),
)


def build():
    if len(LEXICON) != 8:
        raise ValueError("expected 8 KAs")
    if tuple(map(len, LEXICON)) != EXPECTED_KU_COUNTS:
        raise ValueError("incorrect KU counts or order")
    seen = set()
    result = []
    for name, units in zip(KA_NAMES, LEXICON):
        unit_records = []
        for unit, *terms in units:
            if not terms:
                raise ValueError("empty terms: " + unit)
            for term in terms:
                folded = term.casefold()
                if folded in seen:
                    raise ValueError("duplicate term across units: " + term)
                seen.add(folded)
            unit_records.append({"name": unit, "topics": [{
                "name": "Pilot terms (group review required)",
                "keywords": terms,
            }]})
        result.append({"name": name, "Knowledge Units": unit_records})
    return result


def main():
    data = build()
    content = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    if TARGET.exists() and TARGET.read_text(encoding="utf-8") != content:
        raise ValueError("refusing to overwrite edited pilot dictionary")
    TARGET.write_text(content, encoding="utf-8")
    total = validate_keywords(TARGET)
    print("Pilot dictionary:", TARGET, "8 KAs, 55 KUs,", total,
          "unique terms; SOURCE:", SOURCE)


if __name__ == "__main__":
    main()

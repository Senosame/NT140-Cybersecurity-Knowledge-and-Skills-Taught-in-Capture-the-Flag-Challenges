# -*- coding: utf-8 -*-
"""Phân loại writeup vô nghĩa trong corpus tái hiện (mục 4, bao_cao_tai_hien.md).

Cách chạy (từ thư mục gốc project hoặc bất kỳ đâu):
    python -B -X utf8 demo/dataset/src/classify_short_writeups.py
    python -B -X utf8 demo/dataset/src/classify_short_writeups.py --list
    python -B -X utf8 demo/dataset/src/classify_short_writeups.py --sample 25

Tiêu chuẩn "vô nghĩa":
  Bỏ dòng canary CTFtime và mọi URL, gọi phần còn lại là R.
  Một writeup là vô nghĩa nếu R thỏa một trong:
    N1. rỗng;
    N2. là trang lỗi / thông báo giữ chỗ của CTFtime (R <= 300 ký tự);
    N3. không có dấu hiệu kỹ thuật nào và có <= 3 "từ nội dung";
    N4. chỉ là câu chỉ dẫn tới link/video/blog, không dấu hiệu kỹ thuật, <= 6 từ nội dung.
  "Từ nội dung" = từ >= 3 ký tự, không nằm trong danh sách nhãn/ngôn ngữ/credit.
  "Dấu hiệu kỹ thuật" = code fence, 0x..., flag{...}, lời gọi hàm, snake_case,
  tham số dòng lệnh, đuôi tệp, IP/domain/đường dẫn, hoặc tên công cụ/khái niệm
  trong TOOLS.
  Vùng xám C (không tính vô nghĩa): không dấu hiệu kỹ thuật, <= 12 từ nội dung,
  R <= 250 ký tự.
"""
import argparse
import collections
import random
import re
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
WRITEUPS_DIR = DATA_DIR / "writeups"
URLS_ONLY_DIR = DATA_DIR.parent / "data_urls_only" / "writeups"
CANARY = "if you see string ctftimecanary"

# Từ chỉ dẫn / nhãn / tên ngôn ngữ / credit: không mang thông tin chủ đề.
STOP = set("""
writeup writeups write up link links here video youtube watch check out original author authors
english korean russian french japanese chinese persian indonesian portuguese vietnamese mongolia spanish german italian
version lang language only note sorry please thanks watching thank read view visit follow click more details
full located at on in by the a an and or for to of my our team this that is are was were be been
discord channel telegram blog post page webpage website site www com http https url
challenge chall task point points pts score solved solve
good luck have fun enjoy hope you like it love
see href continue reading external official organizer organizers organisators
text part parts one two three first second third new old
translated translation google translate
canary ctftime ctftimecanary
misc pwn web crypto forensics rev reverse stego osint ppc
made written created published posted
archive mirror cached
img image png jpg gif screenshot screenshots
en ru jp cn kr pt br fr de es id fa
italian polish turkish arabic hebrew thai hindi
by from with about into over after before
also just very really quite pretty some any all
this write these those it its
solved contact email protected like share subscribe thank
""".split())

# Tên công cụ / khái niệm kỹ thuật: nếu xuất hiện thì KHÔNG coi là vô nghĩa.
TOOLS = set("""
angr z3 gdb pwntools pwntool ida ghidra radare radare2 r2 rizin binaryninja objdump ltrace strace
sqlmap burp burpsuite nmap wireshark tshark binwalk steghide exiftool foremost volatility autopsy
john hashcat hydra aircrack tcpdump netcat socat curl wget python python2 python3 java php nodejs ruby perl
bash sh powershell cmd linux windows ubuntu kali wine docker git github gitlab
mplab proteus multisim keil matlab arduino
rsa aes des md5 sha sha1 sha256 xor base64 base32 base85 hex ascii utf8 rot13 vigenere caesar
diffie hellman elliptic curve ecc
sqli xss ssrf lfi rfi rce csrf xxe ssti idor traversal
rop ret2libc ret2plt ret2text shellcode buffer overflow format string heap stack uaf canary pie aslr dep seccomp
syscall libc glibc malloc free chunk tcache fastbin
elf pe macho dex apk jar class pyc wasm
pcap pcapng pcap dns tcp udp icmp smb ftp smtp
steganography stego lsb exif metadata spectrogram audio
crypto cryptanalysis cipher plaintext ciphertext encryption decryption
bruteforce bruteforcing brute rainbow
forensics forensic memory disk registry amcache prefetch shimcache mft
osint geolocation whois
reversing reverse decompile disassemble decompiler disassembler
exploit payload bypass injection privilege escalation privesc
cobol assembly assembler
""".split())

TECH_RE = re.compile(
    r"```"
    r"|0x[0-9a-fA-F]{2,}"
    r"|\b[A-Za-z0-9_]{2,}\{[^}\n]{3,}\}"
    r"|[A-Za-z_][A-Za-z0-9_]*\([^)\n]*\)"
    r"|[A-Za-z][A-Za-z0-9]*_[A-Za-z0-9_]+"
    r"|--?[A-Za-z]{2,}"
    r"|\.(?:py|php|pl|rb|sh|exe|elf|pcap|pcapng|jpg|jpeg|png|gif|zip|tar|gz|txt|bin|so|dll|apk|class|jar|wasm|html|js|json|xml|csv|pdf|docx|xlsx|c|go|rs|java)\b"
    r"|\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b"
    r"|\b[a-zA-Z0-9.-]+\.(?:com|net|org|io|ru|vn|me|tf|xyz|dev)\b"
    r"|/[A-Za-z0-9_.-]+/"
)

ERR_RE = re.compile(
    r"performing maintenance|logdown|access denied|enable javascript|javascript is disabled"
    r"|checking your browser|just a moment|account (?:has been )?suspended"
    r"|domain (?:is )?for sale|this page (?:does not|could not) exist"
    r"|internal server error|service unavailable|bad gateway|gateway timeout"
    r"|please, do not write just a link|you must be logged in|no captcha required for preview",
    re.I,
)

POINTER_RE = re.compile(
    r"\b(?:link|links|url|here|video|youtube|original|webpage|blog|telegram|discord|channel|click|visit|follow)\b",
    re.I,
)

TAG_RE = re.compile(
    r"</?(?:span|p|br|div|h[1-6]|b|i|strong|em|ul|li|a|img|table|tr|td)\b[^>]*>", re.I
)


def residual(path):
    """Bỏ dòng canary và URL, chuẩn hóa khoảng trắng."""
    text = path.read_text(encoding="utf-8", errors="replace")
    text = "\n".join(line for line in text.splitlines() if CANARY not in line)
    text = re.sub(r"!?\[([^\]\n]*)\]\(\s*\)", r"\1", text)
    text = re.sub(r"https?://\S+", "", text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    text = TAG_RE.sub("", text)
    return re.sub(r"\s+", " ", text).strip()


def content_tokens(body):
    tokens = re.findall(r"[^\W\d_][\w'\-]{2,}", body.lower())
    return [t for t in tokens if t not in STOP]


def has_tool(body):
    return any(word in TOOLS for word in re.findall(r"[a-z0-9]+", body.lower()))


def classify(body):
    if len(body) == 0:
        return "N1_rong"
    if len(body) <= 300 and ERR_RE.search(body):
        return "N2_trang_loi"
    tokens = content_tokens(body)
    technical = bool(TECH_RE.search(body)) or has_tool(body)
    if not technical and len(tokens) <= 3:
        return "N3_nhan"
    if not technical and POINTER_RE.search(body) and len(tokens) <= 6:
        return "N4_chi_dan"
    if not technical and len(tokens) <= 12 and len(body) <= 250:
        return "C_vung_xam"
    return "D_co_noi_dung"


GROUPS = ["N1_rong", "N2_trang_loi", "N3_nhan", "N4_chi_dan", "C_vung_xam", "D_co_noi_dung"]
MEANINGLESS = {"N1_rong", "N2_trang_loi", "N3_nhan", "N4_chi_dan"}


def main():
    parser = argparse.ArgumentParser(description="Phân loại writeup vô nghĩa trong corpus.")
    parser.add_argument("--list", action="store_true", help="In đường dẫn các bài vô nghĩa (mỗi dòng một đường dẫn).")
    parser.add_argument("--sample", type=int, default=0, metavar="N", help="In N mẫu ngẫu nhiên cho mỗi nhóm để kiểm tra tay.")
    parser.add_argument("--seed", type=int, default=2026, help="Seed cho --sample.")
    args = parser.parse_args()

    files = sorted(p for p in WRITEUPS_DIR.rglob("*.txt") if p.is_file())
    rows = []
    for path in files:
        body = residual(path)
        rows.append((classify(body), path.stat().st_size, body, path))

    if args.list:
        for cls, _, body, path in rows:
            if cls in MEANINGLESS:
                print(path.relative_to(WRITEUPS_DIR).as_posix())
        return

    print("Tổng số writeup:", len(rows))
    for title, subset in (
        ("Toàn bộ corpus", rows),
        ("Các tệp <= 1 KB", [r for r in rows if r[1] <= 1024]),
    ):
        counts = collections.Counter(r[0] for r in subset)
        print("\n=== %s (%d) ===" % (title, len(subset)))
        for name in GROUPS:
            print("  %-16s %6d" % (name, counts[name]))
        total_bad = sum(counts[n] for n in MEANINGLESS)
        print("  %-16s %6d (%.2f%%)" % ("Tổng vô nghĩa", total_bad, 100.0 * total_bad / len(subset)))

    bad = [r for r in rows if r[0] in MEANINGLESS]
    # Nguồn gốc của các bài vô nghĩa (nếu có cây data_urls_only).
    if URLS_ONLY_DIR.exists():
        hosts = collections.Counter()
        for _, _, _, path in bad:
            src = URLS_ONLY_DIR / path.relative_to(WRITEUPS_DIR)
            url = src.read_text(encoding="utf-8", errors="replace").strip() if src.exists() else ""
            hosts[url.split("/")[2] if "://" in url else "?"] += 1
        print("\nNguồn của các bài vô nghĩa:", dict(hosts.most_common(5)))

    if args.sample:
        rng = random.Random(args.seed)
        for name in GROUPS[:5]:
            subset = [r for r in rows if r[0] == name]
            if not subset:
                continue
            print("\n===== %s (n=%d) — %d mẫu =====" % (name, len(subset), min(args.sample, len(subset))))
            for _, size, body, path in rng.sample(subset, min(args.sample, len(subset))):
                rel = path.relative_to(WRITEUPS_DIR).as_posix()
                print("  [%5dB] %s :: %r" % (size, rel, body[:140]))


if __name__ == "__main__":
    main()

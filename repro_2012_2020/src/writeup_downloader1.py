"""Download writeup text, preserving year/format/filename for the original analyzer.

Python 3.7+, standard library only. Paths default to Path.cwd() / 'dataset'.
Examples from demo/:
    python -B dataset/src/writeup_downloader1.py --years 2020 --limit 5 --dry-run
    python -B dataset/src/writeup_downloader1.py --years 2020 --limit 5

Run the same script from another working directory to use that directory's
dataset/ tree. Blogs are supported by default; --external-policy github limits
followed references to GitHub. PDF and unrecognized HTML layouts are logged as
failures. Remote content is treated only as text.
Failed URLs are appended to failed_urls.txt beside this script and skipped on
later runs. Remove a URL's rows from that file to allow another attempt.
"""

import argparse
import csv
import hashlib
import json
import os
import re
import socket
import sys
import tempfile
import time
import uuid
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin, urlsplit
from urllib.request import Request, urlopen


MAX_BYTES = 10 * 1024 * 1024
FORMATS = ("Jeopardy", "Attack-Defense")
SKIP_TAGS = {"script", "style", "nav", "header", "footer", "form", "noscript", "svg"}
BLOCK_TAGS = {"p", "div", "pre", "li", "h1", "h2", "h3", "h4", "br", "tr", "section"}
VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}


class DownloadError(Exception):
    """A recoverable failure for one source file."""


class PreviouslyFailedURL(DownloadError):
    """A URL skipped because it is in the persistent failure list."""


class Node:
    def __init__(self, tag, attrs=()):
        self.tag = tag
        # HTMLParser uses None for attributes without a value, e.g. <div class>.
        self.attrs = {name: value if value is not None else "" for name, value in attrs}
        self.children = []

    def walk(self):
        yield self
        for child in self.children:
            if isinstance(child, Node):
                yield from child.walk()

    def text(self):
        if self.tag in SKIP_TAGS:
            return ""
        parts = [child.text() if isinstance(child, Node) else child for child in self.children]
        result = "".join(parts)
        if self.tag in BLOCK_TAGS:
            return "\n" + result + "\n"
        return result


class PageParser(HTMLParser):
    def __init__(self, html):
        super().__init__(convert_charrefs=True)
        self.root = Node("document")
        self.stack = [self.root]
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs)
        self.stack[-1].children.append(node)
        if tag not in VOID_TAGS:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.stack[-1].children.append(Node(tag, attrs))

    def handle_endtag(self, tag):
        for index in range(len(self.stack) - 1, 0, -1):
            if self.stack[index].tag == tag:
                del self.stack[index:]
                break

    def handle_data(self, data):
        self.stack[-1].children.append(data)


def clean_text(text):
    # Preserve line breaks and code indentation, while removing URL destinations.
    text = re.sub(r"!?\[([^\]\n]*)\]\(https?://[^\s)]*\)", r"\1", text)
    text = re.sub(r"https?://[^\s<>]+", "", text)
    text = text.replace("\r\n", "\n").replace("\r", "\n").replace("\xa0", " ")
    text = "\n".join(line.rstrip() for line in text.splitlines())
    return re.sub(r"\n[ \t]*\n(?:[ \t]*\n)+", "\n\n", text).strip()


def links_in(node, base_url):
    links = []
    for item in node.walk():
        if item.tag == "a" and item.attrs.get("href"):
            url = urljoin(base_url, item.attrs["href"])
            if urlsplit(url).scheme in ("http", "https") and url not in links:
                links.append(url)
    return links


def github_url(url):
    parts = urlsplit(url)
    if parts.hostname in ("github.com", "www.github.com"):
        path = parts.path.split("/")
        if len(path) >= 6 and path[3] == "blob":
            # Includes the ref and full file path; raw.githubusercontent.com resolves it.
            return "https://raw.githubusercontent.com/" + "/".join(path[1:3] + path[4:])
    return url


def is_github(url):
    return urlsplit(url).hostname in ("github.com", "www.github.com", "raw.githubusercontent.com", "gist.github.com", "gist.githubusercontent.com")


def article_text(root, github=False):
    candidates = []
    for node in root.walk():
        classes = set(node.attrs.get("class", "").split())
        identity = node.attrs.get("id", "")
        if github:
            selected = "markdown-body" in classes or identity == "readme"
        else:
            selected = node.tag in ("article", "main") or bool(classes.intersection({
                "post-content", "entry-content", "post-body", "article-content", "markdown-body"
            })) or identity in ("post-content", "entry-content", "article-content")
        if selected:
            candidates.append(clean_text(node.text()))
    if not candidates:
        raise DownloadError("HTML article region not recognized; page not saved")
    return max(candidates, key=len)


def parse_document(html, url):
    root = PageParser(html).root
    title = " ".join(node.text() for node in root.walk() if node.tag == "title").lower()
    if any(message in title for message in ("just a moment", "access denied", "verify you are human", "attention required")):
        raise DownloadError("Access challenge or blocked page; no bypass attempted")
    if urlsplit(url).hostname in ("ctftime.org", "www.ctftime.org"):
        region = next((node for node in root.walk() if node.attrs.get("id") == "id_description"), None)
        if region is None:
            raise DownloadError("CTFtime id_description region not found")
        originals = []
        for node in root.walk():
            if node.tag == "a" and "original writeup" in node.text().lower():
                originals.extend(links_in(node, url))
        # Explicit Original writeup links take precedence over links mentioned
        # incidentally inside a complete solution.
        links = list(dict.fromkeys(originals if originals else links_in(region, url)))
        external = [link for link in links if urlsplit(link).hostname not in ("ctftime.org", "www.ctftime.org")]
        text = clean_text(region.text())
        # Short referral notices are not the actual writeup.
        pointer = external and len(text.split()) < 40 and bool(re.search(
            r"(?i)(write.?up.{0,30}(published|available|here|https)|original write.?up|read (more|the|full)|see (the |my |our )?write.?up|published at|full (solution|write.?up))", text
        ))
        if pointer:
            text = ""
        return text, external
    return article_text(root, github=is_github(url)), []


class Fetcher:
    def __init__(self, delay, timeout, retries, on_failure=None, failed_urls=None):
        self.delay = delay
        self.timeout = timeout
        self.retries = retries
        self.last_request = 0.0
        self.on_failure = on_failure
        self.failed_urls = set(failed_urls or ())
        self.failed_urls.update(github_url(url) for url in list(self.failed_urls))

    def get(self, url):
        if url in self.failed_urls or github_url(url) in self.failed_urls:
            raise PreviouslyFailedURL("Skipped previously failed URL: " + url)
        try:
            return self._get(url)
        except (DownloadError, ValueError) as error:
            if self.on_failure is not None:
                self.on_failure(url, str(error))
            raise DownloadError(str(error)) from error

    def _get(self, url):
        if urlsplit(url).scheme not in ("http", "https"):
            raise DownloadError("Only HTTP/HTTPS URLs are supported")
        request = Request(github_url(url), headers={
            "User-Agent": "CTF-Writeup-Research-Downloader/1.0",
            "Accept": "text/html,text/plain,text/markdown;q=0.9,*/*;q=0.1",
        })
        for attempt in range(self.retries + 1):
            wait = self.delay - (time.monotonic() - self.last_request)
            if wait > 0:
                time.sleep(wait)
            self.last_request = time.monotonic()
            try:
                with urlopen(request, timeout=self.timeout) as response:
                    body = response.read(MAX_BYTES + 1)
                    if len(body) > MAX_BYTES:
                        raise DownloadError("Response exceeds 10 MiB")
                    kind = response.headers.get_content_type()
                    if body.startswith(b"%PDF") or kind == "application/pdf":
                        raise DownloadError("PDF requires a separate extractor")
                    if not (kind.startswith("text/") or kind in ("application/xhtml+xml", "application/octet-stream")):
                        raise DownloadError("Unsupported content type: " + kind)
                    if b"\x00" in body:
                        raise DownloadError("Binary response")
                    encoding = response.headers.get_content_charset() or "utf-8"
                    try:
                        text = body.decode(encoding)
                    except (UnicodeDecodeError, LookupError):
                        text = body.decode("utf-8", errors="replace")
                    final_url = response.geturl()
                    if kind in ("text/html", "application/xhtml+xml") or re.search(r"(?i)<(?:!doctype html|html)[\s>]", text[:500]):
                        text, links = parse_document(text, final_url)
                    else:
                        text, links = clean_text(text), []
                    return {"text": text, "url": final_url, "links": links}
            except HTTPError as error:
                retry = error.code == 429 or 500 <= error.code < 600
                retry_after = error.headers.get("Retry-After", "") if error.headers else ""
                error.close()
                message = "HTTP {} for {}".format(error.code, url)
                if not retry or attempt == self.retries:
                    raise DownloadError(message)
                pause = min(float(retry_after), 120) if retry_after.isdigit() else 2 ** attempt
            except (URLError, socket.timeout, TimeoutError, OSError) as error:
                if attempt == self.retries:
                    raise DownloadError("Request failed for {}: {}".format(url, error))
                pause = 2 ** attempt
            time.sleep(pause)
        raise DownloadError("Request exhausted retries")


def load_keywords(path):
    if not path.is_file():
        return []
    with path.open(encoding="utf-8-sig") as file:
        data = json.load(file)
    keywords = []
    for area in data:
        for unit in area["Knowledge Units"]:
            for topic in unit["topics"]:
                for word in topic["keywords"]:
                    if not isinstance(word, str) or not word:
                        raise ValueError("Keywords must be nonempty strings")
                    re.compile(word.lower())
                    keywords.append(word)
    return keywords


def keyword_score(text, keywords):
    # Same substring/abbreviation rules as the public analyzer, without scipy imports.
    text = text.lower()
    total = 0
    for word in keywords:
        if word.lower() not in text:
            continue
        abbreviation = any(letter.isupper() for letter in word) and len(word) < 5
        for match in re.finditer(word.lower(), text):
            start = match.start()
            end = start + len(word)
            if not abbreviation or ((start == 0 or not text[start - 1].isalpha()) and (end == len(text) or not text[end].isalpha())):
                total += 1
    return total


def collect_writeup(urls, fetcher, keywords, external_policy):
    candidates = []
    errors = []
    visited = set()
    skipped_previous = False
    new_failure = False
    for url in urls:
        if url in visited:
            continue
        visited.add(url)
        try:
            page = fetcher.get(url)
        except PreviouslyFailedURL as error:
            skipped_previous = True
            errors.append(str(error))
            continue
        except DownloadError as error:
            new_failure = True
            errors.append(str(error))
            continue
        if len(page["text"]) >= 2:
            candidates.append(page)
        # Only follow writeup references extracted from CTFtime, never arbitrary
        # links in a blog/GitHub article (dependencies, exploit targets, etc.).
        for linked_url in page["links"][:8]:
            if linked_url in visited or external_policy == "none":
                continue
            if external_policy == "github" and not is_github(linked_url):
                continue
            visited.add(linked_url)
            try:
                linked = fetcher.get(linked_url)
                if keywords and is_github(linked_url) and keyword_score(linked["text"], keywords) == 0:
                    errors.append("GitHub reference has no keyword match: " + linked_url)
                    continue
                if len(linked["text"]) >= 2:
                    candidates.append(linked)
            except PreviouslyFailedURL as error:
                skipped_previous = True
                errors.append(str(error))
            except DownloadError as error:
                new_failure = True
                errors.append(str(error))
    if not candidates:
        if skipped_previous and not new_failure:
            raise PreviouslyFailedURL("No text available after skipping previously failed URLs. " + " | ".join(errors))
        raise DownloadError("No usable writeup text. " + " | ".join(errors))
    for page in candidates:
        page["keyword_matches"] = keyword_score(page["text"], keywords)
    # Prefer most keyword matches, then most text. Without keywords use length.
    selected = max(candidates, key=lambda page: (page["keyword_matches"], len(page["text"])))
    return selected, errors


def save_text(path, text, overwrite):
    path.parent.mkdir(parents=True, exist_ok=True)
    # Stage outside writeups/ so the analyzer cannot consume a partial text file.
    staging = path.parents[2].parent / ".writeup-download-staging"
    staging.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix="writeup-", suffix=".tmp", dir=str(staging))
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as file:
            file.write(text + "\n")
            file.flush()
            os.fsync(file.fileno())
        if overwrite:
            os.replace(temporary, str(path))
        else:
            # An exclusive hard-link publish prevents overwriting a concurrent run.
            os.link(temporary, str(path))
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def read_urls(path):
    text = path.read_text(encoding="utf-8-sig")
    return list(dict.fromkeys(url.rstrip(".,;)") for url in re.findall(r"https?://[^\s<>\"']+", text)))


def read_failed_records(text):
    """Read the current TSV format and legacy one-URL-per-line lists."""
    records = set()
    for row in csv.reader(text.splitlines(), delimiter="\t"):
        if not row or not any(field.strip() for field in row):
            continue
        if row == ["year", "ctf_type", "writeup_id", "url"]:
            continue
        if len(row) == 1:
            row = ["", "", "", row[0]]
        if len(row) != 4 or urlsplit(row[3].strip()).scheme not in ("http", "https"):
            raise ValueError("Invalid failed_urls.txt row: " + repr(row))
        records.add(tuple(field.strip() for field in row))
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--source", type=Path, default=Path("dataset/data_urls_only/writeups"))
    parser.add_argument("--output", type=Path, default=Path("dataset/data/writeups"))
    parser.add_argument("--keywords", type=Path, default=Path("dataset/data/keywords.json"))
    parser.add_argument("--years", type=int, nargs="+", help="Only these years; default: all available years")
    parser.add_argument("--formats", nargs="+", choices=FORMATS, default=list(FORMATS))
    parser.add_argument("--limit", type=int, help="Maximum source files considered, including existing files")
    parser.add_argument("--delay", type=float, default=1.5, help="Minimum seconds between requests")
    parser.add_argument("--timeout", type=float, default=30.0, help="Socket timeout in seconds per attempt, not a total writeup deadline")
    parser.add_argument("--retries", type=int, default=2, help="Retries after the initial request")
    parser.add_argument("--external-policy", choices=("all", "github", "none"), default="all", help="all follows blogs too; github approximates the paper's source scope")
    parser.add_argument("--overwrite", action="store_true", help="Explicitly authorize replacing existing output files")
    parser.add_argument("--dry-run", action="store_true", help="List paths without network or filesystem writes")
    args = parser.parse_args()
    if args.delay < 0 or args.timeout <= 0 or args.retries < 0 or (args.limit is not None and args.limit < 1):
        parser.error("delay/retries must be nonnegative; timeout/limit must be positive")
    source = args.source.absolute().resolve()
    output = args.output.absolute().resolve()
    if not source.is_dir():
        parser.error("Source directory not found: {}. Paths are relative to the current working directory.".format(source))
    if output == source or source in output.parents or output in source.parents:
        parser.error("Source and output directories must not overlap")
    files = []
    for path in sorted(source.glob("*/*/*.txt")):
        relative = path.relative_to(source)
        year, game_format = relative.parts[:2]
        if year.isdigit() and game_format in args.formats and (not args.years or int(year) in args.years):
            if path.is_symlink():
                parser.error("Symlink source file is not supported: " + str(path))
            files.append(path)
    if args.limit is not None:
        files = files[:args.limit]
    if not files:
        parser.error("No URL files match the selected years/formats")
    print("Source: {}\nOutput: {}\nFiles considered: {}".format(source, output, len(files)))
    if args.dry_run:
        for path in files:
            destination = output / path.relative_to(source)
            print("{} -> {}{}".format(path, destination, " [exists]" if destination.exists() else ""))
        return 0
    try:
        keywords = load_keywords(args.keywords)
    except (ValueError, KeyError, TypeError, OSError, re.error) as error:
        parser.error("Cannot load keywords: " + str(error))
    print("Keyword entries: {}; external policy: {}".format(len(keywords), args.external_policy))
    log_dir = output.parent / "download_logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    run_id = time.strftime("%Y%m%d-%H%M%S") + "-" + uuid.uuid4().hex[:8]
    log_path = log_dir / ("download-" + run_id + ".jsonl")
    failed_path = Path(__file__).absolute().parent / "failed_urls.txt"
    counts = Counter()
    with log_path.open("x", encoding="utf-8") as log, failed_path.open("a+", encoding="utf-8-sig", newline="\n") as failed_file:
        failed_file.seek(0)
        previous_text = failed_file.read()
        try:
            seen_failed_records = read_failed_records(previous_text)
        except (ValueError, csv.Error) as error:
            parser.error(str(error))
        blocked_urls = {row[3] for row in seen_failed_records}
        failed_file.seek(0, os.SEEK_END)
        failed_writer = csv.writer(failed_file, delimiter="\t", lineterminator="\n")
        if not previous_text:
            failed_writer.writerow(["year", "ctf_type", "writeup_id", "url"])
        elif not previous_text.endswith(("\n", "\r")):
            failed_file.write("\n")
        failed_file.flush()
        fetcher = Fetcher(args.delay, args.timeout, args.retries, failed_urls=blocked_urls)
        print("Previously failed URLs to skip: {}".format(len(blocked_urls)))
        print("Failed URLs: {}\nTimeout: {}s | Retries: {} | Delay: {}s".format(
            failed_path, args.timeout, args.retries, args.delay))
        for index, path in enumerate(files, 1):
            relative = path.relative_to(source)
            destination = output / relative
            year, game_format = relative.parts[:2]
            writeup_id = path.stem

            def record_failure(url, error):
                # The same URL can belong to multiple writeup references.
                key = (year, game_format, writeup_id, url)
                if key not in seen_failed_records:
                    failed_writer.writerow(key)
                    failed_file.flush()
                    seen_failed_records.add(key)
                fetcher.failed_urls.update((url, github_url(url)))

            fetcher.on_failure = record_failure
            record = {
                "source_file": str(path), "output_file": str(destination),
                "year": year, "ctf_type": game_format, "writeup_id": writeup_id,
            }
            try:
                if destination.exists() and not args.overwrite:
                    record["status"] = "skipped_existing"
                else:
                    urls = read_urls(path)
                    record["urls"] = urls
                    if not urls:
                        raise DownloadError("Source file contains no HTTP/HTTPS URL")
                    selected, warnings = collect_writeup(urls, fetcher, keywords, args.external_policy)
                    save_text(destination, selected["text"], args.overwrite)
                    record.update(
                        status="downloaded",
                        selected_url=selected["url"],
                        characters=len(selected["text"]),
                        keyword_matches=selected["keyword_matches"],
                        warnings=warnings,
                        sha256=hashlib.sha256((selected["text"] + "\n").encode("utf-8")).hexdigest(),
                    )
            except FileExistsError:
                record["status"] = "skipped_existing"
            except PreviouslyFailedURL as error:
                record.update(status="skipped_failed", error=str(error))
            except (DownloadError, OSError, ValueError) as error:
                record.update(status="failed", error=str(error))
                # Include source links when the whole writeup fails, including
                # empty extracted text or a local save failure after a fetch.
                for url in record.get("urls", []):
                    record_failure(url, str(error))
            counts[record["status"]] += 1
            log.write(json.dumps(record, ensure_ascii=False) + "\n")
            log.flush()
            print("[{}/{}] {} {}".format(index, len(files), record["status"], relative))
    print("Summary: {}\nLog: {}\nFailed URLs: {} ({} unique records)".format(
        dict(counts), log_path, failed_path, len(seen_failed_records)))
    return 1 if counts["failed"] else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\nInterrupted. Completed files are preserved; rerun to resume.", file=sys.stderr)
        sys.exit(130)

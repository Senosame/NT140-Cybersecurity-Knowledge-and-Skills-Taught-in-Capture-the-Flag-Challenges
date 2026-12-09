#!/usr/bin/env python3
"""Download CTFtime writeups without changing the URL-only source files.

Requires beautifulsoup4. Run --help before using --all for a full crawl.
"""

import argparse
import hashlib
import json
import re
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import HTTPRedirectHandler, Request, build_opener

from bs4 import BeautifulSoup


BASE = "https://ctftime.org"
ROOT = Path(__file__).resolve().parent
WRITEUP_RE = re.compile(r"https://ctftime\.org/writeup/(\d+)/?\s*$")
EVENT_RE = re.compile(r"^/event/(\d+)/?$")
TASK_RE = re.compile(r"^/task/(\d+)/?$")
START_RE = re.compile(r"^DTSTART[^:]*:(\d{8})T")
FORMAT_RE = re.compile(r"\((Jeopardy|Attack-Defense|Hack Quest)\)\s*$", re.I)
USER_AGENT = "NT140-writeup-research/1.0 (educational, rate-limited)"


class DownloadError(Exception):
    pass


class RestrictedRedirects(HTTPRedirectHandler):
    def redirect_request(self, request, fp, code, msg, headers, newurl):
        if not allowed_url(newurl):
            raise DownloadError("redirect_to_unapproved_host")
        return super().redirect_request(request, fp, code, msg, headers, newurl)


def allowed_url(url):
    parsed = urlparse(url)
    return parsed.scheme == "https" and parsed.hostname in {
        "ctftime.org", "github.com", "raw.githubusercontent.com"
    } and parsed.username is None and parsed.password is None


class Fetcher:
    def __init__(self, delay, timeout):
        self.delay = delay
        self.timeout = timeout
        self.last_request = None
        self.opener = build_opener(RestrictedRedirects())

    def get(self, url):
        if not allowed_url(url):
            raise DownloadError("unapproved_url")
        for attempt in range(3):
            if self.last_request is not None:
                time.sleep(max(0, self.delay - (time.monotonic() - self.last_request)))
            self.last_request = time.monotonic()
            try:
                with self.opener.open(Request(url, headers={"User-Agent": USER_AGENT}),
                                      timeout=self.timeout) as response:
                    if response.headers.get("Content-Length", "0").isdigit() and int(
                            response.headers.get("Content-Length", "0")) > 2_000_000:
                        raise DownloadError("response_too_large")
                    content = response.read(2_000_001)
                    if len(content) > 2_000_000:
                        raise DownloadError("response_too_large")
                    return content.decode("utf-8", errors="replace")
            except HTTPError as exc:
                if exc.code not in (429, 500, 502, 503, 504) or attempt == 2:
                    raise DownloadError("http_{}".format(exc.code)) from exc
            except (URLError, TimeoutError) as exc:
                if attempt == 2:
                    raise DownloadError("connection_error: {}".format(exc)) from exc
            time.sleep(2 ** attempt)
        raise DownloadError("retry_exhausted")


def parse_writeup(html):
    soup = BeautifulSoup(html, "html.parser")
    breadcrumb = soup.select_one("ul.breadcrumb")
    if breadcrumb is None:
        raise DownloadError("missing_breadcrumb")
    event_id = task_id = None
    for link in breadcrumb.find_all("a", href=True):
        path = urlparse(link["href"]).path
        event = EVENT_RE.fullmatch(path)
        task = TASK_RE.fullmatch(path)
        if event:
            event_id = event.group(1)
        if task:
            task_id = task.group(1)
    if event_id is None:
        raise DownloadError("missing_event_id")
    description = soup.select_one("#id_description")
    text = ""
    if description is not None:
        for tag in description.select("script,style"):
            tag.decompose()
        text = description.get_text("\n", strip=True)
    original = None
    for link in soup.find_all("a", href=True):
        if link.get_text(" ", strip=True).lower() == "original writeup":
            original = link["href"]
            break
    return event_id, task_id, text, original


def parse_event_ics(ics):
    start = None
    summary = None
    for line in ics.splitlines():
        date_match = START_RE.match(line)
        if date_match:
            start = date_match.group(1)
        if line.startswith("SUMMARY:"):
            summary = line[len("SUMMARY:"):].strip()
    if not start:
        raise DownloadError("missing_event_start")
    if not summary or not FORMAT_RE.search(summary):
        raise DownloadError("missing_event_format")
    year = int(start[:4])
    if not 2012 <= year <= 2100:
        raise DownloadError("invalid_event_year")
    fmt = FORMAT_RE.search(summary).group(1)
    if fmt.lower() == "hack quest":
        fmt = "Jeopardy"  # Same grouping as the original paper.
    return {"event_start": "{}-{}-{}".format(start[:4], start[4:6], start[6:8]),
            "year": year, "format": fmt}


def github_raw_url(url):
    """Only known GitHub *file* URLs; never fetch a repo tree or arbitrary URL."""
    parsed = urlparse(url)
    if not allowed_url(url) or parsed.hostname not in ("github.com", "raw.githubusercontent.com"):
        return None
    if parsed.hostname == "raw.githubusercontent.com":
        return "https://raw.githubusercontent.com" + parsed.path
    parts = parsed.path.strip("/").split("/")
    if len(parts) >= 5 and parts[2] == "blob" and all(parts[:2] + parts[3:]):
        return "https://raw.githubusercontent.com/{}/{}/{}/{}".format(
            parts[0], parts[1], parts[3], "/".join(parts[4:]))
    return None


def atomic_text(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + ".tmp")
    temp.write_text(content, encoding="utf-8")
    temp.replace(path)


def atomic_json(path, record):
    atomic_text(path, json.dumps(record, ensure_ascii=False, indent=2) + "\n")


def process(writeup_id, source, output, fetcher, start_year, end_year, use_github):
    url = BASE + "/writeup/" + writeup_id
    record = {"id": writeup_id, "url": url, "source_file": str(source),
              "checked_at": datetime.now(timezone.utc).isoformat(), "status": "error"}
    try:
        html = fetcher.get(url)
        event_id, task_id, text, original = parse_writeup(html)
        record.update(event_id=event_id, task_id=task_id, original_url=original)
        event_file = output / "events" / (event_id + ".json")
        if event_file.exists():
            event = json.loads(event_file.read_text(encoding="utf-8"))
        else:
            event = parse_event_ics(fetcher.get(BASE + "/event/" + event_id + ".ics"))
            atomic_json(event_file, event)
        record.update(event)
        if not start_year <= event["year"] <= end_year:
            record["status"] = "outside_year_range"
        else:
            record["content_source"] = "ctftime"
            link_only = bool(original and (
                len(text.strip()) < 40 or
                (len(text.strip()) < 200 and re.search(
                    r"\b(full|original)\s+write[\s-]?up\b", text, re.I))))
            if link_only and use_github:
                raw_url = github_raw_url(original)
                if raw_url:
                    raw = fetcher.get(raw_url)
                    if len(raw.strip()) >= 40:
                        text = raw
                        record["content_source"] = "github_raw"
            if len(text.strip()) < 40 or (link_only and record["content_source"] != "github_raw"):
                record["status"] = "no_full_text"
                record["reason"] = "description_short_or_missing; external link may need manual review"
            else:
                path = output / "writeups" / str(event["year"]) / event["format"] / (
                    writeup_id + ".txt")
                if path.exists():
                    record["status"] = "already_exists"
                    text = path.read_text(encoding="utf-8")
                    record["content_source"] = "existing_file"
                else:
                    atomic_text(path, text + "\n")
                    record["status"] = "ok"
                record["text_file"] = str(path.resolve())
                record["characters"] = len(text)
                record["sha256"] = hashlib.sha256(text.encode("utf-8")).hexdigest()
    except (DownloadError, ValueError, OSError, json.JSONDecodeError) as exc:
        record["reason"] = str(exc)
    atomic_json(output / "metadata" / (writeup_id + ".json"), record)
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=ROOT / "writeups",
                        help="directory containing ID/ID.txt URL-only files")
    parser.add_argument("--output", type=Path, default=ROOT / "downloaded",
                        help="separate output; must not be inside --input")
    parser.add_argument("--limit", type=int, default=3,
                        help="maximum NEW URLs to attempt (default 3); use --all for the entire list")
    parser.add_argument("--id", action="append", dest="ids", type=int,
                        help="process only this writeup ID (repeat --id for multiple IDs)")
    parser.add_argument("--all", action="store_true", help="explicitly process all pending URLs")
    parser.add_argument("--retry-failed", action="store_true",
                        help="retry items with recorded error/no_full_text")
    parser.add_argument("--github", action="store_true",
                        help="follow direct GitHub file/blob links only if CTFtime text is short")
    parser.add_argument("--start-year", type=int, default=2021)
    parser.add_argument("--end-year", type=int, default=2026)
    parser.add_argument("--delay", type=float, default=1.5, help="seconds between HTTP requests")
    parser.add_argument("--timeout", type=float, default=15)
    args = parser.parse_args()
    if (args.limit < 1 or args.delay < 0 or args.timeout <= 0
            or args.start_year > args.end_year):
        parser.error("invalid limit, delay, timeout or year range")
    source_dir = args.input.resolve()
    output = args.output.resolve()
    if output == source_dir or source_dir in output.parents or output in source_dir.parents:
        parser.error("--output and --input must be separate directories")
    if not source_dir.is_dir():
        parser.error("--input directory does not exist")
    fetcher = Fetcher(args.delay, args.timeout)
    counts = {}
    attempted = 0
    selected_ids = {str(item) for item in args.ids} if args.ids else None
    for source in sorted(source_dir.glob("*/*.txt"), key=lambda p: int(p.stem)
                         if p.stem.isdigit() else -1):
        if not source.stem.isdigit() or source.parent.name != source.stem:
            continue
        if selected_ids is not None and source.stem not in selected_ids:
            continue
        if not WRITEUP_RE.fullmatch(source.read_text(encoding="utf-8").strip()):
            continue
        metadata = output / "metadata" / (source.stem + ".json")
        if metadata.exists():
            previous = json.loads(metadata.read_text(encoding="utf-8"))
            if not args.retry_failed or previous.get("status") not in ("error", "no_full_text"):
                continue
        if not args.all and attempted >= args.limit:
            break
        result = process(source.stem, source, output, fetcher,
                         args.start_year, args.end_year, args.github)
        attempted += 1
        status = result["status"]
        counts[status] = counts.get(status, 0) + 1
        print("{} {} {}".format(source.stem, status, result.get("reason", "")), flush=True)
    print("New attempts: {}; status: {}".format(attempted, counts))


if __name__ == "__main__":
    main()

import importlib.util
import json
import tempfile
import unittest
from pathlib import Path


MODULE = Path(__file__).with_name("download_full_text.py")
spec = importlib.util.spec_from_file_location("download_full_text", MODULE)
downloader = importlib.util.module_from_spec(spec)
spec.loader.exec_module(downloader)


class FakeFetcher:
    def __init__(self, pages):
        self.pages = pages
        self.calls = []

    def get(self, url):
        self.calls.append(url)
        return self.pages[url]


def page(event_id="1146", text="An actual solution with enough words to analyze the challenge.",
         original=""):
    return ('<ul class="breadcrumb"><li><a href="/event/{}">Event</a></li>'
            '<li><a href="/task/123">Task</a></li></ul><div id="id_description">{}</div>'
            '<div><a href="{}">Original writeup</a></div>').format(event_id, text, original)


class DownloaderTests(unittest.TestCase):
    def test_year_from_event_not_writeup_id(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "out"
            url = "https://ctftime.org/writeup/25000"
            fetcher = FakeFetcher({
                url: page(),
                "https://ctftime.org/event/1146.ics":
                    "SUMMARY:Affinity CTF (Jeopardy)\nDTSTART:20201116T180000Z\n"
            })
            result = downloader.process("25000", Path("25000.txt"), output, fetcher, 2021, 2026, False)
            self.assertEqual(result["status"], "outside_year_range")
            self.assertEqual(result["year"], 2020)
            self.assertFalse((output / "writeups").exists())
            self.assertTrue((output / "metadata/25000.json").exists())

    def test_github_blob_only_for_short_description_and_resume(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "out"
            url = "https://ctftime.org/writeup/30000"
            github = "https://github.com/example/ctf/blob/main/task/README.md"
            raw = "https://raw.githubusercontent.com/example/ctf/main/task/README.md"
            fetcher = FakeFetcher({
                url: page("1405", "Link only", github),
                "https://ctftime.org/event/1405.ics":
                    "SUMMARY:FwordCTF 2021 (Jeopardy)\nDTSTART:20210827T180000Z\n",
                raw: "The full GitHub writeup explains several steps to solve this task."
            })
            result = downloader.process("30000", Path("30000.txt"), output, fetcher, 2021, 2026, True)
            self.assertEqual(result["status"], "ok")
            self.assertEqual(result["content_source"], "github_raw")
            self.assertIn(raw, fetcher.calls)
            text = output / "writeups/2021/Jeopardy/30000.txt"
            self.assertTrue(text.exists())
            text.write_text("user data", encoding="utf-8")
            result = downloader.process("30000", Path("30000.txt"), output, fetcher, 2021, 2026, True)
            self.assertEqual(result["status"], "already_exists")
            self.assertEqual(text.read_text(encoding="utf-8"), "user data")
            self.assertEqual(json.loads((output / "metadata/30000.json").read_text())["year"], 2021)

    def test_unhandled_tree_and_other_hosts_are_not_fetched(self):
        self.assertIsNone(downloader.github_raw_url(
            "https://github.com/example/ctf/tree/main/task"))
        self.assertIsNone(downloader.github_raw_url("https://example.org/secret"))
        self.assertFalse(downloader.allowed_url("http://ctftime.org/writeup/1"))


if __name__ == "__main__":
    unittest.main()

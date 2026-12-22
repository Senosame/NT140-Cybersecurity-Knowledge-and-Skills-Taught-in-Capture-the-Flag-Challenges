"""Small synthetic positive/negative pairs for the v5 rubric changes."""

import json
import unittest

import classify_all_v4 as v4
import classify_all_v5 as v5


class ClassificationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        dictionary = json.loads(v4.BASE_DICTIONARY.read_text(encoding="utf-8"))
        cls.trie, _, cls.depth, _ = v4.compile_term_matcher(dictionary, v4.V4_EXTRA_TERMS)
        cls.rules = v5.compile_rules()

    def classify(self, text):
        return v5.classify_text(text, self.trie, self.depth, self.rules)

    def check_pairs(self, ku, positive, negative):
        for expected, examples in ((True, positive), (False, negative)):
            for text in examples:
                with self.subTest(text=text):
                    self.assertEqual(ku in self.classify(text)[0], expected)

    def test_service_maintenance(self):
        self.check_pairs(v5.MAINTENANCE, [
            "## Patch\nReplace the unsafe parser with a validating one.",
            "We fixed the vulnerability by checking permissions.",
            "We patched our service to reject invalid sessions.",
            "A deployment error left the admin interface publicly accessible.",
            "Misconfigured storage permitted anonymous access.",
        ], [
            "PATCH /service HTTP/1.1",
            "## Patch\n",
            "Patch the binary to bypass the check.",
            "We fixed the script and started a container.",
        ])

    def test_network_controls(self):
        self.check_pairs("Network Defense", [
            "We configured the firewall to drop incoming traffic.",
            "Suricata detected suspicious connections.",
            "Using Wireshark we identified malicious traffic.",
            "An IDS rule detected the intrusion.",
        ], [
            "Login allowed access to a list of ids.",
            "Blocked users have different IDs.",
            "We used Wireshark to list the IPs in the pcap.",
            "A block of data from the pcap contained the flag.",
            "The file was named firewall.",
            "The guide covers bypass filters like Web Application Firewalls.",
            "The firewall function blocked a serialized object.",
        ])

    def test_administration(self):
        self.check_pairs("Systems Administration", [
            "We hardened all hosts in our fleet.",
            "We configured backups for our production database.",
            "The operations team patched the servers.",
            "They disabled root login across the fleet.",
        ], [
            "We deployed our copy of the service.",
            "The server is configured to return a string.",
            "We extracted credentials from the database backup.",
            "Our service lets users configure a profile.",
        ])

    def test_team_lookup(self):
        for text in [
            "We queried https://score.example.org/events/teams.json for team IDs.",
            'url = "https://score.example.org/teams.json"\nrecords = requests.get(url)',
            "The scoreboard's teams.json publishes team names.",
        ]:
            with self.subTest(text=text):
                hits, osint = self.classify(text)
                self.assertTrue(osint)
                self.assertIn("rule:v5_public_team_lookup", hits["Social Engineering"])
        for text in [
            "See https://score.example.org/teams.json",
            "Check the local file teams.json for team names.",
            "We read local teams.json for team names.",
            "We fetched https://localhost/teams.json",
            "We downloaded https://score.example.org/teams.json.bak",
            "We queried https://score.example.org/teams.json but got no result.",
            "The directory lists teams.json, index.html and main.css.",
        ]:
            with self.subTest(text=text):
                self.assertFalse(self.classify(text)[1])

    def test_keeps_v4_baseline_separate(self):
        text = "We fetched https://score.example.org/teams.json for team IDs."
        self.assertFalse(v4.classify_text(text, self.trie, self.depth, v4.compile_rules())[1])
        self.assertTrue(self.classify(text)[1])
        self.assertFalse(self.classify("<html>" + "<p></p>" * 20 + text)[1])


if __name__ == "__main__":
    unittest.main()

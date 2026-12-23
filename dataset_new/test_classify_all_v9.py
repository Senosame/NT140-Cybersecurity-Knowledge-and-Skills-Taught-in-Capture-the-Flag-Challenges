"""Sanity checks for the v9 direction-A prototype."""

import json
import unittest

import classify_all_v9 as v9


class V9Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dictionary = json.loads(v9.BASE_DICTIONARY.read_text(encoding="utf-8"))
        cls.trie, cls.ku_to_ka, cls.depth, _ = v9.v4.compile_term_matcher(
            cls.dictionary, v9.v4.V4_EXTRA_TERMS)
        cls.rules = v9.compile_rules()

    def classify(self, text):
        return v9.classify_text(text, self.trie, self.depth, self.rules)

    def test_rule_and_dictionary_sizes(self):
        self.assertEqual(len(v9.V9_NEW_RULES), 24)
        self.assertEqual(len(self.rules), 111)

    def test_classification_guards(self):
        for text in (
            "Login as the user with flag ids; we ignore it.",
            "The service allows users to configure cakes.",
            "The name is a joke about JVM (Java Virtual Machine).",
        ):
            self.assertFalse(self.classify(text)[0], text)
        self.assertIn("Network Defense", self.classify(
            "We configured firewall rules to drop malicious traffic.")[0])

    def test_new_contexts(self):
        self.assertIn("Deployment and Maintenance", self.classify(
            "## Patch\nWe fix the authentication vulnerability by validating tokens.")[0])
        self.assertIn("Cryptanalysis", self.classify(
            "The key is vulnerable to Wiener's attack against RSA.")[0])
        self.assertIn("Digital Forensics", self.classify(
            "Running binwalk on the image found a mountable file system.")[0])
        self.assertIn("Implementation", self.classify(
            "The page has a hidden input with debug value 0.")[0])
        self.assertIn("System Access", self.classify(
            "Fetching .bash_history reveals jimbo's password; then solve SSH in as jimbo.")[0])
        self.assertIn("System Control", self.classify(
            "We escaped the pyjail by abusing banned words.")[0])

    def test_lookup_extension(self):
        hits, osint = self.classify(
            "Searched the photo and found a video that gives the airport coordinates.")
        self.assertIn("Social Engineering", hits)
        self.assertTrue(osint)


if __name__ == "__main__":
    unittest.main()

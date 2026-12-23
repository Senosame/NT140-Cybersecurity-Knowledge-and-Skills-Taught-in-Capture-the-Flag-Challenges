"""Sanity tests for v11 refinements."""

import json
import unittest

import classify_all_v11 as v11


class V11Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dictionary = json.loads(v11.BASE_DICTIONARY.read_text(encoding="utf-8"))
        cls.trie, cls.ku_to_ka, cls.depth, _ = v11.v4.compile_term_matcher(
            cls.dictionary, v11.v4.V4_EXTRA_TERMS)
        cls.rules = v11.compile_rules()

    def classify(self, text):
        return v11.classify_text(text, self.trie, self.depth, self.rules)

    def test_rule_count(self):
        self.assertEqual(len(v11.V11_NEW_RULES), 6)
        self.assertEqual(len(self.rules), 122)

    def test_new_contexts(self):
        self.assertIn("Cryptanalysis", self.classify(
            "SecretKeySpec is initialized with AES; decrypt the encrypted notes.db.")[0])
        self.assertIn("Component Reverse Engineering", self.classify(
            "The main function calls gets(v4) and checksec shows No canary and NX enabled.")[0])
        self.assertIn("System Access", self.classify(
            "We scraped SSH public keys and can get us in to the server.")[0])

    def test_short_re_filter(self):
        hits, _ = self.classify("The binary strings hint at a flag; use strings and check.")
        self.assertNotIn("Component Reverse Engineering", hits)


if __name__ == "__main__":
    unittest.main()

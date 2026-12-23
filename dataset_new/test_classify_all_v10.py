"""Sanity checks for v10 refinements over v9."""

import json
import unittest

import classify_all_v10 as v10


class V10Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dictionary = json.loads(v10.BASE_DICTIONARY.read_text(encoding="utf-8"))
        cls.trie, cls.ku_to_ka, cls.depth, _ = v10.v4.compile_term_matcher(
            cls.dictionary, v10.v4.V4_EXTRA_TERMS)
        cls.rules = v10.compile_rules()

    def classify(self, text):
        return v10.classify_text(text, self.trie, self.depth, self.rules)

    def test_rule_count(self):
        self.assertEqual(len(v10.V10_NEW_RULES), 5)
        self.assertEqual(len(self.rules), 116)

    def test_new_refinements(self):
        self.assertIn("Data Integrity and Authentication", self.classify(
            "Session Cookies and decoding; increasing the balance; re-encoding the cookie.")[0])
        self.assertIn("Implementation", self.classify(
            "The ERC20 contract is vulnerable because anyone can call function attack; we can drain the contract.")[0])
        self.assertIn("Access Control", self.classify(
            "In the Solidity contract, manager can call function recovery and change the owner.")[0])
        self.assertIn("Implementation", self.classify(
            "We proxy the second request through admin and the browser thinks it is same-origin.")[0])
        self.assertIn("System Access", self.classify(
            'curl http://example/flag -H "Authorization: Bearer abcdef123456"')[0])

    def test_noise_guards(self):
        for text in (
            "Login as the user with flag ids; we ignore it.",
            "The service allows users to configure cakes.",
            "The name is a joke about JVM (Java Virtual Machine).",
        ):
            self.assertNotIn("Data Integrity and Authentication", self.classify(text)[0], text)
        hits, _ = self.classify(
            "The app encodes a pickle payload in base64 and stores it in a cookie.")
        self.assertNotIn("rule:v10_cookie_tamper",
                         hits.get("Data Integrity and Authentication", set()))


if __name__ == "__main__":
    unittest.main()

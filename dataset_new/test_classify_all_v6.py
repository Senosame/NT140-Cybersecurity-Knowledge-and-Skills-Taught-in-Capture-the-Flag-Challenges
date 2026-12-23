"""Regression examples for the four v6 rubric boundaries."""

import json
import unittest

import classify_all_v6 as v6


class ClassificationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        dictionary = json.loads(v6.v4.BASE_DICTIONARY.read_text(encoding="utf-8"))
        cls.trie, _, cls.depth, _ = v6.v4.compile_term_matcher(dictionary, v6.v4.V4_EXTRA_TERMS)
        cls.rules = v6.compile_rules()

    def check_targets(self, text, *expected):
        hits, _ = v6.classify_text(text, self.trie, self.depth, self.rules)
        self.assertEqual(set(expected), hits.keys() & set(v6.TARGETS), text)

    def test_logic_and_state(self):
        for text in [
            "The handler does not validate user input.",
            "The application has a logic flaw in the checkout function.",
            "The session variable was never reset between requests.",
            "The parser forgot to initialize a field.",
        ]:
            self.check_targets(text, v6.IMPLEMENTATION)
        self.check_targets("The form validates input and resets the session.")

    def test_object_permission_is_not_system_entry(self):
        for text in [
            "We could view another user's files.",
            "Only the owner can edit this document.",
            "The endpoint lacks an ownership check.",
            "Broken access control lets us read the records.",
            "Bypassing authorization allowed access to the report.",
        ]:
            self.check_targets(text, v6.RESOURCE)
        self.check_targets("I opened my own profile and read my notes.")
        self.check_targets("The admin panel displays the is_admin field.")

    def test_integrity_does_not_imply_account_access(self):
        for text in [
            "The server verifies the session token.",
            "The integrity check failed because the header was not covered by the HMAC.",
            "We forged a JWT.",
        ]:
            self.check_targets(text, v6.INTEGRITY)
        self.check_targets("The documentation lists JWT, hash, token and cookie formats.")

    def test_separate_evidence_allows_multiple_labels(self):
        self.check_targets("We signed a JWT and logged in as another user.",
                           v6.INTEGRITY, v6.SYSTEM)
        self.check_targets("We read another user's files. We also obtained root privileges.",
                           v6.RESOURCE, v6.SYSTEM)
        self.check_targets("The application never validates the input. We logged in without a password.",
                           v6.IMPLEMENTATION, v6.SYSTEM)
        self.check_targets("The admin panel is hidden. We gained administrator privileges.",
                           v6.SYSTEM)

    def test_inherited_filters(self):
        self.check_targets("<html>" + "<div></div>" * 22 + "Missing input validation.")
        self.check_targets("See https://example.org/notes?admin=true")

    def test_vietnamese_evidence(self):
        self.check_targets("Ứng dụng không kiểm tra dữ liệu đầu vào.", v6.IMPLEMENTATION)
        self.check_targets("Đọc được tin nhắn của người khác.", v6.RESOURCE)
        self.check_targets("Xác minh chữ ký và đăng nhập với tư cách admin.",
                           v6.INTEGRITY, v6.SYSTEM)


if __name__ == "__main__":
    unittest.main()

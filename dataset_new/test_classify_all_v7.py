"""Regression examples for the v7 G2/G3-focused guards and rules."""

import json
import unittest

import classify_all_v7 as v7


class V7ClassificationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        dictionary = json.loads(v7.v4.BASE_DICTIONARY.read_text(encoding="utf-8"))
        cls.trie, _, cls.depth, _ = v7.v4.compile_term_matcher(
            dictionary, v7.v4.V4_EXTRA_TERMS)
        cls.rules = v7.compile_rules()

    def labels(self, text):
        hits, osint = v7.classify_text(text, self.trie, self.depth, self.rules)
        return {name for name, causes in hits.items() if causes}, osint

    def check(self, text, *expected):
        actual, _ = self.labels(text)
        self.assertEqual(set(expected), actual, text)

    def test_network_defense_does_not_fire_on_flag_ids(self):
        self.assertNotIn("Network Defense", self.labels(
            "Login as an arbitrary user whose username is the current flag ids")[0])
        self.assertNotIn("Network Defense", self.labels(
            "We parsed JSON ids for each username and called login_user(user).")[0])
        self.assertIn("Network Defense", self.labels(
            "We configured the firewall rules to drop malicious traffic.")[0])

    def test_admin_hardening_noise(self):
        self.check("The service allows users to configure and order cakes.")
        self.check("The host is patched, we ignore it.\nprint('skip')\nexit(0)")
        self.assertIn("Systems Administration", self.labels(
            "We hardened the system and applied patch management.")[0])
        self.assertIn("Systems Administration",
                      self.labels("We hardened the server configuration.")[0])

    def test_reverse_engineering_context(self):
        self.check("The compiler emits assembly code and produces a binary.")
        self.check("NekoVM source: update.neko line 1 is a function call.")
        self.check("We decompiled the binary with Ghidra.", "Component Reverse Engineering")
        self.check("Reverse engineered the ELF with IDA Pro.", "Component Reverse Engineering")
        self.check("Мы воспользовались идой. Там в списке функций видна start_routine.",
                   "Component Reverse Engineering")

    def test_virtual_machine_and_acl_noise(self):
        self.check("This name references the JVM (the Java Virtual Machine) in a joke.")
        self.check("The service has access to all images.\n```yaml\nacl:\n- allow\n```")
        self.check("We exploited IDOR to read documents of other users.", "Access Control")

    def test_crypto_precision(self):
        hits, _ = v7.classify_text("There is a simple XOR cipher.", self.trie, self.depth, self.rules)
        self.assertNotIn("rule:v7_xor_cipher_context", hits.get("Cryptography", set()))
        self.check("We encrypted the message using a simple XOR.", "Cryptography")
        self.check("Upon decrypting, the challenge files were obtained from Docker.")
        self.check("We decrypt the RSA ciphertext with the private key.", "Cryptography")
        self.check("The payload uses base64 encoding inside an SQL injection exploit.", "Implementation")
        self.check("We decrypt the RSA ciphertext with the private key.", "Cryptography")

    def test_cryptanalysis_contexts(self):
        for text in (
            "The key is vulnerable to Fermat factorization.",
            "We apply Coppersmith small_roots to recover the factor.",
            "The RSA modulus has its low 256 bits removed using known high-bit attacks.",
            "Create a new IV to change the id and forge the token.",
            "Bruteforce through all potential SECRET_KEYS to sign the JWT.",
        ):
            self.assertIn("Cryptanalysis", self.labels(text)[0], text)
        self.assertNotIn("Cryptanalysis",
                         self.labels("Bruteforce a million possible seeds in the generator.")[0])

    def test_implementation_contexts(self):
        self.check("SELECT * FROM Users WHERE HashID = '{src}'", "Implementation")
        self.check("Python uses MT19937; its output is predictable and reveals state.",
                   "Implementation")
        self.check("This function returns `1` if the conditions are met:\n"
                   "- The command is 12 characters long", "Implementation")

    def test_account_and_system_controls(self):
        self.check("The attacker can share the checker's note to an arbitrary user.",
                   "Access Control")
        self.check("IDOR lets us read another user's documents.", "Access Control")
        self.check("When the original password is found, call try_login(master_key).",
                   "System Access")
        self.check("Leak a libc pointer through unsorted bins.", "System Control")
        self.check("Leak the GOT entry of malloc to compute the libc base address.",
                   "System Control")

    def test_short_tldr_is_not_classified(self):
        self.assertEqual((set(), False),
                         self.labels("TL;DR. The source program attempts to decode a ROP chain."))
        self.assertIn("Implementation",
                      self.labels("TL;DR. Use SQL injection.\n```python\nexploit()\n```")[0])
        self.assertIn("Implementation",
                      self.labels("TL;DR. " + "SQL injection exploit. " * 30)[0])


if __name__ == "__main__":
    unittest.main()

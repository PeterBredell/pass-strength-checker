import io
import unittest
from unittest.mock import patch

import password_checker as pc


class PasswordCheckerTest(unittest.TestCase):
    def test_reports_every_problem(self):
        self.assertEqual(len(pc.find_problems("")), 5)
        self.assertEqual(pc.find_problems("alllowercase1!"), ["missing an uppercase letter"])

    def test_accepts_any_ascii_symbol(self):
        for symbol in "-_+=[];'/\\~`":
            self.assertEqual(pc.find_problems("Abcdefghijk1" + symbol), [])

    def test_generated_passwords_pass_the_check(self):
        for _ in range(500):
            self.assertEqual(pc.find_problems(pc.generate_password()), [])

    def test_breach_lookup_sends_only_a_hash_prefix(self):
        # SHA-1 of "password" is 5BAA6 1E4C9B93F3F0682250B6CF8331B7EE68FD8
        body = b"0000000000000000000000000000000000A:3\r\n1E4C9B93F3F0682250B6CF8331B7EE68FD8:42"
        with patch("urllib.request.urlopen", return_value=io.BytesIO(body)) as urlopen:
            self.assertEqual(pc.count_breaches("password"), 42)
        self.assertTrue(urlopen.call_args.args[0].full_url.endswith("/range/5BAA6"))


if __name__ == "__main__":
    unittest.main()

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import wifi


class GetUserInputTests(unittest.TestCase):
    def test_non_finite_delay_reprompts_until_a_finite_value_is_entered(self):
        with tempfile.TemporaryDirectory() as directory:
            wordlist = Path(directory) / "words.txt"
            wordlist.touch()

            with patch(
                "builtins.input",
                side_effect=["Test network", str(wordlist), "nan", "inf", "3.5"],
            ) as mock_input:
                ssid, returned_wordlist, delay = wifi.get_user_input()

        self.assertEqual(ssid, "Test network")
        self.assertEqual(returned_wordlist, wordlist)
        self.assertEqual(delay, 3.5)
        self.assertEqual(mock_input.call_count, 5)

    def test_delay_below_minimum_is_clamped(self):
        with tempfile.TemporaryDirectory() as directory:
            wordlist = Path(directory) / "words.txt"
            wordlist.touch()

            with patch(
                "builtins.input",
                side_effect=["Test network", str(wordlist), "1.5"],
            ):
                _, _, delay = wifi.get_user_input()

        self.assertEqual(delay, 4.0)


if __name__ == "__main__":
    unittest.main()

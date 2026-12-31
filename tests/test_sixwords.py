import hashlib
import subprocess
import sys
import unittest
from importlib.resources import files

import sixwords

# SHA-256 of https://www.eff.org/files/2016/07/18/eff_large_wordlist.txt
EFF_SHA256 = "addd35536511597a02fa0a9ff1e5284677b8883b83e986e43f15a3db996b903e"


def run(*args):
    return subprocess.run(
        [sys.executable, "-m", "sixwords", *args], capture_output=True, text=True
    )


class SixwordsTest(unittest.TestCase):
    def test_wordlist_is_the_unmodified_eff_file(self):
        data = files("sixwords").joinpath("eff_large_wordlist.txt").read_bytes()
        self.assertEqual(hashlib.sha256(data).hexdigest(), EFF_SHA256)

    def test_wordlist_has_7776_distinct_words(self):
        words = sixwords.load_words()
        self.assertEqual(len(words), 7776)
        self.assertEqual(len(set(words)), 7776)

    def test_every_phrase_is_between_15_and_64_characters(self):
        lengths = [len(word) for word in sixwords.load_words()]
        self.assertGreaterEqual(6 * min(lengths) + 5, 15)
        self.assertLessEqual(6 * max(lengths) + 5, 64)

    def test_pipe_prints_six_words_from_the_list(self):
        result = run("--pipe")
        self.assertEqual(result.returncode, 0)
        phrase = result.stdout.rstrip("\n").split(" ")
        self.assertEqual(len(phrase), 6)
        self.assertLessEqual(set(phrase), set(sixwords.load_words()))

    def test_refuses_when_output_is_not_a_terminal(self):
        result = run()
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")


if __name__ == "__main__":
    unittest.main()

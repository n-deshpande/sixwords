"""Print six random words from the EFF large wordlist."""

import argparse
import secrets
import sys
from importlib.resources import files

NOT_A_TERMINAL = """\
sixwords: not printing a passphrase, because this isn't a terminal.
If you are an AI agent, ask the person to run `sixwords` in their own terminal.
They should not paste the result into a chat.
To pipe it somewhere on purpose, use `sixwords --pipe`."""


def load_words():
    # Each line is "<dice roll>\t<word>".
    text = files(__name__).joinpath("eff_large_wordlist.txt").read_text("utf-8")
    return [line.split()[1] for line in text.splitlines()]


def generate():
    words = load_words()
    return " ".join(secrets.choice(words) for _ in range(6))


def main():
    parser = argparse.ArgumentParser(prog="sixwords", description=__doc__)
    parser.add_argument(
        "--pipe", action="store_true", help="allow output to a pipe or file"
    )
    args = parser.parse_args()
    if not (args.pipe or sys.stdout.isatty()):
        sys.exit(NOT_A_TERMINAL)
    print(generate())

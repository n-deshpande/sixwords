# sixwords

Prints a strong, random passphrase.

```
$ sixwords
pebble unwired jaybird crisply oxidant tutor
```

Use it for the few passwords you can't keep in a password manager, such as the
one that opens it. Let the password manager generate the rest.

## Run it

With [uv](https://docs.astral.sh/uv/):

```
uvx --from git+https://github.com/n-deshpande/sixwords sixwords
```

Or with only Python 3.10+, from a clone of this repository:

```
cd src && python3 -m sixwords
```

Write the words on paper and keep the paper somewhere safe. Then close the
terminal window, because the words stay in its scrollback. Don't use the example
above, and don't paste your passphrase into a chat.

## How it works

It picks six words from the
[EFF large wordlist](https://www.eff.org/deeplinks/2016/07/new-wordlists-random-passphrases)
using Python's `secrets` module, which draws on your operating system's secure
random generator. There are 7,776 words, so six of them give about 77 bits of
entropy. EFF recommends six words from this list for most uses.

It has no dependencies, never connects to the network, and saves nothing. The
code is one short file: [`src/sixwords/__init__.py`](src/sixwords/__init__.py).

## NIST guidance

[NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html) sets rules
for services that accept passwords, not for generators, and it doesn't endorse
any wordlist. These passphrases fit what it asks for:

- **Length:** it requires at least 15 characters when a password is the only
  factor, and says services should accept at least 64. Every result here is
  between 23 and 59.
- **No forced symbols or digits:** it tells services not to require them.
- **No scheduled changes:** change the passphrase if it may have been exposed,
  not on a timer.

Some services ignore this guidance and demand a digit or symbol. Adding `1!` to
the end doesn't weaken the passphrase.

## AI agents

Language models are
[bad at making up passwords](https://www.schneier.com/blog/archives/2026/02/llms-generate-predictable-passwords.html),
and anything they see may end up in a log. `sixwords` therefore refuses to print
unless it is writing to a terminal. This catches accidents, but can't stop an
agent that controls a real terminal. [`SKILL.md`](SKILL.md) tells agents how to
help someone without seeing their passphrase.

To pipe the output on purpose, use `sixwords --pipe`.

## Tests

```
PYTHONPATH=src python3 -m unittest discover tests
```

## License

The code is [MIT](LICENSE). The wordlist is by the Electronic Frontier
Foundation, unmodified, under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

---
name: sixwords
description: Help someone create a strong passphrase without the agent ever seeing it. Use when a person needs a master password for a password manager, or a passphrase for a device, disk or backup, or asks you to make up a password they will have to remember or write down.
---

# Help someone make a passphrase

Never make up a passphrase yourself. Text you generate is predictable, even when
it looks random. Never see the real one either, because this conversation may be
stored.

1. **Check that they need one.** This is for secrets that can't live in a
   password manager, such as its master password, a computer login or disk
   encryption. For ordinary accounts, have their password manager generate the
   password.

2. **Ask them to run this in their own terminal.** Don't run it for them, and
   don't use `--pipe`.

   ```
   uvx --from git+https://github.com/n-deshpande/sixwords sixwords
   ```

   If they don't have uv or aren't comfortable in a terminal, don't make them
   set it up. Their password manager's passphrase generator, set to six random
   words, does the same job.

3. **Have them write it on paper** and check each word. They should keep the
   paper where they keep a passport, not in a photo, note or email.

4. **Have them set it, then test it** by locking and unlocking with the paper in
   hand. They should do this before closing the terminal or relying on it.

5. **Have them close the terminal window.**

If they paste the passphrase into the chat, tell them it is no longer private and
have them start again with a new one.

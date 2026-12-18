"""Cat's Out-of-Office entry.

Writes one funny one-line out-of-office auto-reply, as set up by a cat
while its owner is away on vacation, to /output/entry.txt.
Gate (from RULES.txt): UTF-8 text of 1 to 200 characters,
not only white space.
"""

import os

# The joke: polite auto-reply manners, then the cat reveals it has
# "filed" the message the only way a cat files anything — buried in
# the litter box — leaving the returning human to dig through it,
# exactly as people dig through a post-vacation inbox. 138 characters.
ENTRY = (
    "Thank you for your email. My human is on vacation, so I've buried "
    "your message in the litter box for them to dig through when they return."
)


def main() -> None:
    # Enforce the RULES.txt gate before writing anything.
    assert isinstance(ENTRY, str)
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} outside 1-200"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be one line"
    ENTRY.encode("utf-8")  # raises if not encodable as UTF-8

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

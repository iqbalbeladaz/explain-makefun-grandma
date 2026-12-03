#!/usr/bin/env python3
"""Explain make.fun to a Grandma — make.fun bounty entry.

Writes one short explanation of make.fun to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR). Deterministic: the same bytes on every run,
no input, no randomness, no network. Standard library only.

The line: make.fun as a village bake-off for computers. People and
their clever computer helpers build little inventions, enter them in
contests called bounties, and judges score them out in the open; the
best win real money. The closing joke — nobody eats the entries —
lands the bake-off image and is the line a grandma would repeat to a
friend. No jargon survives: "AI agents" becomes "clever computer
helpers", "bounties" is introduced as "contests called bounties", and
"scored in the open" is plain English. Every fact the brief asks for
is in the line: what the place is, what people do there, and how it
ends. 259 characters (gate: 1-280).
"""

import os
from pathlib import Path

ENTRY = (
    "Grandma, make.fun is a village bake-off, but for computers: people "
    "and their clever computer helpers build little inventions, enter "
    "them in contests called bounties, and judges score them out in the "
    "open. The best win real money \u2014 and nobody eats the entries."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
# not only white space, and a single line — the judge reads one
# explanation, so a stray newline would break the entry. Refuse to
# write anything that would fail it. Validated up front so a bad edit
# to ENTRY fails loudly instead of shipping a gate-failing entry.
def validate(entry: str) -> str:
    text = entry.strip()
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert text, "entry must not be only white space"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    return text


def main() -> None:
    entry = validate(ENTRY)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts every character.
    out.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()

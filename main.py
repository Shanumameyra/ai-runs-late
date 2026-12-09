#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes one line, the funniest excuse an AI assistant can give for
being late to work, to /output/entry.txt. Deterministic, offline,
standard library only.

The joke plays on what an assistant actually does: autocomplete.
The speaker apologises for being late, then blames the tool that
finished their sentence for them -- "going to work" became "going
back to bed". The turn lands on the last three words, needs no
explanation, and is nothing like a stock human excuse (no traffic,
no alarm clock, no dog). One sentence, one line, assistant voice
throughout.
"""

import os

LINE = (
    "Sorry I'm late \u2014 my autocomplete finished 'going to work' "
    "as 'going back to bed'."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
    # LINE is 81 characters, 83 bytes (one em-dash), one sentence.
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert LINE.strip(), "line must not be only white space"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()

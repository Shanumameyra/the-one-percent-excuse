"""The One Percent Excuse — make.fun entry.

Writes one line (1-200 characters) to /output/entry.txt: the excuse a
laptop gives as it dies at one percent battery, spoken by the laptop
itself in the first person.

The line is a deadpan twist on the one-percent warning: it was never a
warning at all, it was the laptop's notice period — and the laptop has
just resigned, mid-sentence, at the very moment it dies. Deterministic
and offline: no input, no network, no randomness — the same line
every run.
"""

import os

# The entry: one line, one sentence of resignation, no hashtag, no
# stage direction, no second sentence. The em dash is the beat where
# the warning turns into the resignation.
LINE = (
    "That one percent wasn't a warning — it was my notice period, "
    "and I just resigned mid-sentence."
)

OUTPUT_PATH = "/output/entry.txt"
LOCAL_FALLBACK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")


def main() -> None:
    """Write the entry line exactly, with no trailing newline."""
    text = LINE
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        path = OUTPUT_PATH
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        # Local runs without a writable /output (e.g. dev machine): same bytes.
        os.makedirs(os.path.dirname(LOCAL_FALLBACK), exist_ok=True)
        path = LOCAL_FALLBACK
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()

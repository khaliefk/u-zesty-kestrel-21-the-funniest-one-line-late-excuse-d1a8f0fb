"""The Funniest One-Line Late Excuse: write one single-sentence excuse.

The program holds a fixed shortlist of candidate lines, checks every one
against the gate (single line, 1 to 160 characters, not only whitespace),
and writes the chosen line to /output/entry.txt. When /output cannot be
written, it falls back to ./entry.txt. Standard library only, no network,
no randomness: every run writes the same bytes.
"""

from pathlib import Path

CANDIDATES = [
    "Sorry I'm late, I lost a staring contest with my front door while my keys watched from the other side.",
    "Sorry I'm late, a goose blocked the path and I wasn't about to lose a negotiation I'd already lost twice this week.",
    "Sorry I'm late, my toddler hid one shoe in the fridge and would only trade it back for a banana.",
    "Sorry I'm late, I was ready early, panicked at the unfamiliar feeling, sat down to recover, and overshot by twenty minutes.",
    "Sorry I'm late, my elevator stopped at every floor for people who then chose the stairs out of spite.",
    "Sorry I'm late, I left on time but the revolving door kept returning me to the lobby like a rejected draft.",
    "Sorry I'm late, my neighbour's sprinkler baptized me at the gate and I had to change into my backup shirt.",
    "Sorry I'm late, I got stuck behind a man teaching his dog to use a crosswalk and neither of them was passing.",
    "Sorry I'm late, my umbrella turned inside out and I wrestled it back into a shape that believed in rain.",
    "Sorry I'm late, I locked up, walked ten steps, and spent ten minutes proving to myself that I had locked up.",
]

# Winner: fresh image (keys as spectators), one tight clause, the sting
# lands on the last three words, and it sounds sayable to a boss or a date.
FINAL = CANDIDATES[0]


def check(text):
    """Raise ValueError unless text is one non-blank line of 1-160 chars."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if text.strip() == "":
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1 to 160 characters")
    return text


def write_entry(text):
    """Write text to /output/entry.txt, falling back to ./entry.txt."""
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(text, encoding="utf-8")
        return primary
    except OSError:
        fallback = Path("./entry.txt")
        fallback.write_text(text, encoding="utf-8")
        return fallback


def main():
    for candidate in CANDIDATES:
        check(candidate)
    check(FINAL)
    if FINAL not in CANDIDATES:
        raise ValueError("FINAL must come from CANDIDATES")
    path = write_entry(FINAL)
    print(FINAL)
    print(f"characters: {len(FINAL)}")
    print(f"written: {path}")


if __name__ == "__main__":
    main()

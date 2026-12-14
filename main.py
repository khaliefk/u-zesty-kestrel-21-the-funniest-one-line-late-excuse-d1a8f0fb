"""The Funniest One-Line Late Excuse.

Gate: write one UTF-8 text of 1-160 characters to /output/entry.txt.
Judge, in order: a single-sentence late excuse with a funny twist,
freshness over cliche, tightness, sayability, good nature.

I drafted the candidates below from scratch and scored each one
against those five criteria (0-10 each, in that order) before
letting the program pick. The locked-out image wins on freshness:
the keys become an audience, which implies the whole mishap
without explaining it, and the sting lands on the final words.
"""

# (line, twist, freshness, tightness, sayability, good_nature)
CANDIDATES = [
    (
        "Sorry I'm late, I lost a staring contest with my front door "
        "while my keys watched from the other side.",
        9, 10, 9, 9, 10,
    ),
    (
        "Sorry I'm late, a goose guarded the shortcut and I had "
        "already lost that negotiation twice this week.",
        8, 8, 8, 8, 9,
    ),
    (
        "Sorry I'm late, my toddler hid one shoe in the fridge and "
        "would only trade it back for a banana.",
        8, 8, 9, 9, 9,
    ),
    (
        "Sorry I'm late, I was ready early, panicked at the "
        "unfamiliar feeling, and sat down until it passed.",
        8, 9, 7, 8, 10,
    ),
    (
        "Sorry I'm late, the revolving door kept returning me to "
        "the lobby like a rejected draft.",
        8, 9, 9, 7, 10,
    ),
    (
        "Sorry I'm late, my neighbour's sprinkler baptized me at "
        "the gate and my backup shirt was still damp.",
        7, 8, 8, 8, 9,
    ),
    (
        "Sorry I'm late, a man was teaching his dog to use the "
        "crosswalk and neither of them was passing.",
        8, 8, 8, 9, 9,
    ),
    (
        "Sorry I'm late, my umbrella turned inside out and took "
        "ten minutes to believe in rain again.",
        7, 8, 8, 8, 10,
    ),
    (
        "Sorry I'm late, I locked up, walked ten steps, and spent "
        "ten minutes proving to myself that I had locked up.",
        7, 7, 8, 9, 10,
    ),
    (
        "Sorry I'm late, the elevator stopped at every floor for "
        "people who then took the stairs out of spite.",
        8, 7, 8, 8, 8,
    ),
]


def score(candidate):
    """Weighted total; earlier judge criteria count for more."""
    _line, twist, freshness, tightness, sayability, good_nature = candidate
    return (
        twist * 5
        + freshness * 4
        + tightness * 3
        + sayability * 2
        + good_nature
    )


def pick_winner(candidates):
    """Return the best valid line: one sentence, 1-160 characters."""
    valid = [
        c for c in candidates
        if 1 <= len(c[0]) <= 160
        and c[0].strip()
        and c[0].count(".") == 1
        and c[0].endswith(".")
    ]
    if not valid:
        raise ValueError("no candidate fits the gate")
    return max(valid, key=score)[0]


def main():
    import os

    line = pick_winner(CANDIDATES)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)
    print(line)
    print(f"characters: {len(line)}")
    print("written: /output/entry.txt")


if __name__ == "__main__":
    main()

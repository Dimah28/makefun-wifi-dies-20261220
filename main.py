"""Backup-plan sentence for a dead Wi-Fi, written to entry.txt."""

# SPDX-License-Identifier: MIT

import os

# Why this line, against the brief in order: it states a plan, not a
# mood -- go next door and ask for asylum. The surprise is social, not
# technical: six years beside these people and the outage is what
# finally forces an introduction. The last clause reframes the
# narrator as a stray animal hoping the neighbor's router adopts him,
# which is the part a listener repeats. One sentence throughout, no
# links or names, and every clause earns its place read aloud.
# 140 characters of the 240 allowed; the spare room stays spare.
PARTS = (
    "When the Wi-Fi dies, I knock next door,",
    "introduce myself after six years of living beside them,",
    "and ask if their router is taking in strays.",
)
SENTENCE = " ".join(PARTS)


def check(sentence):
    """Refuse anything the gate or the brief would refuse."""
    if not 1 <= len(sentence) <= 240:
        raise ValueError(len(sentence))
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("not one sentence")
    if not sentence.isascii() or "  " in sentence:
        raise ValueError("spacing or encoding")
    for beat in ("Wi-Fi dies", "six years", "strays"):
        if beat not in sentence:
            raise ValueError(beat)


def main():
    check(SENTENCE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()

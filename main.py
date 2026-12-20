"""Emit the one-sentence Wi-Fi backup plan to entry.txt."""

# SPDX-License-Identifier: MIT

from os import environ, makedirs
from os.path import join

# The joke is social: six years next door without an introduction,
# and a dead router finally supplies the excuse to knock. Calling
# myself a stray turns a password request into an adoption plea,
# which is the image that sticks. The gate allows 240 characters;
# this stays well inside it so nothing feels padded.
CLAUSES = [
    "When the Wi-Fi dies, I knock next door,",
    "introduce myself after six years of living beside them,",
    "and ask if their router is taking in strays.",
]
ENTRY = " ".join(CLAUSES)


def validate(text):
    """Guard the format rules before anything is written."""
    if len(text) < 1 or len(text) > 240:
        raise ValueError("length outside the gate")
    if text.count(".") != 1:
        raise ValueError("exactly one full stop required")
    if not text.endswith("."):
        raise ValueError("sentence must end with a full stop")
    if "  " in text or text != text.strip():
        raise ValueError("spacing is not clean")
    if not text.isascii():
        raise ValueError("plain ASCII only")


def run():
    validate(ENTRY)
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    makedirs(out_dir, exist_ok=True)
    with open(join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    run()

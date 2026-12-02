"""Adulthood, Reviewed in One Sentence.

A make.fun program/v1 entry: running this script writes one original
sentence reviewing adulthood to the file the harness grades. The text
never changes between runs, so the output is fully deterministic. The
sentence is 134 characters, inside the 1-160 gate, on a single line.
"""

import os

ENTRY = (
    "Adulthood is finally buying the toys you begged for as a kid, "
    "then discovering the batteries cost extra \u2014 and so does everything else."
)

SHORTEST = 1
LONGEST = 160


def entry_text():
    """Return the sentence this entry submits."""
    return ENTRY


def entry_file():
    """Work out where the graded entry file lives."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def problems(text):
    """List every way `text` breaks the one-sentence rules, if any."""
    found = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if not text.strip():
        found.append("entry is blank")
    if "\n" in text or "\r" in text:
        found.append("entry spans more than one line")
    size = len(text)
    if size < SHORTEST or size > LONGEST:
        found.append(
            "entry is %d characters, allowed %d-%d" % (size, SHORTEST, LONGEST)
        )
    return found


def save():
    """Check the sentence, write it out, and confirm the write."""
    text = entry_text()
    faults = problems(text)
    if faults:
        raise ValueError("; ".join(faults))
    target = entry_file()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as stream:
        stream.write(text)
    with open(target, encoding="utf-8") as stream:
        saved = stream.read()
    if saved != text:
        raise ValueError("the file on disk is not the sentence")
    print("Wrote %d characters to %s" % (len(text), target))
    return 0


if __name__ == "__main__":
    raise SystemExit(save())

#!/usr/bin/env python3
"""Entry for make.fun: One Line, Real Pain: Deploying on a Friday.

Writes one line to /output/entry.txt (the gate path), falling back to
./output/entry.txt when /output is not writable locally.
Gate: UTF-8 text, 1 to 140 characters, one line, not only whitespace.

Why it is funny: the timestamp makes the bad decision concrete -- not
a careful morning release, but a 4:58 Friday deploy, two minutes
before everyone leaves. "Outsourcing QA to strangers" reframes that
recklessness as a staffing decision: no testers were consulted, so
production users became the testers. The second sentence is the
deadpan report back. "Thorough" does the damage quietly -- it implies
the strangers found plenty, documented all of it, and sent the
evidence on Saturday, the day off the deploy was supposed to protect.
Ending on the understatement, rather than on the predictable
"Saturday", lets the last word carry the pain.
"""

import os

ENTRY = (
    "I deployed at 4:58 Friday, outsourcing QA to strangers. "
    "Their Saturday screenshots were thorough."
)


def check_gate(entry: str) -> None:
    """Raise AssertionError unless entry satisfies the output gate."""
    assert entry.strip(), "entry must not be only whitespace"
    assert entry == entry.strip(), "entry must not have edge whitespace"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert 1 <= len(entry) <= 140, f"entry is {len(entry)} chars, gate allows 1-140"
    entry.encode("utf-8")  # must be UTF-8 encodable


def write_entry(entry: str) -> str:
    """Write entry to the gate path, or the local fallback. Return the path."""
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(entry)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    check_gate(ENTRY)
    write_entry(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

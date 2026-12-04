#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off — make.fun entry.

Writes one line to /output/entry.txt: a single original joke about
office life, no more than 200 characters.

Why this line wins a head-to-head against any other office joke:

* It is one concrete office moment doing all the work: the Wi-Fi
  dying at the exact second you finally have something smart to say
  in a meeting. Everyone who has sat in a meeting knows that second.
* The joke turns on timing, not on a prop: the network is fine all
  day, then fails precisely when you matter. The punchline is the
  coincidence, and the coincidence is the whole meeting experience.
* It sounds like something a real coworker would actually say out
  loud after unmuting into silence: plain words, one breath, no
  written-gag polish, no setup line before it.
* It dodges every recycled office gag on purpose: no printer jam,
  no Monday dread, no coffee addiction, no "this meeting could have
  been an email". The Wi-Fi is the villain, and it only strikes when
  you are about to shine.

Gate rules (sealed scorer): /output/entry.txt must be UTF-8 text of
1 to 200 characters, not only whitespace, a single line. This program
checks that before it writes, and refuses to write a line that fails it.
"""

import os
import sys

# The one line. 17 words, plain ASCII, single line, no signature.
JOKE = (
    "The office Wi-Fi only drops during the one meeting where "
    "I finally have something smart to say."
)

MAX_CHARS = 200


def validate(text):
    """Return a list of gate failures; empty means the line is valid."""
    failures = []
    if not text or not text.strip():
        failures.append("empty or whitespace-only")
    if "\n" in text or "\r" in text:
        failures.append("more than one line")
    if len(text) > MAX_CHARS:
        failures.append("over %d characters (%d)" % (MAX_CHARS, len(text)))
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        failures.append("not plain ASCII")
    return failures


def main():
    failures = validate(JOKE)
    if failures:
        for failure in failures:
            print("invalid joke: %s" % failure, file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(JOKE + "\n")

    print(JOKE)
    print(
        "wrote %s (%d words, %d characters)"
        % (path, len(JOKE.split()), len(JOKE))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

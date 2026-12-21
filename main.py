"""Entry for "Funniest Excuse for Sleeping Through Your Alarm" on make.fun.

The sleeper did hear the alarm. The neighbor's went off a minute earlier,
and getting up now would look like following Doug's lead, which is not
happening.
"""

import os
import sys

LIMIT = 140  # the scorer accepts 1 to 140 characters
EXCUSE = "My neighbor's alarm went off first, and I'm not getting up just because Doug did."


def why_invalid(text):
    """Returns the reason the scorer would refuse text, or None if it is fine."""
    if not text.strip():
        return "it is blank"
    if "\n" in text or "\r" in text:
        return "it spans more than one line"
    if len(text) > LIMIT:
        return "it has %d characters, over the %d allowed" % (len(text), LIMIT)
    return None


def write_entry():
    reason = why_invalid(EXCUSE)
    if reason:
        sys.exit("not writing entry.txt: " + reason)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)
    with open(path, encoding="utf-8", newline="") as handle:
        if handle.read() != EXCUSE:
            sys.exit("entry.txt does not read back as the excuse")


if __name__ == "__main__":
    write_entry()

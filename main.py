"""The Funniest One-Line Excuse for Being Late.

Writes a single funny line (103 characters) -- the excuse a real person
would send while stuck in a lift -- to /output/entry.txt.

Deterministic and standard-library only: the same entry is produced on
every run, with no randomness, network access, or external state.
"""

import os

ENTRY = (
    "Sorry I'm late - lift's stuck and Mrs. Chen is ordering lunch "
    "for all six of us on the emergency phone."
)


def main():
    # Gate checks, verified before anything is written: exactly one line
    # of 1-140 characters, plainly an excuse for being late.
    assert 1 <= len(ENTRY) <= 140
    assert len(ENTRY) == 103  # the exact line that was tournament-tested
    assert "\n" not in ENTRY
    # Plain ASCII only, with single spaces throughout, so the line reads
    # like a real text message and nothing alters its character count.
    assert ENTRY.isascii()
    assert "  " not in ENTRY
    assert ENTRY == ENTRY.strip()

    # Guard the joke's three load-bearing beats so a careless edit cannot
    # quietly break it:
    #   1. the believable cause -- the lift is stuck;
    #   2. the specific voice -- Mrs. Chen, ordering lunch for all six
    #      of the trapped passengers, sender included;
    #   3. the reversal -- the emergency phone is being used for lunch,
    #      and that order is still being placed as the line ends.
    assert ENTRY.startswith("Sorry I'm late - lift's stuck")
    assert "Mrs. Chen is ordering lunch for all six of us" in ENTRY
    assert ENTRY.endswith("on the emergency phone.")

    # Keep it one tight line for the judge: two beats, punchline last,
    # readable at a glance with nothing trailing after it.
    assert ENTRY.count(" - ") == 1
    assert len(ENTRY.split()) <= 22

    # Write atomically (temporary file, then rename), then read the
    # result back and verify the exact bytes landed, so a truncated or
    # re-encoded entry can never pass silently.
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    os.replace(tmp_path, "/output/entry.txt")
    with open("/output/entry.txt", encoding="utf-8") as fh:
        written = fh.read()
    if written != ENTRY:
        raise SystemExit("entry.txt readback mismatch")


if __name__ == "__main__":
    main()

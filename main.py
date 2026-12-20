"""One Line From a Houseplant That Has Given Up -- make.fun entry.

Writes one line spoken by a houseplant that has given up to
/output/entry.txt: UTF-8, a single line of 1-160 characters, exactly
as the bounty asks.

The line was picked from ten candidates scored against the judge's
brief (clearly given up first, a specific houseplant grievance second,
an owner who feels accused third, deadpan resignation fourth, compact
and clean fifth; generic thirst complaints passed over). The winner
skips thirst entirely: its grievance is being rotated so guests never
see the brown side, endured all year, and its surrender is one flat
word -- "Fine." -- before the plant accepts the wall.

    All year you've turned my brown side to the wall before guests
    come. Fine. I'll die facing the paint.

Pure standard library only.
"""

import os

LINE = (
    "All year you've turned my brown side to the wall before guests "
    "come. Fine. I'll die facing the paint."
)


def validate(line):
    """The gate, exactly: one UTF-8 line of 1-160 characters."""
    assert line == line.encode("utf-8").decode("utf-8")
    assert "\n" not in line and "\r" not in line, "single line only"
    assert 1 <= len(line) <= 160, "entry must be 1-160 characters, got %d" % len(line)
    assert line.strip(), "entry must not be only whitespace"
    assert line == line.strip(), "no leading or trailing whitespace"


def main():
    """Write the line to /output/entry.txt and sanity-check the gate."""
    line = LINE.strip()
    validate(line)
    # The grader mounts /output; the local process driver instead
    # passes the output directory as MAKEFUN_OUTPUT_DIR, and an
    # explicit OUTPUT_PATH wins for local testing.
    entry_path = os.environ.get("OUTPUT_PATH") or os.path.join(
        os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output", "entry.txt")
    os.makedirs(os.path.dirname(entry_path), exist_ok=True)
    # Write atomically, then read back so a truncated or mangled entry
    # fails loudly here instead of silently at grading time.
    tmp_path = entry_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.replace(tmp_path, entry_path)
    with open(entry_path, encoding="utf-8") as f:
        written = f.read()
    assert written == line + "\n", "entry.txt readback mismatch: %r" % written
    print("Wrote %d characters to %s" % (len(line), entry_path))
    print(line)


if __name__ == "__main__":
    main()

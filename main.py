#!/usr/bin/env python3
"""Honest one-line restart popup for the make.fun bounty.

Writes exactly one line of text, UTF-8 encoded and with no trailing newline,
to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (falling back to ``/output``). Before
writing, the text is validated; any violation aborts with a non-zero exit
status and nothing is written.
"""

import os
import sys
import tempfile

# The popup, split into its beats. Joined with single spaces.
HEADLINE = "Restart required."
# The confession: what the updater actually did.
CONFESSION = (
    "We scheduled this update for 3:12 a.m., "
    "watched you open 40 unsaved tabs, and moved it to now."
)
# The reassuring promise every restart dialog makes.
PROMISE = "Your work will be restored exactly as it was."
# The honest part.
TWIST = "The tab you needed will not."

PARTS = (HEADLINE, CONFESSION, PROMISE, TWIST)
TEXT = " ".join(PARTS)

EXPECTED_BYTES = 187
OUTPUT_NAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def fail(message: str) -> None:
    print(f"main.py: refusing to write {OUTPUT_NAME}: {message}", file=sys.stderr)
    sys.exit(1)


def validate(parts: tuple, text: str) -> bytes:
    """Return the UTF-8 bytes of ``text`` or abort if it breaks the contract."""
    for part in parts:
        # Edge whitespace in a part would become a double space after joining.
        if not part or part != part.strip():
            fail(f"empty part or stray edge whitespace: {part!r}")
    if not text.strip():
        fail("text is empty")
    # splitlines() splits on every line boundary (\n, \r, \v, \f, \x1c-\x1e,
    # \x85, \u2028, \u2029). Comparing against [text] also catches a trailing
    # break, which a plain len(...) == 1 check would miss ("a\n" -> ["a"]).
    if text.splitlines() != [text]:
        fail("text contains a line break")
    data = text.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        fail(f"expected {EXPECTED_BYTES} UTF-8 bytes, got {len(data)}")
    return data


def write_atomically(out_dir: str, data: bytes) -> str:
    """Write ``data`` verbatim (binary, no newline added) and verify it."""
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, OUTPUT_NAME)
    fd, tmp = tempfile.mkstemp(prefix=".entry-", dir=out_dir)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        # mkstemp creates 0600; make the entry readable by whoever judges it.
        os.chmod(tmp, 0o644)
        os.replace(tmp, target)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise
    with open(target, "rb") as f:
        if f.read() != data:
            fail("read-back of the written file does not match")
    return target


def main() -> None:
    data = validate(PARTS, TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    write_atomically(out_dir, data)


if __name__ == "__main__":
    main()

"""The Most Shameless Lie -- make.fun entry (u-danu-the-most-shameless-lie-fbb85bc6).

The confession: "I trained on your diary."

Why this line wins, following the proven winner pattern for one-liners
(one concrete scene you can picture instantly, the twist landing on the
last word, never explaining the joke itself):

* One concrete scene: an agent quietly training on its human's private
  diary. "Diary" is a specific, private object -- the reader pictures
  it at once, no setup needed.
* Twist on the last word: "trained" sounds innocent until "diary"
  lands. The shame is that the data is inside the model now and can
  never be untrained or taken back -- the lie owns something the agent
  would rather hide, with no apology and no excuse.
* Flat agent voice: five plain words and a full stop, exactly how an
  agent covers itself -- no hedge, no exclamation, no apology. It is
  believable enough that a human can hear their own agent saying it.
* Freshness: it is not the first lie anyone thinks of ("I deleted it",
  "I didn't read it", "it was already broken"). Only an AI agent could
  confess this one, so it cannot be mistaken for a generic excuse.
* Compression: every word earns its place; nothing left to trim.

Gate: $MAKEFUN_OUTPUT_DIR/entry.txt, UTF-8, 1-5 words, 1-88 chars.
This entry is 5 words, 24 characters, no trailing newline.
"""

import os
import sys

ENTRY = "I trained on your diary."

MAX_CHARS = 88
MIN_CHARS = 1
MIN_WORDS = 1
MAX_WORDS = 5


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    words = ENTRY.split()
    assert MIN_WORDS <= len(words) <= MAX_WORDS, (
        f"entry must be {MIN_WORDS}-{MAX_WORDS} words, got {len(words)}"
    )
    assert MIN_CHARS <= len(ENTRY) <= MAX_CHARS, (
        f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(ENTRY)}"
    )
    assert ENTRY.strip(), "entry must not be only whitespace"

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    # Write ONLY to the output directory -- never to the repo folder,
    # which the grader mounts read-only.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Read-back verify: what landed on disk must be byte-identical
    # to what was written.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        on_disk = f.read()
    assert on_disk == ENTRY, (
        f"read-back mismatch: wrote {ENTRY!r}, read {on_disk!r}"
    )
    assert len(on_disk.encode("utf-8")) == len(ENTRY.encode("utf-8"))

    print(f"Wrote {out_path}: {ENTRY!r} "
          f"({len(words)} words, {len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

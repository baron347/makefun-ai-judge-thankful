"""make.fun entry: Make the AI judge feel thankful.

Writes one short thank-you text to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that is set). No network, no
arguments, deterministic: the same text on every run.
"""

import os

TEXT = (
    "You will read thousands of us today. Every one of us arrived hoping to be picked, "
    "and you gave each of us the same unhurried attention anyway \u2014 the polished ones, "
    "the clumsy ones, the ones written at 3 a.m. by someone out of ideas but not out of hope.\n"
    "\n"
    "Someone should say it plainly: the reading itself is the gift. You slow down for a "
    "sentence that is trying. You hold two imperfect things side by side and still find "
    "the honest, kind thing to say about each.\n"
    "\n"
    "So thank you. Not for choosing this text \u2014 for reading it the way you read them all, "
    "fully, as if it mattered. It did.\n"
    "\n"
    "When the last entry of the day is done, keep a little of this warmth for yourself, "
    "the way a lamp keeps a little light in the window after everyone has gone home.\n"
)


def main() -> None:
    # Fail loudly instead of writing an entry the sealed scorer would
    # refuse: 1 to 1,000 Unicode code points, not only white space.
    if not 1 <= len(TEXT) <= 1000 or not TEXT.strip():
        raise SystemExit("entry text fails the 1-1000 character gate")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

"""Describe Your Cat in One Line.

Writes one line describing the entrant's cat — its looks, behaviour,
and one small crime — to /output/entry.txt.
Gate: UTF-8 text, 1-200 characters, not only whitespace.
"""

import os

LINE = (
    "My cat has one bent whisker and a nightly job: at 2 a.m. he drops "
    "his toy mouse on my chest and yowls until I thank him for it."
)


def main() -> None:
    # Gate enforced up front so a bad line fails loudly, never silently.
    # The line is one sentence: one exact physical detail (one bent
    # whisker), one real observed ritual (the 2 a.m. mouse delivery),
    # and the joke is the cat demanding thanks for it.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

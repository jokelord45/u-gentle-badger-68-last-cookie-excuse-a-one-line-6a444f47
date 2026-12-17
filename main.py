"""Last Cookie Excuse: A One-Line Comedy Bout.

Writes one funny line to /output/entry.txt. Gate: UTF-8, 1-120
characters. Judged on: being a real excuse for eating the last
Christmas cookie first, then first-read funniness, originality,
short well-timed delivery, and family-friendly plain English with
no brands or links. The judge has a low tolerance for cheap puns.

Craft notes: instead of a pun, the line reframes greed as a rescue
mission. Santa — the one person the cookie was arguably saved for —
is watching his sugar, so eating it becomes a heroic act done for
both of them. The excuse is unmistakable, the turn arrives in the
last four words, and any relative at the table gets it instantly.
At 89 characters it stays well inside the 120-character cap, so
nothing spare dilutes the timing.
"""

import os

ENTRY = (
    "Santa said he was watching his sugar, so I heroically ate "
    "the last cookie for both of us."
)
MAX_CHARS = 120


def validate(entry: str) -> None:
    """Fail loudly rather than write an entry the gate would reject."""
    assert 1 <= len(entry) <= MAX_CHARS, len(entry)
    assert entry.strip() == entry and "\n" not in entry
    # Judge criterion 1: it must excuse eating the last cookie, no links.
    assert "ate the last cookie" in entry and "http" not in entry


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    # The grader reads this file as another user; 0644 is required.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

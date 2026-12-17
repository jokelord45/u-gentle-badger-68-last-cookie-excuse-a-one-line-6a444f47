"""Write one funny, family-friendly excuse for eating the last Christmas cookie (120 chars max)."""
import os

ENTRY = 'Santa said he was watching his sugar, so I heroically ate the last cookie for both of us.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert '\n' not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

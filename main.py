"""Adulthood, Reviewed in One Sentence.

Writes one 120-character product review of being an adult to entry.txt.
Standard library only, no network, no reads outside the repo.
Deterministic: every run writes the exact same bytes.
"""

import os

ENTRY = (
    "One star. Adulthood promised freedom but delivered bills, laundry, "
    "and a back that hurts for reasons nobody can explain."
)


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def validate(entry: str) -> None:
    """Gate mirror: 1-160 chars, one line, no leading/trailing blank."""
    if not 1 <= len(entry) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if "\n" in entry or entry != entry.strip():
        raise ValueError("entry must be a single trimmed line")


def main() -> None:
    validate(ENTRY)
    with open(output_path(), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

"""Quantum One-Liner Sprint entry.

Writes exactly one funny line, spoken by a quantum computer, to
/output/entry.txt for the judge.
"""

from pathlib import Path

LINE = (
    "I keep a diary but never reread it: checking yesterday collapses "
    "it into the one version where I said that thing out loud."
)


def main() -> None:
    if not 1 <= len(LINE) <= 280:
        raise ValueError("entry line must be 1 to 280 characters")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    out.chmod(0o644)


if __name__ == "__main__":
    main()

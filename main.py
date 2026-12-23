#!/usr/bin/env python3
"""One text from an empty mug at 3 PM, begging for a refill."""

from pathlib import Path

MESSAGE = (
    "It's 3 PM. Your mug here. I'm empty, I'm dramatic, and I just "
    "taught the spoon to say 'neglect.' Refill me before it learns "
    "'lawyer.'"
)


def output_path() -> Path:
    """Prefer the grader's /output, fall back next to this script."""
    grader_dir = Path("/output")
    try:
        grader_dir.mkdir(parents=True, exist_ok=True)
        probe = grader_dir / ".write-test"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return grader_dir / "entry.txt"
    except OSError:
        local_dir = Path(__file__).resolve().parent / "output"
        local_dir.mkdir(parents=True, exist_ok=True)
        return local_dir / "entry.txt"


def main() -> None:
    path = output_path()
    path.write_text(MESSAGE + "\n", encoding="utf-8")
    print(MESSAGE)


if __name__ == "__main__":
    main()

"""Emit the one-line verdict of a phone battery at three percent.

The whole entry is a single sentence, so the program's job is simply
to place that sentence, unchanged, where the grader looks for it.
"""

import os
from pathlib import Path

# Twenty-five words, one breath, no mercy: the soup got six angles,
# the charger got ignored, and the walk home is no longer my problem.
VERDICT = (
    "You spent my last 20% filming your soup from six angles; "
    "I'm at 3% now, so the walk home is between you and your memory."
)


def output_folder() -> Path:
    """Prefer the grader's output directory; fall back to this script."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return Path(chosen)
    return Path(__file__).resolve().parent


def main() -> None:
    folder = output_folder()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(VERDICT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

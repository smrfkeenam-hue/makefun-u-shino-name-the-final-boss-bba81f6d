import os
from pathlib import Path

# Name the Final Boss: one original name, one to three words, nothing else.
# Revised from "Mother of Endings": the abstract noun gave finality but no
# picture. "Mother of Teeth" keeps the source-of-all menace and adds a
# concrete, devouring image a player can repeat days later — epic aloud,
# memorable, unmistakably a last encounter, and not a familiar fantasy
# or sci-fi blend.
ENTRY = "Mother of Teeth"


def main() -> None:
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

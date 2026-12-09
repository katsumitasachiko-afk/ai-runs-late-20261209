"""Read sentence.txt, validate one line of 1-140 chars, and write it to the output path."""

import os
from pathlib import Path


SOURCE_PATH = Path(__file__).resolve().with_name("sentence.txt")
OUTPUT_PATH = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    sentence = SOURCE_PATH.read_text(encoding="utf-8")
    if not 1 <= len(sentence) <= 140:
        raise ValueError("The sentence must contain 1–140 characters.")
    if not sentence.strip():
        raise ValueError("The sentence must contain non-whitespace text.")
    if sentence.splitlines() != [sentence]:
        raise ValueError("The sentence must occupy exactly one line without line breaks.")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(sentence.encode("utf-8"))
    OUTPUT_PATH.chmod(0o644)


if __name__ == "__main__":
    main()

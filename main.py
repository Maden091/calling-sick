import os
from pathlib import Path

MIN_WORDS = 12
MAX_WORDS = 14
EXCUSE_LINE = "I tried fixing the sink myself and now my hallway has international waters."


def validate_line(line: str) -> str:
    cleaned = line.strip()
    if not cleaned or "\n" in cleaned:
        raise ValueError("Excuse must be a single non-empty line.")
    word_count = len(cleaned.split())
    if not (MIN_WORDS <= word_count <= MAX_WORDS):
        raise ValueError(
            f"Expected {MIN_WORDS}-{MAX_WORDS} words, got {word_count}."
        )
    return cleaned


def resolve_output_path() -> Path:
    raw_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    out_dir = Path(raw_dir) if raw_dir else Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.txt"


def main() -> None:
    line = validate_line(EXCUSE_LINE)
    output_path = resolve_output_path()
    output_path.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()

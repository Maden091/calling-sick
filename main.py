import os
from pathlib import Path

EXCUSE = "I accidentally merged into a funeral procession and feel obligated to bury Gerald."


def main() -> None:
    raw_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    output_dir = Path(raw_dir or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(f"{EXCUSE}\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()

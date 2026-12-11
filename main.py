import os
from pathlib import Path

ENTRY = "refactor: happily moved all 214 loose functions into utils.py so the whole app lives in one file, plus 214 fresh circular imports and one outage"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

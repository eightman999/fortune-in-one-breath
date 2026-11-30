import os
from pathlib import Path

FORTUNE = "Close the tab you keep reopening; the life you want is not behind it."


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(FORTUNE + "\n")


if __name__ == "__main__":
    main()

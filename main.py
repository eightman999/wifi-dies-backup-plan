import os
from pathlib import Path

TEXT = "When the Wi-Fi dies, we light candles, sit in a circle, and take turns describing memes from memory like grandparents retelling the war."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

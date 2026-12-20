import os
from pathlib import Path

TEXT = "When the Wi-Fi dies I light a candle, gather the family in one room, and we take turns describing memes we half remember until someone cries laughing."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

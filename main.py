"""Write one loading-screen tip for surviving everyday adult life."""

import os
from pathlib import Path

TIP = "Tip: That clothes-covered chair isn't storage; it's your wardrobe, still loading."


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TIP + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

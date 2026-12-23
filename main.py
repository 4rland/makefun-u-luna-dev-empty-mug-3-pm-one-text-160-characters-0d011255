#!/usr/bin/env python3
"""Write one text from an empty coffee mug at 3 PM asking for a refill."""

from pathlib import Path

TEXT = (
    "It's 3:03pm. Still parched. The plant got water, your phone got "
    "charged, I got a ring stain. Refill me before I elope with the kettle."
)


def main() -> None:
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("./output")
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()

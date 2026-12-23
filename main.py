#!/usr/bin/env python3
"""Write the empty mug's 3 PM text to the harness output file."""

from pathlib import Path

ENTRY = (
    "hey, your mug. empty since 10, i'm a pen holder with a coffee stain. "
    "it's 3 \u2014 refill me and i'll stop telling the kettle you're seeing other drinks."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    # Guard the pour: one dry little line, never blank, never over the rim.
    if not ENTRY.strip() or "\n" in ENTRY or not 1 <= len(ENTRY) <= 160:
        raise SystemExit("mug text spilled outside its one-line limit")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

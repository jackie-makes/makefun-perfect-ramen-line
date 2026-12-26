#!/usr/bin/env python3
"""Write the one-line ramen recipe entry to /output/entry.txt."""
from pathlib import Path

LINE = (
    "Simmer chicken backs, ginger in 1.2L water 45 min, strain over 2 tbsp soy "
    "and 1 tbsp miso, whisk in 1 tbsp tahini for paitan cream, add fresh ramen "
    "boiled 90 sec, top with ajitama, chashu, scallion."
)


def main() -> int:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.endswith(".")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

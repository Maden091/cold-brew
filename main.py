import os
import re
from pathlib import Path

RECIPE = (
    "1:8 concentrate: steep 80g coarse sea-salt coffee in 640g cold filtered "
    "water for 16h in fridge. Strain gently; dilute 1:1. Secret: never squeeze "
    "the filter to keep it sweet."
)


def validate_recipe(text: str) -> None:
    """Ensure the recipe stays within bounty formatting and content rules."""
    if "\n" in text or "\r" in text:
        raise ValueError("Recipe must be a single line")
    if len(text) > 180:
        raise ValueError(f"Recipe exceeds 180 chars ({len(text)})")
    if len(re.findall(r"\b\d+g\b", text)) < 2:
        raise ValueError("Recipe must include gram weights for coffee and water")
    if re.search(r"https?://|www\.", text, re.IGNORECASE):
        raise ValueError("Recipe must not contain URLs")


def main() -> None:
    validate_recipe(RECIPE)
    print(RECIPE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if out_dir.is_dir():
        try:
            (out_dir / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")
        except OSError:
            pass


if __name__ == "__main__":
    main()

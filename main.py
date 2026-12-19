from pathlib import Path
import os

LINE = "Salt-Kissed Nocturne 1:6: 120g coarse Ethiopian, 720g 4C water, 14h fridge. Pinch 0.2g sea salt cuts bitterness; pour over ice 1:1."


def validate_line(text: str) -> str:
    if not text or text != text.strip():
        raise ValueError("Recipe entry must be non-empty without leading or trailing whitespace.")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("Recipe entry must be a single clean line with no control characters.")
    return text


def get_output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        return Path(env_dir)
    return Path("/output")


def main() -> None:
    recipe = validate_line(LINE)
    payload = recipe + "\n"
    output_dir = get_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    with entry_path.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(payload)
    written = entry_path.read_text(encoding="utf-8")
    if written != payload:
        raise RuntimeError(f"Written entry mismatch in {entry_path}")
    print(recipe)


if __name__ == "__main__":
    main()

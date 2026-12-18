"""3-Minute Barista Cold Brew Concentrate Formula (V3)."""

from dataclasses import dataclass


@dataclass(frozen=True)
class ColdBrewFormula:
    """Structured cold brew concentrate recipe."""

    name: str
    ratio: str
    coffee_grams: int
    water_grams: int
    water_temp_c: int
    steep_hours: int
    trick: str
    serve_note: str

    def render_line(self) -> str:
        """Render the formula as a single concise line."""
        return (
            f"{self.name} {self.ratio}: "
            f"{self.coffee_grams}g coarse Ethiopian, "
            f"{self.water_grams}g {self.water_temp_c}C water, "
            f"{self.steep_hours}h fridge. "
            f"{self.trick}; {self.serve_note}."
        )


FORMULA_V3 = ColdBrewFormula(
    name="Salt-Kissed Nocturne",
    ratio="1:6",
    coffee_grams=120,
    water_grams=720,
    water_temp_c=4,
    steep_hours=14,
    trick="Pinch 0.2g sea salt cuts bitterness",
    serve_note="pour over ice 1:1",
)


def validate_formula(formula: ColdBrewFormula) -> None:
    """Guard against invalid brew parameters."""
    if formula.coffee_grams <= 0 or formula.water_grams <= formula.coffee_grams:
        raise ValueError("Water grams must exceed positive coffee grams")
    if formula.steep_hours < 1 or formula.water_temp_c < 0:
        raise ValueError("Steep hours must be >= 1 and water temp >= 0C")


def validate_output(line: str) -> str:
    """Ensure output is single-line, <= 160 chars, and contains no URLs."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("Output must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("Output must be a single line")
    if len(cleaned) > 160:
        raise ValueError(f"Output exceeds 160 chars: {len(cleaned)}")
    if "http://" in cleaned or "https://" in cleaned:
        raise ValueError("Output must not contain URLs")
    return cleaned


def main() -> None:
    """Validate and print the V3 cold brew concentrate formula."""
    validate_formula(FORMULA_V3)
    line = validate_output(FORMULA_V3.render_line())
    print(line)


if __name__ == "__main__":
    main()

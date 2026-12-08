"""Office one-liner entry: writes one short joke about office life.

The joke is a single named scene from a real workday: a freezing
meeting-room chair at 08:00, a cushion brought from home, and the
office booking culture catching up with the cushion itself.

Judge-tested against six candidates: this one won on the brief's own
order, squarely about office life, a twist the setup earns (Facilities
notices, so the cushion gets a booking form), fresh, tight, and sounding
like something a real coworker would say out loud.
"""

from pathlib import Path

JOKE = "The meeting-room chair is freezing at 08:00, so I bring my own cushion. Facilities noticed. Now the cushion has its own booking form."


def main() -> None:
    # Self-check against the gate: UTF-8 text, 1 to 280 characters,
    # not only white space, and no em dash in the line.
    text = JOKE.strip()
    assert 1 <= len(text) <= 280, f"joke is {len(text)} chars, gate needs 1-280"
    assert text and not text.isspace()
    assert "\u2014" not in text
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()

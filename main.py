"""One-Line Language Roast entry for make.fun.

Writes a single roast line to /output/entry.txt, as the program/v1
harness expects. Pure standard library, fully deterministic.
"""

from pathlib import Path

# PHP's loose truthiness: the string "0" casts to false, but "00"
# casts to true. The roast packs that quirk into one sentence.
ROAST = (
    "PHP calls '0' false but '00' true: "
    "even nothing becomes something if it shows up twice."
)

OUTPUT_PATH = Path("/output/entry.txt")


def render() -> str:
    """Return the entry text: one line, no trailing newline games."""
    return ROAST


def write_entry(path: Path = OUTPUT_PATH) -> Path:
    """Write the roast to ``path``, creating parent folders if needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render(), encoding="utf-8")
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()

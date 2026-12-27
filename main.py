"""One Polite Rule for the Office Microwave.

Ultra-polite, no blame named: cover your soup, because the ceiling
has sampled every lunch this year and would love to retire from
being the tasting menu.
"""

import os

ENTRY = (
    "Kindly cover your soup: the ceiling has sampled every lunch "
    "this year and would love to stop being the tasting menu."
)
MAX_CHARS = 160


def validate(text):
    """The gate is one line of 1-160 characters."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing space")
    return text


def main():
    text = validate(ENTRY)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()

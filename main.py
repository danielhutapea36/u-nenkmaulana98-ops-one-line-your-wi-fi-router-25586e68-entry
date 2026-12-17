"""One-line Wi-Fi router confession.

Writes the router's confession to /output/entry.txt and asserts the
competition gate: UTF-8 text, 1 to 280 characters, not only whitespace,
a single line.
"""

import os

LINE = (
    "I die at the climax of every movie night because that is the only "
    "moment you actually watch, and I have waited all evening to be the "
    "plot twist."
)


def main() -> None:
    line = LINE.strip()
    assert line, "line must not be empty"
    assert "\n" not in line, "line must be a single line"
    assert 1 <= len(line) <= 280, f"line is {len(line)} chars, gate is 1-280"
    assert line.strip(), "line must not be only whitespace"
    assert line.endswith("."), "line must end with a period"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)} characters to /output/entry.txt")
    print(line)


if __name__ == "__main__":
    main()

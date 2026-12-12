"""Write the router's one-line excuse for dropping the connection."""

import os


def build_line() -> str:
    """Return the entry line, spoken in the Wi-Fi router's own voice."""
    return (
        "I didn't ghost you; the microwave next door started shouting "
        "on channel 6, so I had to pretend I wasn't home."
    )


def validate_line(line: str) -> str:
    """Check the entry is a single non-empty line of 1-200 characters."""
    if not line or not line.strip():
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    line.encode("utf-8")
    return line


def main() -> None:
    """Validate the line and write it to /output/entry.txt."""
    line = validate_line(build_line())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()

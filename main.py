"""Entry for Forgot Your Password Again: The One-Line Excuse."""

from pathlib import Path

ENTRY = "Why does this login demand three symbols, a prime number, and the exact smell of Grandma's basement when I just want to read email?"
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Write the competition entry to /output/entry.txt."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

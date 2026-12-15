"""Write one 5 a.m. alarm-clock text to the entry output file."""

import os
from pathlib import Path

TEXT = (
    "Good morning! Fraud alert: unusual consciousness detected on your "
    "account at 5:00 a.m. Confirm it was you by standing up. I'll wait."
)


def output_path():
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return Path(explicit)
    directory = os.environ.get("OUTPUT_DIR")
    if directory:
        return Path(directory) / "entry.txt"
    return Path("/output/entry.txt")


def main():
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(TEXT, encoding="utf-8")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

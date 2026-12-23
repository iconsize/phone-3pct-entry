"""Last words from a phone clinging to three percent battery."""

import os
from pathlib import Path

# Everything the phone witnessed, compressed before it powers down.
TEXT = (
    "At 3%, I have seen things: 47 open tabs, no charger, and a man "
    "filming vertically in a thunderstorm."
)


class EntryWriter:
    """Tiny helper so the destination logic lives in one place."""

    def __init__(self, folder: Path) -> None:
        self.folder = folder

    def save(self, line: str) -> Path:
        # Create the folder first; a dying phone cannot improvise.
        self.folder.mkdir(parents=True, exist_ok=True)
        path = self.folder / "entry.txt"
        path.write_text(line + "\n", encoding="utf-8")
        return path


if __name__ == "__main__":
    chosen = Path(os.environ.get("OUTPUT_DIR", "/output"))
    EntryWriter(chosen).save(TEXT)

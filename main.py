"""One-sentence excuse, spoken by the bus itself."""

import os
from pathlib import Path

EXCUSE = (
    "I saw you waving, I really did — but the mirror was full, the "
    "timetable was shouting, and the engine was finally warm enough to "
    "pretend it never learned to brake."
)


def output_path() -> Path:
    # The harness reads $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt);
    # fall back to a file next to this script so it also runs outside it.
    for candidate in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output"):
        if candidate:
            root = Path(candidate)
            if root.is_dir() and os.access(root, os.W_OK):
                return root / "entry.txt"
    return Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    assert 1 <= len(EXCUSE) <= 200, "excuse must fit the 200-character gate"
    assert EXCUSE.endswith(".") and EXCUSE.count(".") == 1, "one sentence only"
    assert "\n" not in EXCUSE, "single line"
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(EXCUSE + "\n", encoding="utf-8")
    # The harness reads the file as another user; keep it world-readable
    # whatever umask the sandbox starts with.
    path.chmod(0o644)


if __name__ == "__main__":
    main()

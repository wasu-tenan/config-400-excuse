import os
from pathlib import Path

ENTRY = (
    "I added a 400-line config to print hello world: 1 line for hello, "
    "1 for world, 398 so changing either needs a ticket, two approvals, "
    "and a [greeting.rollback] plan."
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

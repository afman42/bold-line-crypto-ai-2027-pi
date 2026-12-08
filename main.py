import os
from pathlib import Path


ENTRY_TEXT = "By 31 Dec 2027, an ownerless AI agent will run a $100M on-chain treasury, hire humans in USDC, and pay its own GPU bills from trading fees."


def write_entry():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


def main():
    write_entry()


if __name__ == "__main__":
    main()

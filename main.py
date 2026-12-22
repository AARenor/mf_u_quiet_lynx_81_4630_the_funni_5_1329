import os
import sys
from pathlib import Path

TEXT = "My shadow arrived at work in trousers this morning, so I’m staying in pajamas until it explains itself."

def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output")))

def main() -> None:
    assert 1 <= len(TEXT) <= 280
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)

if __name__ == "__main__":
    main()

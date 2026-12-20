#!/usr/bin/env python3
"""Copy the embedded wordless entry image to /output/entry.png."""
import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "assets" / "entry.png"
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    for child in output_dir.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()
    shutil.copyfile(source, output_dir / "entry.png")
    print("wrote /output/entry.png")


if __name__ == "__main__":
    main()

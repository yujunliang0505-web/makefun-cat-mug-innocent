"""The cat clearly did not knock over that mug.

Writes the bundled 1024x1024 artwork to /output/entry.png,
the location the competition gate reads. Falls back to
./output/ when /output is not writable.
"""

from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "assets" / "cat-mug-innocent.png"
CANDIDATES = (Path("/output"), ROOT / "output")  # gate path first


def check_png(path: Path) -> None:
    data = path.read_bytes()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError(f"{path} is not a PNG file")
    if len(data) > 1024 * 1024:
        raise ValueError(f"{path} is {len(data)} bytes, over the 1 MiB limit")


def main() -> int:
    if not SOURCE.is_file():
        print(f"missing artwork: {SOURCE}", file=sys.stderr)
        return 1
    check_png(SOURCE)
    for directory in CANDIDATES:
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.png"
            shutil.copyfile(SOURCE, target)
        except OSError:
            continue
        print(f"wrote {target} ({target.stat().st_size} bytes)")
        return 0
    print("no writable output directory", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

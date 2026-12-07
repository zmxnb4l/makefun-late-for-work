from os import environ
from pathlib import Path
from sys import stdout


def main() -> None:
    entry_file = Path(__file__).with_name("entry.txt")
    try:
        entry = entry_file.read_text(encoding="utf-8").removesuffix("\n")
    except (OSError, UnicodeError) as exc:
        raise SystemExit(f"Cannot read entry.txt as UTF-8: {exc}") from exc

    if not 1 <= len(entry) <= 120 or not entry.strip():
        raise SystemExit("entry.txt must contain 1 to 120 characters of nonblank text.")
    if entry.splitlines() != [entry] or entry.startswith("\ufeff"):
        raise SystemExit("entry.txt must be one line of UTF-8 without a byte order mark.")

    payload = entry.encode("utf-8")
    configured_output = environ.get("MAKEFUN_OUTPUT_DIR")
    output_dir = Path(configured_output or "/output")
    if configured_output or output_dir.is_dir():
        try:
            output_dir.mkdir(parents=True, exist_ok=True)
            (output_dir / "entry.txt").write_bytes(payload)
        except OSError as exc:
            raise SystemExit(f"Cannot write the scorer's entry.txt: {exc}") from exc

    stdout.buffer.write(payload + b"\n")


if __name__ == "__main__":
    main()

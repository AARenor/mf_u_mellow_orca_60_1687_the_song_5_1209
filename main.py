import os
import sys
from pathlib import Path

TEXT = "Lord Huron’s “The Night We Met”: on the last bus home, I rewind to “I had all and then most of you” as my stop slides past the window."


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output"))


def main():
    text = TEXT
    assert 1 <= len(text) <= 280
    directory = Path(output_dir())
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()

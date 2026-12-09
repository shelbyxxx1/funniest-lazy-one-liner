import os
from pathlib import Path


LINE = "I taped the TV remote to my cat so I could change channels without getting up. It's day four, and I'm fluent in Spanish now."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

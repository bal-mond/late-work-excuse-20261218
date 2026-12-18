"""One Line: The Funniest Excuse for Being Late to Work."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late — I locked myself out in my pajamas taking out the trash, "
    "and my neighbor wouldn't help until she got a better angle for the video."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

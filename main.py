import os
from pathlib import Path

TEXT = (
    "Sorry — woke up at 9:40, panicked, then spent 20 minutes "
    "rehearsing this text, which is how 9:40 became 10. On my way."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()

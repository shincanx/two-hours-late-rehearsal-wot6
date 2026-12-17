import os

TEXT = (
    "Sorry — woke up at 9:40, panicked, then spent 20 minutes "
    "rehearsing this text, which is how 9:40 became 10. On my way."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

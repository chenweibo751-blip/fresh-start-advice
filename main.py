import os

LINE = (
    "No need to rebuild everything today: shower, eat, step outside, "
    "and keep one small promise before noon."
)


def main() -> None:
    # One warm, actionable line for someone starting over (107 characters).
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

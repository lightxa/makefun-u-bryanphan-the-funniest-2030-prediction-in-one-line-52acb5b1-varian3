"""Write one funny, realistic 2030 prediction to /output/entry.txt."""

import os

LINE = (
    "In 2030, my toothbrush will grade me a B minus, book the dentist, "
    "and tell on me for only flossing the week before."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()

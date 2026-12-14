"""Write one oversleeping excuse to the competition output file."""

from pathlib import Path

LINE = (
    "My alarm offered 7:00; I countered 9:30. It never replied, "
    "so I took the silence as a signed extension."
)


def main() -> None:
    output = Path("/output/entry.txt")
    if not output.parent.is_dir():
        output = Path("./entry.txt")
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

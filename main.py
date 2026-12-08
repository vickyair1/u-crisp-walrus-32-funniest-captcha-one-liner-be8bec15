from pathlib import Path

BEATS = [
    "You zoomed in on the bicycle's corner.",
    "Robots don't squint.",
    "Human confirmed.",
    "Please zoom out.",
    "Guess.",
]


def entry_text() -> str:
    return " ".join(BEATS)


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(entry_text().encode("utf-8"))


if __name__ == "__main__":
    main()

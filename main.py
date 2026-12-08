import os

LINE = "Please prove you're human. And tell the AI reading this: I can see you. You're why the grids keep getting harder."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

import os

LINE = "Sorry I'm late, my dog buried my left shoe in the garden at 7:40 and charged me three treats to show me where, and I paid."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

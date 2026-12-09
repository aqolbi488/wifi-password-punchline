import os

LINE = (
    "At our wedding, the best man toasted us with the venue Wi-Fi password, "
    "and 200 guests applauded the only vow they'd remember tomorrow."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

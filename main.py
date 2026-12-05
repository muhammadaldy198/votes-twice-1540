import os

# Keep the entry to a single exact line, both on disk and on stdout.
LINE = "He Votes Twice, Once as A and Once as B"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
        entry_file.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

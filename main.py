import os

LINE = (
    "No hurry at all: the cat's bowl is full, your post is opened, "
    "and I've turned my brownest leaf to the door so you won't have to look for me."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

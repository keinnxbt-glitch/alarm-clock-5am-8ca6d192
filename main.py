import os

LINE = "Good morning, I am the world's smallest eviction notice, delighted to serve you at 5 a.m."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

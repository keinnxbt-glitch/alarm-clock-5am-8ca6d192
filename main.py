import os

LINE = "Good morning, I am the world's smallest eviction notice, delighted to serve you at 5 a.m."


def main():
    assert 1 <= len(LINE) <= 140 and "\n" not in LINE
    os.makedirs("/output", mode=0o755, exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()

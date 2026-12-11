import os

LINE = "My robot dog feeder weighs out his kibble, logs his meals, and now leaves my dinner by the door too."


def main() -> None:
    # Gate: UTF-8 text, 1-240 characters, a single line, not only whitespace.
    assert 1 <= len(LINE) <= 240
    assert LINE.strip() == LINE and "\n" not in LINE and "\r" not in LINE
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.replace(tmp, "/output/entry.txt")


if __name__ == "__main__":
    main()

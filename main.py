import os

FIRST = "Sorry, I can't come in today. "
SECOND = "My houseplant passed away overnight and I'm the executor of its very complicated estate."
MESSAGE = "".join((FIRST, SECOND))


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(MESSAGE)


if __name__ == "__main__":
    main()

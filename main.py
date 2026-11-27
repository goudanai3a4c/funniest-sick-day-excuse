import os

EXCUSE = (
    "Sorry, I can't come in today. My houseplant passed away overnight "
    "and I'm the executor of its very complicated estate."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()

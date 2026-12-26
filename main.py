import os

ENTRY = (
    "Sorry — that 12% was my emergency reserve, and you spent it "
    "recording a concert through a stranger's armpit."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

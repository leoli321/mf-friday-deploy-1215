import os

ENTRY = (
    "I ship Friday deploys at 4:55: the build is green at 5:07, I'm gone at 5:04, "
    "and whatever catches fire is officially not mine."
)


def main() -> None:
    assert len(ENTRY) <= 140, f"entry too long: {len(ENTRY)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
        f.write("\n")


if __name__ == "__main__":
    main()

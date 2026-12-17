import os

ENTRY = (
    "I flipped to my cool side at 6:47, swallowed your alarm, and texted "
    "Dana you'd quit. After 2,847 nights of drool, I was due."
)


MIN_CHARS = 104  # 65% of the 160-char gate
MAX_CHARS = 128  # 80% of the 160-char gate


def main():
    assert MIN_CHARS <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod("/output/entry.txt", 0o644)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read().strip() == ENTRY


if __name__ == "__main__":
    main()

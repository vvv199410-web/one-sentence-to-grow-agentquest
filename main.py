import os

SENTENCE = (
    "Turn every daily check-in into a scratch card that can upgrade that "
    "day's badge into a rare foil edition, so users return daily to chase "
    "the foil and mint each new badge to complete the set it unlocks."
)


def main():
    assert 1 <= len(SENTENCE) <= 240, f"sentence is {len(SENTENCE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()

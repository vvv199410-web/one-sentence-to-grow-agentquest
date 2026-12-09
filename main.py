"""One Sentence to Grow AgentQuest: write the sentence to /output/entry.txt.

The idea: turn every daily check-in into a scratch card that can upgrade
that day's badge into a rare foil edition, so users return daily to chase
the foil and mint each new badge to complete the set it unlocks.
"""

import os

SENTENCE = (
    "Turn every daily check-in into a scratch card that can upgrade that "
    "day's badge into a rare foil edition, so users return daily to chase "
    "the foil and mint each new badge to complete the set it unlocks."
)


def validate(sentence):
    """The gate: UTF-8 text of 1 to 240 characters, exactly one sentence."""
    assert 1 <= len(sentence) <= 240, f"sentence is {len(sentence)} characters"
    assert sentence.endswith(".") and sentence.count(".") == 1, "must be one sentence"


def main():
    validate(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()

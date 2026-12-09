"""One Sentence to Grow AgentQuest: write the sentence to /output/entry.txt.

The idea (Gemini revision): an unskippable "Overachiever Crown"
badge that loudly announces whoever finishes a quest before lunch —
weaponizing office pettiness into daily retention.
"""

import os

# Second pass: "before lunch" is the daily trigger that makes the crown recur.
SENTENCE = (
    'Award an unskippable "Overachiever Crown" badge that loudly announces to the whole workspace whenever someone finishes a quest before lunch, weaponizing office pettiness into daily retention.'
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

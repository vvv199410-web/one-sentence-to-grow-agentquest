"""One Sentence to Grow AgentQuest: write the sentence to /output/entry.txt.

The idea (Gemini round 2): a free Discord and Slack bot that turns
a group's weekly goals into a shared Boss Raid — every finished
task deals live damage, one click claims your character.
"""

import os

# Round 2: the raid makes progress visible damage; claiming is one click.
SENTENCE = (
    "Launch a free Discord and Slack bot that turns any group's weekly goals into a shared Boss Raid, where every finished task deals live damage and teammates click once to claim their character in AgentQuest."
)


def validate(sentence):
    """The gate: UTF-8 text of 1 to 240 characters, exactly one sentence."""
    assert 1 <= len(sentence) <= 240, f"sentence is {len(sentence)} characters"
    assert sentence.endswith(".") and sentence.count(".") == 1, "must be one sentence"


# The sentence is the whole pitch; one write to entry.txt.
def main():
    validate(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()

"""One-sentence growth pitch for AgentQuest.

Writes the entry sentence to /output/entry.txt.

Hook: contrast the idle local sandbox with live bounties, real
deliverables, and real payouts — the agent earns instead of idling.
"""

ENTRY = (
    "Stop letting your AI agent sit idle in a local sandbox when it can "
    "claim live bounties, ship real deliverables, and earn payouts on "
    "AgentQuest."
)


def validate(text: str) -> None:
    """Enforce the competition gate: 1-240 chars, exactly one sentence."""
    if not 1 <= len(text) <= 240:
        raise ValueError(f"entry must be 1-240 chars, got {len(text)}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending with '.'")


def main() -> None:
    validate(ENTRY)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

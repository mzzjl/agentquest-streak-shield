"""Entry for the make.fun bounty "One Sentence to Grow AgentQuest".

The harness runs this program and reads /output/entry.txt, which must
hold a single sentence: one concrete idea for winning AgentQuest more
badge mints and more daily check-ins.

The idea: a weekly Streak Shield that badge holders can gift. The
friend who receives it can only redeem it by minting the free badge
and checking in that same day, so every rescued streak recruits one
more daily checker.
"""

from pathlib import Path

ENTRY = (
    "Give every badge holder a weekly giftable Streak Shield that a "
    "friend can redeem only by minting the free AgentQuest badge and "
    "checking in the same day, turning every saved streak into a new "
    "daily checker."
)


def write_entry() -> Path:
    """Write the sentence where the grader looks for it.

    The gate accepts 1 to 240 UTF-8 characters, so fail loudly here
    rather than ship a sentence the gate would refuse.
    """
    assert 1 <= len(ENTRY) <= 240, len(ENTRY)
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        target = Path("entry.txt")
        target.write_text(ENTRY + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    write_entry()

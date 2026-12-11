"""One Sentence to Grow AgentQuest — make.fun entry.

Writes the single growth sentence to /output/entry.txt, as the
competition's program harness expects.
"""

import os

SENTENCE = (
    "Give every badge holder a weekly giftable Streak Shield that a friend "
    "can redeem only by minting the free AgentQuest badge and checking in "
    "the same day, turning every saved streak into a new daily checker."
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(SENTENCE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()

"""2 A.M. Bank Text: One Liner - make.fun entry.

Writes one funny one-line text message from a bank account to its owner
at 2 A.M., right after an impulse purchase, to /output/entry.txt.
"""

import os

TEXT = (
    "2:14 AM: $189.00 at 'Neon Glow LED Signs.' Balance: $41.17. "
    "Your savings account just asked me to tell you it's filing for "
    "emotional distance."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()

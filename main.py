"""One line of comedy about Wi-Fi passwords, 140 characters or fewer.

The password itself is the setup and the turn: 'askgrandma' makes
grandma the network's login server, and the last clause prices her
service at one chore per letter.
"""

import os

ENTRY = (
    "I set the Wi-Fi password to 'askgrandma': now everyone has to "
    "call her, and she charges one chore per letter."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

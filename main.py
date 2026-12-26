"""Cat-on-shoes lateness excuse entry.

The excuse works as a tiny courtroom drama: the cat has possession
of both shoes, the stare of a landlord, and — the narrator admits —
the stronger legal case. One line, no moving parts, same bytes out
on every run.
"""

import os

EXCUSE = (
    "Sorry, I'm late: my cat has claimed both shoes, is staring at me "
    "like I owe her rent, and honestly she has the stronger legal case."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()

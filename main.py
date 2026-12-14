"""Funniest excuse for oversleeping - one-liner entry.

Drafts considered:
1. Five alarms rang; my subconscious ran the snooze obstacle
   course and took gold while unconscious. (sporty, familiar)
2. I negotiated with my alarm and woke up as the losing side
   of a treaty signed in my sleep. (dry, setup-heavy)
3. Dream-job version below: specific scene, two turns, the
   promotion lands as the punchline. Chosen; tightened the
   clock-in wording so the final beat stays quotable.
"""

import os

LINE = (
    "My alarm rang at six, but I was mid-dream saving the office, "
    "so I clocked in there and got promoted to still asleep."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

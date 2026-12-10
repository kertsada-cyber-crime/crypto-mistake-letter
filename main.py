#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

A single short, warm letter to a friend after their first crypto mistake:
it names how the mistake feels, passes on one honest lesson earned the
hard way, and leaves the friend steadier and willing to keep going.
Stdlib only, deterministic. Writes one text to /output/entry.txt
(1-700 characters, target ~600-680).
"""

import os

LETTER = (
    "Hey,\n"
    "\n"
    "I heard what happened, and I can guess how it feels -- "
    "that sick knot in your stomach, like everyone knew something "
    "you didn't. I've felt it too. My first mistake stung for weeks, "
    "and I was sure it meant I wasn't cut out for this.\n"
    "\n"
    "It didn't. It just meant I was learning the expensive way.\n"
    "\n"
    "Here's the one thing I wish someone had told me: before "
    "you buy anything, write down in one sentence why. "
    "If you can't, wait. That tiny pause has saved me more than any "
    "chart ever has.\n"
    "\n"
    "You're not foolish. You're early in something hard, and you're "
    "still here. That's enough for today. No need to reply -- but if "
    "you want a walk and a coffee this week, I'm in.\n"
    "\n"
    "-- Your friend\n"
)


def main() -> None:
    text = LETTER
    assert 1 <= len(text) <= 700, f"letter is {len(text)} chars, must be 1-700"
    assert text.strip(), "letter must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()

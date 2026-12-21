"""A half-awake negotiation, conducted entirely with an alarm clock.

Running this file emits the one sentence the sleeper mutters while
reaching for the snooze button, after checking the plea still asks
for exactly the extra minutes it is bargaining for.
"""

import os

PLEA_FOR_FIVE_MORE = (
    "Five more minutes — my dream just reached the part where I finally "
    "understand taxes, and if I wake up now the IRS wins."
)


def check_the_plea(plea):
    if plea != plea.strip():
        raise ValueError("no stray whitespace in a mumbled plea")
    if len(plea.splitlines()) != 1:
        raise ValueError("the negotiation lasts exactly one line")
    if not 85 <= len(plea) <= 150:
        raise ValueError("too short to plead, too long to stay asleep")
    if "Five more minutes" not in plea:
        raise ValueError("the sleeper must name the minutes being begged for")
    if "dream" not in plea:
        raise ValueError("without the dream there is nothing to protect")
    if plea.count("minutes") != 1:
        raise ValueError("ask for the minutes once; begging twice wakes you")


def main():
    check_the_plea(PLEA_FOR_FIVE_MORE)
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(PLEA_FOR_FIVE_MORE)


if __name__ == "__main__":
    main()

"""Funniest One-Line Excuse for Hitting Snooze.

The sleeper is not lazy here; they are, briefly, very senior management.
That reframing is the whole gag: five more minutes becomes a matter
of corporate governance rather than simple reluctance to get up.
"""

from pathlib import Path

BOARDROOM_PLEA = (
    "Please, five more minutes — I was just promoted to CEO of this dream "
    "and the board meeting is finally going well."
)


def audit_the_dream_agenda(line):
    """Reject anything that would wake the entry up too early."""
    stripped = line.strip()
    if stripped.count("\n") != 0:
        raise SystemExit("snooze excuse collapsed into multiple lines")
    if len(stripped) < 90 or len(stripped) > 140:
        raise SystemExit(f"snooze excuse is {len(stripped)} chars; want 90-140")
    if "CEO of this dream" not in stripped:
        raise SystemExit("the promotion is the joke; it cannot be cut")
    # Distinctive guard: the plea must open politely and ask for
    # exactly five minutes, never an open-ended extension.
    if not stripped.startswith("Please, five more minutes"):
        raise SystemExit("snooze plea must open with the five-minute ask")
    return stripped


def file_the_minutes(line):
    """Persist the plea, preferring the judge's output directory."""
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(line + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(line + "\n", encoding="utf-8")


def main():
    file_the_minutes(audit_the_dream_agenda(BOARDROOM_PLEA))


if __name__ == "__main__":
    main()

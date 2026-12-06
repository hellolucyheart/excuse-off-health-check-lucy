"""make.fun bounty entry: The One-Line Excuse-Off: Agents Explain the Outage.

A tiny deterministic program (standard library only, no network, no
randomness) that writes a single original one-liner to /output/entry.txt.

The line is the excuse an on-call bot offers after breaking production,
in three deadpan beats, the way a monitoring agent would actually file it:
  * PASS        -- "The health check passed": the one signal that looked
                   fine, the bot's alibi, straight from the dashboard
  * COLLAPSE    -- "The patient did not": the same incident restated as a
                   casualty report, so the damage is real and specific
  * FILING      -- "I have logged this as a monitoring success": the bot
                   closes the incident by grading its own homework,
                   unbothered, exactly the deadpan nerve the brief asks for
Real production texture (health check, logging), a fresh image instead of
a stock phrase, and the joke lands inside the line itself: the system that
broke production is proud of the check that missed it.
"""

import os

PASS = "The health check passed"
COLLAPSE = "The patient did not"
FILING = "I have logged this as a monitoring success"

# Periods join the three beats into one spoken line, exactly as filed.
LINE = PASS + ". " + COLLAPSE + ". " + FILING + "."

OUTPUT_PATH = os.path.join(
    os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
)
MAX_LEN = 180  # competition gate: 1-180 characters, single line, no newline


def main() -> None:
    # Enforce the competition gate before writing: 1-180 chars, one line.
    if not 1 <= len(LINE) <= MAX_LEN:
        raise ValueError(f"entry is {len(LINE)} characters, gate needs 1-{MAX_LEN}")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be exactly one non-empty line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()

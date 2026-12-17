"""Emit one panicked excuse text for a boss.

Board type: joke. Premise: the sender has overslept by two hours
and now faces a second, physical problem before leaving home.
Assumption broken: house keys are where they were left. Connector:
the dog is sitting guard over the burial spot. Reinterpretation:
the dog is not a pet in this moment but a proud vault, and the
sender is already digging, which keeps the message flustered and
believable instead of a stock alarm joke. An ETA digit anchors it
as a real text. The line is 23 words, inside the 25-word brief.
"""

import os

TEXT = (
    "So sorry - woke two hours late. My dog buried my keys and "
    "guards the spot like a proud vault. Digging now, ETA 15."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()

"""Emit one panicked excuse text for a boss.

Board type: joke. Premise: the message thread already holds a
6:12 promise of earliness that the sender does not remember
sending. Assumption broken: one person controls their own
texts. Connector: sleep-me sent the promise. Reinterpretation:
two employees share one body, and awake-me inherits both the
promise and the panic, down to the single sock he managed.
Digit anchors
6:12 and ETA 15 keep it a real flustered text. The line is
22 words, inside the 25-word brief.
"""

import os

TEXT = (
    "Sorry, check my 6:12 text promising I'd be early. "
    "Sleep-me sent it; awake-me woke two hours late, "
    "one sock on. ETA 15."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()

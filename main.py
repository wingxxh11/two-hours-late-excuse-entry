"""Write the excuse text sent to the boss after waking two hours late.

The mechanism is pet sabotage, not a stock alarm line: the dog has
buried the keys and sits on the spot like a proud vault, and the
worker is already digging with an ETA. 114 bytes, 23 words: inside
the 25-word brief and the 180-char gate.
"""

import os

# Recovery action plus ETA keeps it a flustered text, not a story.
LINE = (
    "Sorry, two hours late. "
    "Woke to my dog sitting on the spot where he buried my keys, "
    "a proud vault. Digging, ETA 15."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

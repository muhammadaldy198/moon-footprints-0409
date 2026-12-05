#!/usr/bin/env python3
"""Write a one-sentence review of a restaurant on the Moon."""
# The review is intentionally a single sentence.

from pathlib import Path

SENTENCE = (
    "The maître d’ charged us a cleaning fee for the regolith on our shoes, "
    "but book it anyway: pretension fades; in that windless dust, "
    "your footprints won’t."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

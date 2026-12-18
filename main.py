"""Write the competition entry line to /output/entry.txt.

Mechanism: the roommate's labeled leftovers retaliate in kind --
the fridge's domestic paperwork has turned against the narrator,
and the quoted label is the punchline in the final clause.
"""

from pathlib import Path


# Final line, 121 of 280 characters, written as exact bytes.
entry = b"I opened the fridge at midnight and found my roommate's labeled leftovers had started labeling mine back: 'DO NOT TOUCH.'"


def main() -> None:
    """Write the entry as exact bytes: one line, no trailing newline."""
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(entry)


if __name__ == "__main__":
    main()

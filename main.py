"""The Cat's One-Line Resignation Letter.

Writes one formal resignation line (20 words, 137 characters) from a
house cat to /output/entry.txt, as the competition gate requires.
Pure standard library; no network, no dependencies.
"""

import os

ENTRY = (
    "Dear Management, I resign effective immediately: you closed the "
    "bathroom door, the one meeting I was contractually required to supervise."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert len(ENTRY.split()) <= 25
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        # Local fallback when /output is not writable (outside the grader).
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

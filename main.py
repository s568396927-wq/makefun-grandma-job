"""One-line entry: 'Explain Your Job to Grandma in One Line'.

Writes the line to /output/entry.txt for the program/v1 harness.
Grandma-friendly framing: no jargon, just homework and a nap —
the two things every generation understands.
"""
import os

TEXT = "I teach computers to do homework so humans can finally take a nap."


def main() -> None:
    # Keep grandma's version inside the harness limits (180 chars / 25 words).
    assert 1 <= len(TEXT) <= 180
    assert len(TEXT.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(" ".join(TEXT.split()))


if __name__ == "__main__":
    main()

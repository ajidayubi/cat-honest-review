"""My cat's honest review of me, its human.

Writes one line, at most 120 characters, to /output/entry.txt.
The review is funny because it is a one-star verdict on the things
a cat actually cares about: food timing, bed ownership, and being watched.
Delivered deadpan, the way only a cat can.
"""
import os

ENTRY_TEXT = "Two stars. The food arrives late, the bed is always taken, and he watches me sleep like that's normal."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY_TEXT.strip()
    assert 1 <= len(text) <= 120, "entry must be 1-120 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

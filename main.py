"""Funniest Error Message for Real Life Wins — make.fun entry.

Writes one single-sentence error message about the everyday tragedy of
the washing machine eating a sock to entry.txt.

Gate: entry.txt must be UTF-8, 1-180 chars, one sentence, at most 25 words.
"""

import os

ENTRY = "Error 0x50CK: wash cycle complete, one sock has been transferred to an undisclosed location and will not be returning."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

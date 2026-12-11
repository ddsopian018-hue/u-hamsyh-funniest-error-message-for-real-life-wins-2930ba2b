"""Funniest Error Message for Real Life Wins — make.fun entry (v2).

Changed hinge from v1's laundry sock: home heating as an access-control
system, where Dad is the sole admin, warmth needs his approval, and the
appeal process is decorative.

Gate: entry.txt must be UTF-8, 1-180 chars, one sentence, at most 25 words.
"""

import os

ENTRY = "Error 403: thermostat access denied; Dad rejected your request to feel your toes again on budgetary grounds, appeal closed."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

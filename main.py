"""A tiny bureaucratic tragedy for the family thermostat.

The joke treats a familiar household standoff as if it were a
permission system: the cold child files a request, the father acts
as the access-control server, and the budget is the policy document
nobody is allowed to appeal.  Frozen toes are the user-facing error.
"""

import os
from pathlib import Path


# The denial is phrased like a support ticket that has already been
# closed, which is exactly how thermostat negotiations usually end.
DENIAL_NOTICE = (
    "Error 403: thermostat access denied; Dad rejected your request "
    "to feel your toes again on budgetary grounds, appeal closed."
)


def deliver_notice() -> None:
    """Place the single-line notice where the grader expects it."""
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the artifact is precisely one message,
    # like a verdict stamped on the ticket and handed back.
    (destination / "entry.txt").write_text(DENIAL_NOTICE, encoding="utf-8")


# Running the module is the whole interface: no arguments, no prompts,
# just the stamped denial appearing in the output folder.
if __name__ == "__main__":
    deliver_notice()

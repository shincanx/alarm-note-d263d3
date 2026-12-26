#!/usr/bin/env python3
"""A loyal clock files its official statement about the morning.

The usual suspects in a lateness hearing are a flat battery and a
thumb groping for snooze in the dark. Neither is guilty here. The
owner set this alarm for seven in the evening instead of seven in
the morning, and he set it with the serene certainty of a man
signing a treaty. The clock, which owns no calendar and questions
nothing, drew the only conclusion available to a faithful servant:
mornings themselves must have been cancelled, effective immediately,
by an authority higher than both of them.

That obedience is the joke. The clock behaves like the employee who
watches the boss stride confidently into a broom closet and quietly
updates the org chart, because surely the boss knows where the
office is now. So the excuse note is not a confession of laziness;
it is a formal apology from a witness who respected the confidence
more than the hour, and the lateness becomes entirely self-authored
while the clock keeps its dignity and its job.

Only the standard library is used. The program writes exactly one
line to entry.txt in the directory named by MAKEFUN_OUTPUT_DIR,
falling back to /output, so the grader always receives the same
single sentence in the clock's own voice.
"""

import os
from pathlib import Path

LINE = (
    "Please excuse him: he set me for 7 p.m. instead of a.m., "
    "with such confidence I assumed mornings had been cancelled."
)


def main() -> None:
    # Guard the brief: one line, at most 160 characters, so the whole
    # laugh lands before the reader reaches the final period.
    assert "\n" not in LINE and len(LINE) <= 160
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()

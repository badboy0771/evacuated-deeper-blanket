"""Funniest Excuse for Sleeping Through Your Alarm — one-line entry.

The joke, and why this exact wording:

Scene: half asleep, the sleeper does not ignore the alarm at all —
they *obey* it, but inside the dream. A fire drill is the one
sound you are trained never to argue with, so treating the alarm
as a drill makes the excuse sound almost responsible for half a
second. That brief plausibility is the setup.

Payoff: a real evacuation goes out of the building; this one goes
"deeper under the blanket". The direction is the laugh — every
step of dutiful compliance takes the sleeper further from waking
up, and the blanket becomes the muster point. It is a picture a
judge can see instantly, which matters in a head-to-head read
where the line gets about two seconds.

Believable detail: "waited for the all-clear". Anyone who has
stood in a car park during a drill knows that passive waiting —
you do not decide when it ends, someone official does. Borrowing
that detail explains, inside the lie, why the sleeper never got
up: they were not lazy, they were still awaiting permission.
The lie is funnier because its internal logic is airtight; no
all-clear was ever coming, because nobody else was in the dream.

Voice: it opens with "Sorry," because an excuse is blurted to a
person, not announced. The rest is one breath, no subordinate
clauses to trip over, so it still sounds like something muttered
with one eye open. Stock excuses (dead phone, broken alarm,
snoozed too hard) were avoided: they blame a device, whereas
this blames an over-obedient dream, which is fresher and makes
the sleeper the comic character instead of the victim.

Gate discipline: the competition accepts UTF-8 text of 1 to 140
characters on a single line. The entry below is checked against
exactly that before anything is written, so a future edit that
breaks the gate fails loudly here instead of silently scoring 0.
"""

ENTRY = (
    "Sorry, I thought the alarm was a fire drill in my dream, so I "
    "evacuated deeper under the blanket and waited for the all-clear."
)

MAX_CHARS = 140


def validate(line: str) -> str:
    """Return `line` unchanged if it passes the one-line gate.

    The gate is deliberately re-implemented rather than assumed:
    non-empty, at most 140 characters, no newline or carriage
    return anywhere, and not only white space. Raising here keeps
    a bad edit from ever reaching /output/entry.txt.
    """
    if not line or not line.strip():
        raise ValueError("entry must not be empty or only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; gate allows {MAX_CHARS}"
        )
    # Round-trip through UTF-8 so an unencodable character fails now.
    line.encode("utf-8").decode("utf-8")
    return line


import os

OUTPUT_PATH = "/output/entry.txt"


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    """Write `line` directly to `path`, with no trailing newline.

    Written straight to the destination file on purpose: a
    tempfile created with mkstemp is mode 0600, and the grader
    runs as a different user (65534) that could not read it.
    Creating the parent directory first, then chmod 0644, keeps
    the file readable whoever runs this program.
    """
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    os.chmod(path, 0o644)


def main() -> None:
    """Validate the entry, then write it for the judge.

    Validation runs before any file is touched, so the output is
    either the exact gated line or nothing new at all. Nothing is
    printed: the deliverable is the file, and a quiet program
    cannot accidentally add a second line anywhere that counts.
    """
    line = validate(ENTRY)
    write_entry(line)


if __name__ == "__main__":
    main()
